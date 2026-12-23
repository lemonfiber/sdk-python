# Copyright (c) 2026 NightWorksIO
"""The Python client for lemonfiber's web API.

`AsyncClient` (aiohttp) and `SyncClient` (urllib3) speak the same contract with
the same behaviour. Each is built with an `Address` — loopback, or anywhere a
`CertificatePin` vouches for — and a `Credential`: the per-run token, a
session's secret, or an integration key. Every answer is an envelope typed by
its kind (`lemonfiber.contract` holds each shape), and every failure is a
`LemonfiberError`.
"""

from lemonfiber._aio import AsyncClient, AsyncStream, admit_async, collect_async
from lemonfiber._generated import (
    ACTIONS,
    KEY_CALLABLE,
    KINDS,
    REFUSAL_CODES,
    ActionDescribed,
    ActionName,
    ActionRequest,
    Envelope,
    KeyCallable,
    KeyCallableAction,
    Kind,
    ListedRefusal,
    RefusalCode,
    is_action_name,
    is_key_callable,
    is_refusal_code,
)
from lemonfiber._protocol.calls import Json, Query
from lemonfiber._sync import SyncClient, SyncStream, admit, collect
from lemonfiber.address import Address, CertificatePin, Route
from lemonfiber.capabilities import CapabilitySet
from lemonfiber.credential import CREDENTIAL_HEADER, Credential, Session
from lemonfiber.device_keys import AndroidAttestation, IosAttestation, Registering
from lemonfiber.envelope import SPOKEN_API_VERSION, expect, parse_envelope, read_envelope
from lemonfiber.files import PICTURE_MOST, PICTURE_TYPES, BundleFile, Picture
from lemonfiber.jobs import Ended, Finished, JobStanding, Running
from lemonfiber.keys import DeviceProof, KeyLink, Minting, signed_text
from lemonfiber.problems import (
    AddressRefusedError,
    ApiVersionMismatchError,
    BusyError,
    CertificateRefusedError,
    ClaimLapsedError,
    ClaimRefusedError,
    ConfigurationError,
    CredentialRefusedError,
    DeclinedError,
    FailedError,
    KeyLinkRefusedError,
    LemonfiberError,
    MisaskedError,
    MissingError,
    NoSuchJobError,
    NotAdmittedError,
    PasswordRefusedError,
    RefusedError,
    StillRunningError,
    StreamLostError,
    TooManyAttemptsError,
    UnexpectedKindError,
    UnknownKindError,
    UnreachableError,
    UnreadableResponseError,
)
from lemonfiber.push_endpoints import PushEndpointRegistering
from lemonfiber.reads import Read
from lemonfiber.stream import HEARTBEAT, SILENCE_ALLOWED, Arrival, Break, Gap, Live, Stale, Unrecognised
from lemonfiber.unrecognised import UnrecognisedWord

__all__ = [
    "ACTIONS",
    "CREDENTIAL_HEADER",
    "HEARTBEAT",
    "KEY_CALLABLE",
    "KINDS",
    "PICTURE_MOST",
    "PICTURE_TYPES",
    "REFUSAL_CODES",
    "SILENCE_ALLOWED",
    "SPOKEN_API_VERSION",
    "ActionDescribed",
    "ActionName",
    "ActionRequest",
    "Address",
    "AddressRefusedError",
    "AndroidAttestation",
    "ApiVersionMismatchError",
    "Arrival",
    "AsyncClient",
    "AsyncStream",
    "Break",
    "BundleFile",
    "BusyError",
    "CapabilitySet",
    "CertificatePin",
    "CertificateRefusedError",
    "ClaimLapsedError",
    "ClaimRefusedError",
    "ConfigurationError",
    "Credential",
    "CredentialRefusedError",
    "DeclinedError",
    "DeviceProof",
    "Ended",
    "Envelope",
    "FailedError",
    "Finished",
    "Gap",
    "IosAttestation",
    "JobStanding",
    "Json",
    "KeyCallable",
    "KeyCallableAction",
    "KeyLink",
    "KeyLinkRefusedError",
    "Kind",
    "LemonfiberError",
    "ListedRefusal",
    "Live",
    "Minting",
    "MisaskedError",
    "MissingError",
    "NoSuchJobError",
    "NotAdmittedError",
    "PasswordRefusedError",
    "Picture",
    "PushEndpointRegistering",
    "Query",
    "Read",
    "RefusalCode",
    "RefusedError",
    "Registering",
    "Route",
    "Running",
    "Session",
    "Stale",
    "StillRunningError",
    "StreamLostError",
    "SyncClient",
    "SyncStream",
    "TooManyAttemptsError",
    "UnexpectedKindError",
    "UnknownKindError",
    "UnreachableError",
    "UnreadableResponseError",
    "Unrecognised",
    "UnrecognisedWord",
    "admit",
    "admit_async",
    "collect",
    "collect_async",
    "expect",
    "is_action_name",
    "is_key_callable",
    "is_refusal_code",
    "parse_envelope",
    "read_envelope",
    "signed_text",
]
