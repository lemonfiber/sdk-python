# Copyright (c) 2026 NightWorksIO
"""Both clients behind one face, so every behaviour is asserted of each with the same test."""

import asyncio
from typing import TYPE_CHECKING, Literal, Protocol

import aiohttp

from lemonfiber import AsyncClient, SyncClient, admit, admit_async, collect, collect_async
from lemonfiber.address import ENCRYPTED

if TYPE_CHECKING:
    from collections.abc import Coroutine, Mapping, Sequence

    from lemonfiber import (
        ActionName,
        ActionRequest,
        Address,
        BundleFile,
        CapabilitySet,
        Credential,
        Ended,
        Envelope,
        Finished,
        JobStanding,
        Json,
        KeyLink,
        Minting,
        Picture,
        Query,
        Read,
        Session,
    )
    from lemonfiber._aio import AsyncStream
    from lemonfiber._sync import SyncStream
    from lemonfiber.contract import (
        DeviceChallengeEnvelope,
        DeviceKeyEnvelope,
        DeviceKeysEnvelope,
        JobEnvelope,
        KeyClaimEnvelope,
        KeysEnvelope,
        LogEnvelope,
        MintedKey,
        MintedKeyEnvelope,
        PushEndpointEnvelope,
        PushEndpointsEnvelope,
    )
    from lemonfiber.device_keys import Registering
    from lemonfiber.push_endpoints import PushEndpointRegistering
    from lemonfiber.stream import Arrival, Live, Stale, StreamLimits

SETTLE = 0.25
"""Seconds a loop is given, before it is closed, to finish the closing exchange of its encrypted connections."""

type Flavour = Literal["async", "sync"]
FLAVOURS: tuple[Flavour, ...] = ("async", "sync")


class Following(Protocol):
    """What a test asks of a stream being followed, whichever client opened it."""

    def take(self, count: int) -> list[Arrival]:
        """Return the next `count` arrivals, waiting for each."""
        ...

    def held(self) -> dict[str, Live | Stale]:
        """Return what the stream holds."""
        ...

    def resumes(self) -> tuple[str | None, float | None]:
        """Return the id the next opening resumes from and the reconnection time the stream asked for."""
        ...

    def close(self) -> None:
        """Stop following."""
        ...


class SyncFollowing:
    """The synchronous stream, iterated as it is."""

    def __init__(self, stream: SyncStream) -> None:
        """Hold the stream."""
        self.stream = stream

    def take(self, count: int) -> list[Arrival]:
        """Return the next arrivals."""
        return [next(self.stream) for _ in range(count)]

    def held(self) -> dict[str, Live | Stale]:
        """Return what the stream holds."""
        return self.stream.held()

    def resumes(self) -> tuple[str | None, float | None]:
        """Return the id the next opening resumes from and the reconnection time the stream asked for."""
        return self.stream.last_event_id, self.stream.reconnection_time

    def close(self) -> None:
        """Stop following."""
        self.stream.close()


class AsyncFollowing:
    """The asynchronous stream, each arrival awaited on the driver's loop."""

    def __init__(self, driver: AsyncDriver, stream: AsyncStream) -> None:
        """Hold the driver whose loop runs it, and the stream."""
        self.driver = driver
        self.stream = stream

    def take(self, count: int) -> list[Arrival]:
        """Return the next arrivals."""
        return [self.driver.run(anext(self.stream)) for _ in range(count)]

    def held(self) -> dict[str, Live | Stale]:
        """Return what the stream holds."""
        return self.stream.held()

    def resumes(self) -> tuple[str | None, float | None]:
        """Return the id the next opening resumes from and the reconnection time the stream asked for."""
        return self.stream.last_event_id, self.stream.reconnection_time

    def close(self) -> None:
        """Stop following."""
        self.driver.run(self.stream.aclose())


class Driver(Protocol):
    """What a test asks of a client, whichever one it is."""

    def events(
        self,
        *,
        silence: float,
        reconnects: int,
        first_wait: float,
        limits: StreamLimits | None = None,
        last_event_id: str | None = None,
    ) -> Following:
        """Follow the stream."""
        ...

    def read(self, read: Read, query: Query | None = None) -> Envelope:
        """Read."""
        ...

    def capabilities(self) -> CapabilitySet:
        """Ask what the stack can do."""
        ...

    def logs(
        self,
        *,
        services: Sequence[str] = (),
        forms: Sequence[str] = (),
        tail: int | None = None,
    ) -> list[LogEnvelope]:
        """Read the logs."""
        ...

    def bundle(self, name: str) -> BundleFile:
        """Fetch a bundle."""
        ...

    def poster(self, title: str, query: Query | None = None) -> Picture:
        """Fetch a poster."""
        ...

    def backdrop(self, title: str, query: Query | None = None) -> Picture:
        """Fetch a backdrop."""
        ...

    def askable_poster(self, title: str, query: Query | None = None) -> Picture:
        """Fetch a found title's poster."""
        ...

    def request_poster(self, reference: str, query: Query | None = None) -> Picture:
        """Fetch a kept ask's cover."""
        ...

    def act(self, action: ActionName, arguments: Mapping[str, Json] | None = None) -> Envelope:
        """Act by name."""
        ...

    def request(self, request: ActionRequest) -> Envelope:
        """Act on a request."""
        ...

    def keys(self) -> KeysEnvelope:
        """List the keys."""
        ...

    def mint(self, minting: Minting) -> MintedKeyEnvelope:
        """Mint a key."""
        ...

    def mint_claim(self, minting: Minting) -> KeyClaimEnvelope:
        """Mint a key as a claim."""
        ...

    def revoke(self, name: str, **rehearsing: bool) -> KeysEnvelope:
        """Revoke a key."""
        ...

    def register_device_key(self, registering: Registering) -> DeviceKeyEnvelope:
        """Register a device key."""
        ...

    def device_keys(self) -> DeviceKeysEnvelope:
        """List the device keys."""
        ...

    def device_key_challenge(self, name: str) -> DeviceChallengeEnvelope:
        """Ask a challenge for a device key."""
        ...

    def revoke_device_key(self, name: str, **rehearsing: bool) -> DeviceKeysEnvelope:
        """Revoke a device key."""
        ...

    def register_push_endpoint(self, registering: PushEndpointRegistering) -> PushEndpointEnvelope:
        """Register a push endpoint."""
        ...

    def push_endpoints(self) -> PushEndpointsEnvelope:
        """List the push endpoints."""
        ...

    def remove_push_endpoint(self, name: str, **rehearsing: bool) -> PushEndpointsEnvelope:
        """Remove a push endpoint."""
        ...

    def job(self, job: str) -> JobStanding:
        """Ask about a job."""
        ...

    def release(self, job: str) -> JobStanding:
        """Release a job."""
        ...

    def forget(self, job: str) -> JobStanding:
        """Forget a job."""
        ...

    def follow(
        self,
        job: str | JobEnvelope,
        *,
        every: float,
        within: float | None = None,
    ) -> Finished | Ended:
        """Follow a job."""
        ...

    def close(self) -> None:
        """Close the client."""
        ...


class SyncDriver:
    """The synchronous client, called as it is."""

    def __init__(self, client: SyncClient) -> None:
        """Hold the client."""
        self.client = client

    def events(
        self,
        *,
        silence: float,
        reconnects: int,
        first_wait: float,
        limits: StreamLimits | None = None,
        last_event_id: str | None = None,
    ) -> Following:
        """Follow the stream."""
        return SyncFollowing(
            self.client.events(
                silence=silence,
                reconnects=reconnects,
                first_wait=first_wait,
                limits=limits,
                last_event_id=last_event_id,
            ),
        )

    def read(self, read: Read, query: Query | None = None) -> Envelope:
        """Read."""
        return self.client.read(read, query)

    def capabilities(self) -> CapabilitySet:
        """Ask what the stack can do."""
        return self.client.capabilities()

    def logs(
        self,
        *,
        services: Sequence[str] = (),
        forms: Sequence[str] = (),
        tail: int | None = None,
    ) -> list[LogEnvelope]:
        """Read the logs."""
        return self.client.logs(services=services, forms=forms, tail=tail)

    def bundle(self, name: str) -> BundleFile:
        """Fetch a bundle."""
        return self.client.bundle(name)

    def poster(self, title: str, query: Query | None = None) -> Picture:
        """Fetch a poster."""
        return self.client.poster(title, query)

    def backdrop(self, title: str, query: Query | None = None) -> Picture:
        """Fetch a backdrop."""
        return self.client.backdrop(title, query)

    def askable_poster(self, title: str, query: Query | None = None) -> Picture:
        """Fetch a found title's poster."""
        return self.client.askable_poster(title, query)

    def request_poster(self, reference: str, query: Query | None = None) -> Picture:
        """Fetch a kept ask's cover."""
        return self.client.request_poster(reference, query)

    def act(self, action: ActionName, arguments: Mapping[str, Json] | None = None) -> Envelope:
        """Act by name."""
        return self.client.act(action, arguments)

    def request(self, request: ActionRequest) -> Envelope:
        """Act on a request."""
        return self.client.act(request)

    def keys(self) -> KeysEnvelope:
        """List the keys."""
        return self.client.keys()

    def mint(self, minting: Minting) -> MintedKeyEnvelope:
        """Mint a key."""
        return self.client.mint(minting)

    def mint_claim(self, minting: Minting) -> KeyClaimEnvelope:
        """Mint a key as a claim."""
        return self.client.mint_claim(minting)

    def revoke(self, name: str, **rehearsing: bool) -> KeysEnvelope:
        """Revoke a key."""
        return self.client.revoke(name, **rehearsing)

    def register_device_key(self, registering: Registering) -> DeviceKeyEnvelope:
        """Register a device key."""
        return self.client.register_device_key(registering)

    def device_keys(self) -> DeviceKeysEnvelope:
        """List the device keys."""
        return self.client.device_keys()

    def device_key_challenge(self, name: str) -> DeviceChallengeEnvelope:
        """Ask a challenge for a device key."""
        return self.client.device_key_challenge(name)

    def revoke_device_key(self, name: str, **rehearsing: bool) -> DeviceKeysEnvelope:
        """Revoke a device key."""
        return self.client.revoke_device_key(name, **rehearsing)

    def register_push_endpoint(self, registering: PushEndpointRegistering) -> PushEndpointEnvelope:
        """Register a push endpoint."""
        return self.client.register_push_endpoint(registering)

    def push_endpoints(self) -> PushEndpointsEnvelope:
        """List the push endpoints."""
        return self.client.push_endpoints()

    def remove_push_endpoint(self, name: str, **rehearsing: bool) -> PushEndpointsEnvelope:
        """Remove a push endpoint."""
        return self.client.remove_push_endpoint(name, **rehearsing)

    def job(self, job: str) -> JobStanding:
        """Ask about a job."""
        return self.client.job(job)

    def release(self, job: str) -> JobStanding:
        """Release a job."""
        return self.client.release(job)

    def forget(self, job: str) -> JobStanding:
        """Forget a job."""
        return self.client.forget(job)

    def follow(
        self,
        job: str | JobEnvelope,
        *,
        every: float,
        within: float | None = None,
    ) -> Finished | Ended:
        """Follow a job."""
        return self.client.follow(job, every=every, within=within)

    def close(self) -> None:
        """Close the client."""
        self.client.close()


class AsyncDriver:
    """The asynchronous client, each call run to completion on one event loop of its own."""

    def __init__(
        self,
        runner: asyncio.Runner,
        client: AsyncClient,
        given: aiohttp.ClientSession | None,
        *,
        encrypted: bool,
    ) -> None:
        """Hold the loop, the client, the session the test gave it if it gave one, and whether it speaks TLS."""
        self.runner = runner
        self.client = client
        self.given = given
        self.encrypted = encrypted

    def run[T](self, call: Coroutine[object, object, T]) -> T:
        """Run one call to completion."""
        return self.runner.run(call)

    def events(
        self,
        *,
        silence: float,
        reconnects: int,
        first_wait: float,
        limits: StreamLimits | None = None,
        last_event_id: str | None = None,
    ) -> Following:
        """Follow the stream."""
        stream = self.client.events(
            silence=silence,
            reconnects=reconnects,
            first_wait=first_wait,
            limits=limits,
            last_event_id=last_event_id,
        )
        return AsyncFollowing(self, stream)

    def read(self, read: Read, query: Query | None = None) -> Envelope:
        """Read."""
        return self.run(self.client.read(read, query))

    def capabilities(self) -> CapabilitySet:
        """Ask what the stack can do."""
        return self.run(self.client.capabilities())

    def logs(
        self,
        *,
        services: Sequence[str] = (),
        forms: Sequence[str] = (),
        tail: int | None = None,
    ) -> list[LogEnvelope]:
        """Read the logs."""
        return self.run(self.client.logs(services=services, forms=forms, tail=tail))

    def bundle(self, name: str) -> BundleFile:
        """Fetch a bundle."""
        return self.run(self.client.bundle(name))

    def poster(self, title: str, query: Query | None = None) -> Picture:
        """Fetch a poster."""
        return self.run(self.client.poster(title, query))

    def backdrop(self, title: str, query: Query | None = None) -> Picture:
        """Fetch a backdrop."""
        return self.run(self.client.backdrop(title, query))

    def askable_poster(self, title: str, query: Query | None = None) -> Picture:
        """Fetch a found title's poster."""
        return self.run(self.client.askable_poster(title, query))

    def request_poster(self, reference: str, query: Query | None = None) -> Picture:
        """Fetch a kept ask's cover."""
        return self.run(self.client.request_poster(reference, query))

    def act(self, action: ActionName, arguments: Mapping[str, Json] | None = None) -> Envelope:
        """Act by name."""
        return self.run(self.client.act(action, arguments))

    def request(self, request: ActionRequest) -> Envelope:
        """Act on a request."""
        return self.run(self.client.act(request))

    def keys(self) -> KeysEnvelope:
        """List the keys."""
        return self.run(self.client.keys())

    def mint(self, minting: Minting) -> MintedKeyEnvelope:
        """Mint a key."""
        return self.run(self.client.mint(minting))

    def mint_claim(self, minting: Minting) -> KeyClaimEnvelope:
        """Mint a key as a claim."""
        return self.run(self.client.mint_claim(minting))

    def revoke(self, name: str, **rehearsing: bool) -> KeysEnvelope:
        """Revoke a key."""
        return self.run(self.client.revoke(name, **rehearsing))

    def register_device_key(self, registering: Registering) -> DeviceKeyEnvelope:
        """Register a device key."""
        return self.run(self.client.register_device_key(registering))

    def device_keys(self) -> DeviceKeysEnvelope:
        """List the device keys."""
        return self.run(self.client.device_keys())

    def device_key_challenge(self, name: str) -> DeviceChallengeEnvelope:
        """Ask a challenge for a device key."""
        return self.run(self.client.device_key_challenge(name))

    def revoke_device_key(self, name: str, **rehearsing: bool) -> DeviceKeysEnvelope:
        """Revoke a device key."""
        return self.run(self.client.revoke_device_key(name, **rehearsing))

    def register_push_endpoint(self, registering: PushEndpointRegistering) -> PushEndpointEnvelope:
        """Register a push endpoint."""
        return self.run(self.client.register_push_endpoint(registering))

    def push_endpoints(self) -> PushEndpointsEnvelope:
        """List the push endpoints."""
        return self.run(self.client.push_endpoints())

    def remove_push_endpoint(self, name: str, **rehearsing: bool) -> PushEndpointsEnvelope:
        """Remove a push endpoint."""
        return self.run(self.client.remove_push_endpoint(name, **rehearsing))

    def job(self, job: str) -> JobStanding:
        """Ask about a job."""
        return self.run(self.client.job(job))

    def release(self, job: str) -> JobStanding:
        """Release a job."""
        return self.run(self.client.release(job))

    def forget(self, job: str) -> JobStanding:
        """Forget a job."""
        return self.run(self.client.forget(job))

    def follow(
        self,
        job: str | JobEnvelope,
        *,
        every: float,
        within: float | None = None,
    ) -> Finished | Ended:
        """Follow a job."""
        return self.run(self.client.follow(job, every=every, within=within))

    def close(self) -> None:
        """Close the client, the session the test gave it, and the loop."""
        self.runner.run(self.client.aclose())
        if self.given is not None:
            self.runner.run(self.given.close())
        if self.encrypted:
            self.runner.run(asyncio.sleep(SETTLE))
        self.runner.close()


async def opened_session(*, verifying: bool = True) -> aiohttp.ClientSession:
    """Open a session as an application would, with a connector that verifies or not."""
    return aiohttp.ClientSession(
        connector=aiohttp.TCPConnector(ssl=verifying),
        headers={"User-Agent": "the-caller"},
    )


def connect(
    flavour: Flavour,
    address: Address,
    credential: Credential,
    *,
    timeout: float = 5.0,
    session: bool = False,
) -> Driver:
    """Build one client of the flavour asked for, the asynchronous one on a session of the caller's where asked."""
    if flavour == "sync":
        return SyncDriver(SyncClient(address, credential, timeout=timeout))
    runner = asyncio.Runner()
    given = runner.run(opened_session(verifying=False)) if session else None
    client = AsyncClient(address, credential, session=given, timeout=timeout)
    return AsyncDriver(runner, client, given, encrypted=address.scheme == ENCRYPTED)


def admitted(flavour: Flavour, address: Address, password: str, name: str | None = None) -> Session:
    """Offer a password at the door with the flavour asked for."""
    if flavour == "sync":
        return admit(address, password, name=name, timeout=5.0)
    with asyncio.Runner() as runner:
        try:
            return runner.run(admit_async(address, password, name=name))
        finally:
            if address.scheme == ENCRYPTED:
                runner.run(asyncio.sleep(SETTLE))


def collected(flavour: Flavour, link: KeyLink) -> MintedKey:
    """Collect a key with a key link, with the flavour asked for."""
    if flavour == "sync":
        return collect(link, timeout=5.0)
    with asyncio.Runner() as runner:
        try:
            return runner.run(collect_async(link))
        finally:
            if link.address.scheme == ENCRYPTED:
                runner.run(asyncio.sleep(SETTLE))
