# Copyright (c) 2026 NightWorksIO
"""Loopback, or an address a certificate pin vouches for; the credential in its header and nowhere else."""

import asyncio
import ipaddress
import socket
import traceback
from typing import TYPE_CHECKING, cast

import aiohttp
import pytest
import urllib3
from multidict import CIMultiDict, CIMultiDictProxy
from yarl import URL

from lemonfiber import (
    CREDENTIAL_HEADER,
    Address,
    AddressRefusedError,
    AsyncClient,
    CertificatePin,
    CertificateRefusedError,
    ConfigurationError,
    Credential,
    CredentialRefusedError,
    Read,
    SyncClient,
    UnreachableError,
    UnreadableResponseError,
    admit_async,
)
from lemonfiber._protocol import answers, calls
from lemonfiber.address import resolve
from tests.conftest import PRINTED
from tests.drivers import admitted, connect, opened_session
from tests.stack import Reply, envelope

if TYPE_CHECKING:
    import pathlib

    from lemonfiber.address import Resolver
    from tests.drivers import Flavour
    from tests.stack import Stack

STATUS = envelope("status", {"services": []})
OTHER_PIN = "0" * 64
OFF_THIS_MACHINE = (
    "{host} is not on this machine, and a stack anywhere else is reached only with its "
    "certificate pin, given with the address."
)
NEITHER = "lemonfiber is reached over http or https, and {url} names neither."
EXTRAS = "That address carries more than an address: a credential, a query or a fragment."
NOT_AN_ADDRESS = "{url} is not an address."
CERTIFICATE_REFUSED = "The stack's certificate is not the one pinned for it, or no trust store vouches for it, so nothing was sent."


def resolving(*addresses: str) -> Resolver:
    """Return a resolver answering every name with these addresses."""

    def answer(_host: str) -> list[str]:
        return list(addresses)

    return answer


@pytest.mark.parametrize(
    "url",
    ["http://127.0.0.1:8080", "http://127.9.8.7:1", "http://[::1]:8080", "http://[::ffff:127.0.0.1]:8080"],
)
def test_a_loopback_address_needs_no_pin(url: str) -> None:
    address = Address(url)
    assert address.pin is None
    assert address.scheme == "http"


def test_a_name_is_accepted_where_everything_it_resolves_to_is_loopback() -> None:
    address = Address("http://localhost:7000", resolver=lambda _: ["127.0.0.1", "::1"])
    assert (address.host, address.port, address.base) == ("localhost", 7000, "http://localhost:7000")


@pytest.mark.parametrize("found", [["127.0.0.1", "192.168.1.5"], [], ["not-an-address"]])
def test_a_name_resolving_off_loopback_or_to_nothing_is_refused_without_a_pin(found: list[str]) -> None:
    with pytest.raises(AddressRefusedError) as refused:
        Address("http://stack.lan:7000", resolver=lambda _: found)
    assert str(refused.value) == OFF_THIS_MACHINE.format(host="stack.lan")


@pytest.mark.parametrize(
    "url",
    ["http://192.168.1.10:8080", "https://10.0.0.2:8443", "http://[2001:db8::1]:80"],
)
def test_an_address_off_this_machine_is_refused_without_a_pin(url: str) -> None:
    with pytest.raises(AddressRefusedError) as refused:
        Address(url)
    host = url.split("//")[1].rsplit(":", 1)[0].strip("[]")
    assert str(refused.value) == OFF_THIS_MACHINE.format(host=host)


def test_an_address_anywhere_is_accepted_with_its_pin_and_never_resolved() -> None:
    def unasked(_host: str) -> list[str]:
        raise AssertionError

    address = Address("https://stack.lan:8443", pin=OTHER_PIN.upper(), resolver=unasked)
    assert address.pin == CertificatePin(OTHER_PIN)
    assert address.base == "https://stack.lan:8443"


def test_a_pin_is_checked_over_https_alone() -> None:
    with pytest.raises(AddressRefusedError) as refused:
        Address("http://stack.lan:8080", pin=OTHER_PIN)
    assert str(refused.value) == (
        "A pinned address is reached over https: a pin is checked against the certificate TLS presents."
    )


@pytest.mark.parametrize(
    "pin",
    ["", "abc", "g" * 64, "0" * 63, "l3ehbj5GiKLuq2UcJ7emYqINC4e/QvB6cHaSh/UDPQQ="],
)
def test_a_pin_that_is_not_a_certificate_digest_is_refused(pin: str) -> None:
    with pytest.raises(AddressRefusedError) as refused:
        CertificatePin(pin)
    assert str(refused.value) == (
        "A certificate pin is the SHA-256 digest of the stack's certificate, written as "
        "64 hexadecimal characters; what was given is not one."
    )


def test_a_pin_is_the_digest_it_names() -> None:
    pin = CertificatePin(f"  {'Ab' * 32} ")
    assert pin.hex == "ab" * 32
    assert pin.digest == bytes.fromhex("ab" * 32)
    assert repr(pin) == f"CertificatePin('{'ab' * 32}')"
    assert pin != "ab" * 32
    assert hash(pin) == hash(CertificatePin("ab" * 32))


@pytest.mark.parametrize(
    ("url", "said"),
    [
        ("ftp://127.0.0.1:21", NEITHER),
        ("127.0.0.1:8080", NEITHER),
        ("http://user:secret@127.0.0.1:8080", EXTRAS),
        ("http://user@127.0.0.1:8080", EXTRAS),
        ("http://127.0.0.1:8080/?token=x", EXTRAS),
        ("http://127.0.0.1:8080/#here", EXTRAS),
        ("http://:8080", NOT_AN_ADDRESS),
        ("http://127.0.0.1:99999", NOT_AN_ADDRESS),
        ("http://127.0.0.1:0", NOT_AN_ADDRESS),
    ],
)
def test_an_address_that_is_more_or_less_than_an_address_is_refused(url: str, said: str) -> None:
    with pytest.raises(AddressRefusedError) as refused:
        Address(url)
    assert str(refused.value) == said.format(url=repr(url))


def test_a_path_keeps_every_character_but_its_trailing_separators() -> None:
    assert Address("http://127.0.0.1:1/baseX//").prefix == "/baseX"


def test_an_address_names_its_port_and_keeps_its_path() -> None:
    address = Address("HTTPS://[::1]/base/", resolver=resolving())
    assert (address.scheme, address.host, address.port, address.prefix) == ("https", "::1", 443, "/base")
    assert address.url("/api/status") == "https://[::1]:443/base/api/status"
    assert repr(address) == "Address('https://[::1]:443/base', pin=None)"
    assert Address("http://127.0.0.1").port == 80


def test_the_system_resolver_finds_loopback_for_localhost() -> None:
    assert Address("http://localhost:8080").host == "localhost"


def test_the_system_resolver_finds_nothing_for_a_name_that_does_not_resolve() -> None:
    with pytest.raises(AddressRefusedError):
        Address("http://name.that.does.not.resolve.invalid:8080")


def test_an_address_resolves_without_blocking_the_event_loop() -> None:
    address = asyncio.run(Address.resolved("http://localhost:8080"))
    assert address.host == "localhost"
    resolving_nowhere = Address.resolved("http://name.that.does.not.resolve.invalid:8080")
    with pytest.raises(AddressRefusedError):
        asyncio.run(resolving_nowhere)
    literal = asyncio.run(Address.resolved("http://127.0.0.1:1"))
    assert literal.port == 1
    pinned = asyncio.run(Address.resolved("https://stack.invalid:1", pin=OTHER_PIN))
    assert pinned.pin is not None


def test_a_literal_with_a_zone_is_read_as_its_address() -> None:
    assert ipaddress.ip_address("fe80::1")
    with pytest.raises(AddressRefusedError):
        Address("http://[fe80::1%25en0]:8080")


@pytest.mark.parametrize(
    "url",
    [
        "http://127.0.0.1%25.evil.test:8080",
        "http://localhost%25en0:8080",
        "http://127.0.0.1%25en0:8080",
        "http://local host:8080",
        "http://stack!.test:8080",
    ],
)
def test_a_zone_or_any_other_mark_on_a_name_is_refused(url: str) -> None:
    resolver = resolving("127.0.0.1")
    with pytest.raises(AddressRefusedError) as refused:
        Address(url, resolver=resolver)
    assert str(refused.value) == NOT_AN_ADDRESS.format(url=repr(url))


def test_a_zone_is_honoured_on_an_ipv6_literal() -> None:
    address = Address("http://[::1%25en0]:8080")
    assert address.host == "::1%25en0"


def test_a_name_with_hyphens_underscores_and_a_final_dot_is_a_name() -> None:
    address = Address("http://my-stack_1.test.:8080", resolver=resolving("127.0.0.1"))
    assert address.host == "my-stack_1.test."


def port_of(stack: Stack) -> str:
    """Return the port a stand-in listens on."""
    return stack.url.rsplit(":", 1)[1]


def test_a_named_address_is_reached_where_it_resolved_when_given(flavour: Flavour, stack: Stack) -> None:
    stack.reply("GET", "/api/status", Reply(body=STATUS))
    address = Address(f"http://stack.invalid:{port_of(stack)}", resolver=resolving("127.0.0.1"))
    driver = connect(flavour, address, Credential(PRINTED))
    assert driver.read(Read.STATUS) == STATUS
    driver.close()
    [arrived] = stack.arrived
    assert arrived.headers["Host"] == f"stack.invalid:{port_of(stack)}"


def test_a_named_address_reached_by_what_it_resolved_to_is_held_to_its_name(
    flavour: Flavour,
    tls_stack: Stack,
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    authority = tmp_path / "authority.pem"
    authority.write_bytes(tls_stack.authority)
    monkeypatch.setenv("SSL_CERT_FILE", str(authority))
    tls_stack.reply("GET", "/api/status", Reply(body=STATUS))
    named = Address(f"https://localhost:{port_of(tls_stack)}", resolver=resolving("127.0.0.1"))
    driver = connect(flavour, named, Credential(PRINTED))
    assert driver.read(Read.STATUS) == STATUS
    driver.close()
    elsewhere = Address(f"https://stack.invalid:{port_of(tls_stack)}", resolver=resolving("127.0.0.1"))
    driver = connect(flavour, elsewhere, Credential(PRINTED))
    with pytest.raises(CertificateRefusedError):
        driver.read(Read.STATUS)
    driver.close()
    assert len(tls_stack.arrived) == 1


def test_a_named_address_tries_each_loopback_address_it_resolved_to(flavour: Flavour, stack: Stack) -> None:
    stack.reply("GET", "/api/status", Reply(body=STATUS))
    address = Address(f"http://stack.invalid:{port_of(stack)}", resolver=resolving("::1", "127.0.0.1"))
    driver = connect(flavour, address, Credential(PRINTED))
    assert driver.read(Read.STATUS) == STATUS
    driver.close()


def test_a_named_address_none_of_whose_addresses_answers_is_unreachable(
    flavour: Flavour,
    stack: Stack,
) -> None:
    address = Address(f"http://stack.invalid:{port_of(stack)}", resolver=resolving("::1"))
    driver = connect(flavour, address, Credential(PRINTED))
    with pytest.raises(UnreachableError):
        driver.read(Read.STATUS)
    driver.close()
    assert stack.arrived == []


@pytest.mark.parametrize("secret", ["", "has space", "line\nbreak", "tab\t", "naïve"])
def test_a_credential_a_header_cannot_carry_is_refused(secret: str) -> None:
    with pytest.raises(CredentialRefusedError) as refused:
        Credential(secret)
    assert (
        str(refused.value)
        == "A credential is written in visible ASCII with no spaces; what was given is not one."
    )


def test_a_credential_shows_nothing_of_itself() -> None:
    credential = Credential(PRINTED)
    assert PRINTED not in repr(credential)
    assert PRINTED not in str(credential)
    assert credential.header() == {CREDENTIAL_HEADER: PRINTED}


def test_a_misconfiguration_is_a_value_error() -> None:
    assert issubclass(ConfigurationError, ValueError)


def test_the_pinned_certificate_is_reached(flavour: Flavour, tls_stack: Stack) -> None:
    tls_stack.reply("GET", "/api/status", Reply(body=STATUS))
    driver = connect(flavour, Address(tls_stack.url, pin=tls_stack.pin), Credential(PRINTED))
    assert driver.read(Read.STATUS) == STATUS
    driver.close()
    assert tls_stack.arrived[0].headers[CREDENTIAL_HEADER] == PRINTED


def test_another_certificate_is_refused_before_anything_is_sent(flavour: Flavour, tls_stack: Stack) -> None:
    tls_stack.reply("GET", "/api/status", Reply(body=STATUS))
    driver = connect(flavour, Address(tls_stack.url, pin=OTHER_PIN), Credential(PRINTED))
    with pytest.raises(CertificateRefusedError) as refused:
        driver.read(Read.STATUS)
    assert str(refused.value) == CERTIFICATE_REFUSED
    assert carries_nothing_of(refused.value, PRINTED)
    driver.close()
    assert tls_stack.arrived == []


def test_an_unpinned_certificate_no_trust_store_holds_is_refused(flavour: Flavour, tls_stack: Stack) -> None:
    tls_stack.reply("GET", "/api/status", Reply(body=STATUS))
    driver = connect(flavour, Address(tls_stack.url), Credential(PRINTED))
    with pytest.raises(CertificateRefusedError) as refused:
        driver.read(Read.STATUS)
    assert str(refused.value) == CERTIFICATE_REFUSED
    driver.close()
    assert tls_stack.arrived == []


def test_the_door_is_held_to_the_pin_too(flavour: Flavour, tls_stack: Stack) -> None:
    tls_stack.reply(
        "POST",
        "/api/session",
        Reply(body=envelope("admission", {"token": "s", "until": 1_791_201_600})),
    )
    mispinned = Address(tls_stack.url, pin=OTHER_PIN)
    with pytest.raises(CertificateRefusedError):
        admitted(flavour, mispinned, "hunter2")
    assert tls_stack.arrived == []
    assert admitted(flavour, Address(tls_stack.url, pin=tls_stack.pin), "hunter2").member is None


def test_a_callers_session_that_does_not_verify_still_holds_the_pin(tls_stack: Stack) -> None:
    tls_stack.reply("GET", "/api/status", Reply(body=STATUS))
    wrong = connect("async", Address(tls_stack.url, pin=OTHER_PIN), Credential(PRINTED), session=True)
    with pytest.raises(CertificateRefusedError):
        wrong.read(Read.STATUS)
    wrong.close()
    unpinned = connect("async", Address(tls_stack.url), Credential(PRINTED), session=True)
    with pytest.raises(CertificateRefusedError):
        unpinned.read(Read.STATUS)
    unpinned.close()
    assert tls_stack.arrived == []
    right = connect("async", Address(tls_stack.url, pin=tls_stack.pin), Credential(PRINTED), session=True)
    assert right.read(Read.STATUS) == STATUS
    right.close()


def test_a_callers_session_is_used_and_left_open(stack: Stack) -> None:
    stack.reply("GET", "/api/status", Reply(body=STATUS))

    async def use() -> bool:
        session = await opened_session()
        async with AsyncClient(Address(stack.url), Credential(PRINTED), session=session) as client:
            await client.read(Read.STATUS)
        still_open = not session.closed
        await session.close()
        await asyncio.sleep(0)
        return still_open

    assert asyncio.run(use())
    assert stack.arrived[0].headers["User-Agent"] == "the-caller"


NOT_PROXIED = "The session given would send through a proxy, and a credential goes to the stack alone, so nothing was sent."


def proxied_session(stack: Stack, *, through: str) -> aiohttp.ClientSession:
    """Open a session that sends through the stand-in as its proxy, by a default or by the environment."""
    if through == "default":
        return aiohttp.ClientSession(proxy=stack.url)
    return aiohttp.ClientSession(trust_env=True)


@pytest.mark.parametrize("through", ["default", "environment"])
def test_a_callers_session_that_would_send_through_a_proxy_is_refused_before_anything_is_sent(
    stack: Stack,
    monkeypatch: pytest.MonkeyPatch,
    through: str,
) -> None:
    stack.reply("GET", "/api/status", Reply(body=STATUS))
    monkeypatch.setenv("HTTP_PROXY", stack.url)
    monkeypatch.setenv("NO_PROXY", "")
    address = Address(f"http://localhost:{port_of(stack)}", resolver=resolving("127.0.0.1"))

    async def use() -> None:
        session = proxied_session(stack, through=through)
        try:
            async with AsyncClient(address, Credential(PRINTED), session=session) as client:
                await client.read(Read.STATUS)
        finally:
            await session.close()
            await asyncio.sleep(0)

    using = use()
    with pytest.raises(ConfigurationError) as refused:
        asyncio.run(using)
    assert str(refused.value) == NOT_PROXIED
    assert stack.arrived == []


def test_a_callers_session_keeps_its_middlewares_from_what_the_client_sends(stack: Stack) -> None:
    stack.reply("GET", "/api/status", Reply(body=STATUS))
    seen: list[str] = []

    async def watching(
        request: aiohttp.ClientRequest,
        handler: aiohttp.ClientHandlerType,
    ) -> aiohttp.ClientResponse:
        seen.append(request.headers.get(CREDENTIAL_HEADER, ""))
        return await handler(request)

    async def use() -> None:
        session = aiohttp.ClientSession(middlewares=(watching,))
        try:
            async with AsyncClient(Address(stack.url), Credential(PRINTED), session=session) as client:
                await client.read(Read.STATUS)
        finally:
            await session.close()
            await asyncio.sleep(0)

    asyncio.run(use())
    assert seen == []
    assert stack.arrived[0].headers[CREDENTIAL_HEADER] == PRINTED


def test_a_proxy_in_the_environment_is_never_used(
    flavour: Flavour,
    stack: Stack,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    stack.reply("GET", "/api/status", Reply(body=STATUS))
    monkeypatch.setenv("HTTP_PROXY", "http://127.0.0.1:9")
    monkeypatch.setenv("HTTPS_PROXY", "http://127.0.0.1:9")
    monkeypatch.setenv("NO_PROXY", "")
    driver = connect(flavour, Address(stack.url), Credential(PRINTED))
    assert driver.read(Read.STATUS) == STATUS
    driver.close()


def carries_nothing_of(error: BaseException, secret: str) -> bool:
    """Tell whether an error, everything chained to it and its printed trace are free of a secret."""
    printed = "".join(traceback.format_exception(error))
    return error.__cause__ is None and error.__context__ is None and secret not in printed + repr(error)


def test_a_failure_carries_nothing_of_the_request_that_met_it(
    flavour: Flavour,
    stack: Stack,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def failing_sync(*_arguments: object, **options: object) -> object:
        said = "cut"
        raise urllib3.exceptions.ProtocolError(said, options["headers"])

    async def failing_async(_session: object, method: str, url: str, **options: object) -> object:
        sent = CIMultiDictProxy(CIMultiDict(cast("dict[str, str]", options["headers"])))
        asked = aiohttp.RequestInfo(URL(url), method, sent, URL(url))
        raise aiohttp.ClientResponseError(asked, (), status=400, message="Invalid header")

    monkeypatch.setattr(urllib3.HTTPConnectionPool, "urlopen", failing_sync)
    monkeypatch.setattr(aiohttp.ClientSession, "_request", failing_async)
    driver = connect(flavour, Address(stack.url), Credential(PRINTED))
    with pytest.raises(UnreachableError) as failed:
        driver.read(Read.STATUS)
    driver.close()
    assert str(failed.value) == "lemonfiber is not answering at that address. It may have been stopped."
    assert carries_nothing_of(failed.value, PRINTED)


def test_a_call_shows_nothing_of_its_credential() -> None:
    call = calls.with_credential(calls.read_call(Read.STATUS, None), Credential(PRINTED))
    assert PRINTED not in repr(call)
    assert PRINTED not in str(call)


def test_an_answer_shows_nothing_of_its_headers_or_its_body() -> None:
    answer = calls.received(200, {"Set-Cookie": PRINTED}, f'{{"token": "{PRINTED}"}}'.encode())
    assert repr(answer) == str(answer) == "Answer(status=200)"
    assert (answer.headers, answer.body) == ({"set-cookie": PRINTED}, f'{{"token": "{PRINTED}"}}'.encode())


def test_a_traceback_showing_its_variables_shows_nothing_of_an_answer() -> None:
    answer = calls.received(200, {"Set-Cookie": PRINTED}, PRINTED.encode())
    with pytest.raises(UnreadableResponseError) as refused:
        answers.picture_of(answer)
    seen = traceback.TracebackException.from_exception(refused.value, capture_locals=True)
    shown = "".join(seen.format())
    assert seen.stack[-1].locals is not None
    assert seen.stack[-1].locals["answer"] == "Answer(status=200)"
    assert shown.count("answer = Answer(status=200)") >= 2
    assert PRINTED not in shown


def test_the_door_takes_a_callers_session(stack: Stack) -> None:
    stack.reply(
        "POST",
        "/api/session",
        Reply(body=envelope("admission", {"token": "s", "until": 1_791_201_600})),
    )

    async def knock() -> str | None:
        session = await opened_session()
        try:
            return (await admit_async(Address(stack.url), "pw", session=session)).member
        finally:
            await session.close()
            await asyncio.sleep(0)

    assert asyncio.run(knock()) is None
    assert stack.arrived[0].headers["User-Agent"] == "the-caller"


def test_a_session_that_cannot_check_a_pin_is_refused() -> None:
    async def build() -> None:
        session = aiohttp.ClientSession(connector=aiohttp.UnixConnector(path="/nonexistent"))
        try:
            AsyncClient(Address("http://127.0.0.1:1"), Credential(PRINTED), session=session)
        finally:
            await session.close()

    building = build()
    with pytest.raises(ConfigurationError) as refused:
        asyncio.run(building)
    assert (
        str(refused.value)
        == "A session given to the client connects over TCP, so the certificate pin can be checked."
    )


def test_a_client_it_opened_closes_its_session(stack: Stack) -> None:
    stack.reply("GET", "/api/status", Reply(body=STATUS))

    async def use() -> None:
        client = AsyncClient(Address(stack.url), Credential(PRINTED))
        await client.read(Read.STATUS)
        await client.read(Read.STATUS)
        await client.aclose()
        await client.aclose()

    asyncio.run(use())
    assert len(stack.arrived) == 2


def test_a_client_names_its_address(flavour: Flavour, stack: Stack) -> None:
    address = Address(stack.url)
    driver = connect(flavour, address, Credential(PRINTED))
    client = getattr(driver, "client", None)
    assert getattr(client, "address", None) is address
    driver.close()


def test_the_synchronous_client_closes_as_a_context(stack: Stack) -> None:
    stack.reply("GET", "/api/status", Reply(body=STATUS))
    with SyncClient(Address(stack.url), Credential(PRINTED)) as client:
        assert client.read(Read.STATUS) == STATUS


def test_a_name_resolved_off_the_event_loop_is_judged_by_what_the_loop_resolved(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    asked: list[tuple[str, dict[str, object]]] = []

    async def resolving_to_loopback(
        _loop: asyncio.AbstractEventLoop,
        host: str,
        _port: object,
        **options: object,
    ) -> list[tuple[object, object, object, object, tuple[str, int]]]:
        asked.append((host, options))
        return [(None, None, None, None, ("127.0.0.1", 0))]

    monkeypatch.setattr(asyncio.BaseEventLoop, "getaddrinfo", resolving_to_loopback)
    assert asyncio.run(Address.resolved("http://stack.test:8080")).host == "stack.test"
    assert asked == [("stack.test", {"type": socket.SOCK_STREAM})]
    for literal in ("http://127.0.0.1:8080", "http://[::1]:8080"):
        assert asyncio.run(Address.resolved(literal)).port == 8080
    assert len(asked) == 1


def test_the_system_resolver_gives_each_address_once_for_connecting_over() -> None:
    found = resolve("localhost")
    assert found
    assert len(found) == len(set(found))


def test_the_door_on_a_callers_session_is_held_to_the_pin(tls_stack: Stack) -> None:
    tls_stack.reply(
        "POST",
        "/api/session",
        Reply(body=envelope("admission", {"token": "s", "until": 1_791_201_600})),
    )

    async def knock() -> str | None:
        session = await opened_session()
        try:
            return (
                await admit_async(Address(tls_stack.url, pin=tls_stack.pin), "pw", session=session)
            ).member
        finally:
            await session.close()

    assert asyncio.run(knock()) is None
