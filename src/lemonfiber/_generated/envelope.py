# Copyright (c) 2026 NightWorksIO
"""Every kind the server may send, and the envelope of any of them.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .kinds import (
    AdministratorResetEnvelope,
    AdmissionEnvelope,
    AdoptionEnvelope,
    AlertEnvelope,
    AlertsEnvelope,
    AnnounceEnvelope,
    ApprovalEnvelope,
    ArchivesEnvelope,
    AskableEnvelope,
    AskableKindsEnvelope,
    AskedEnvelope,
    AutomationsEnvelope,
    BackupEnvelope,
    BandwidthEnvelope,
    BesideEnvelope,
    BootEnvelope,
    BundleEnvelope,
    CallerEnvelope,
    CapabilitiesEnvelope,
    CatalogueEnvelope,
    CertificateEnvelope,
    ChannelsEnvelope,
    CleanupEnvelope,
    ClientsEnvelope,
    ConfigEnvelope,
    CopyingEnvelope,
    CredentialsEnvelope,
    CrossSeedEnvelope,
    DashboardEnvelope,
    DeviceChallengeEnvelope,
    DeviceKeyEnvelope,
    DeviceKeyMetadataEnvelope,
    DeviceKeysEnvelope,
    DoctorEnvelope,
    EndedEnvelope,
    ErrorEnvelope,
    FormsEnvelope,
    FrontDoorEnvelope,
    GlossaryEnvelope,
    GrantEnvelope,
    GuideEnvelope,
    HandoffEnvelope,
    HeldEnvelope,
    HistoryEnvelope,
    HostingEnvelope,
    HouseholdEnvelope,
    ImportEnvelope,
    InFlightEnvelope,
    InvitationEnvelope,
    JobEnvelope,
    KeyClaimEnvelope,
    KeysEnvelope,
    LifecycleEnvelope,
    LogEnvelope,
    LogsEnvelope,
    LogsExportedEnvelope,
    MetricsDashboardEnvelope,
    MetricsEnvelope,
    MigrationEnvelope,
    MintedKeyEnvelope,
    MusicEnvelope,
    NewsEnvelope,
    NewsItemsEnvelope,
    NotifyEnvelope,
    NotifyHeardEnvelope,
    NotifyMineEnvelope,
    OutboundEnvelope,
    PairingEnvelope,
    PartWayEnvelope,
    PasswordEnvelope,
    PausingEnvelope,
    PlayEnvelope,
    PlaybackStatsEnvelope,
    PlayingEnvelope,
    PluginCatalogueEnvelope,
    PluginClaimsEnvelope,
    PluginConformanceEnvelope,
    PluginProvenanceEnvelope,
    PluginRecordingEnvelope,
    PluginsEnvelope,
    PreviewEnvelope,
    ProvenanceEnvelope,
    PullEnvelope,
    PushEndpointEnvelope,
    PushEndpointsEnvelope,
    PushKeyEnvelope,
    QualityEnvelope,
    QueueEnvelope,
    RanEnvelope,
    RemovalEnvelope,
    RenewedEnvelope,
    RepairEnvelope,
    ReplacementEnvelope,
    ReplayEnvelope,
    ResetEnvelope,
    RestoreEnvelope,
    SeedEnvelope,
    SelfUpdateEnvelope,
    ServedEnvelope,
    SettingsEnvelope,
    SettledEnvelope,
    SetupEnvelope,
    SignInCodeEnvelope,
    SignedOutEnvelope,
    SpaceEnvelope,
    StackEnvelope,
    StandingEnvelope,
    StartEnvelope,
    StatusEnvelope,
    StepEnvelope,
    StopSeedingEnvelope,
    StoredEnvelope,
    StuckEnvelope,
    SubstitutionEnvelope,
    SubtitleFlagEnvelope,
    SubtitleLanguagesEnvelope,
    SubtitlesEnvelope,
    TitleEnvelope,
    TraceEnvelope,
    TunedEnvelope,
    UndoEnvelope,
    UninstallEnvelope,
    UntunedEnvelope,
    UpdateEnvelope,
    UpgradeEnvelope,
    UpkeepEnvelope,
    VersionEnvelope,
    ViewingHistoryEnvelope,
    WakeEnvelope,
    WalkthroughEnvelope,
    WalkthroughOfferEnvelope,
    WatchEnvelope,
    WatchedEnvelope,
    WatcherEnvelope,
    WiringEnvelope,
    WizardEnvelope,
    WordEnvelope,
)

CONTRACT_API_VERSION: typing.Final = 1
"""The wire version these shapes were generated for."""

type Kind = typing.Literal[
    "administrator-reset",
    "admission",
    "adoption",
    "alert",
    "alerts",
    "announce",
    "approval",
    "archives",
    "askable",
    "askable-kinds",
    "asked",
    "automations",
    "backup",
    "bandwidth",
    "beside",
    "boot",
    "bundle",
    "caller",
    "capabilities",
    "catalogue",
    "certificate",
    "channels",
    "cleanup",
    "clients",
    "config",
    "copying",
    "credentials",
    "cross-seed",
    "dashboard",
    "device-challenge",
    "device-key",
    "device-key-metadata",
    "device-keys",
    "doctor",
    "ended",
    "error",
    "forms",
    "front-door",
    "glossary",
    "grant",
    "guide",
    "handoff",
    "held",
    "history",
    "hosting",
    "household",
    "import",
    "in-flight",
    "invitation",
    "job",
    "key-claim",
    "keys",
    "lifecycle",
    "log",
    "logs",
    "logs-exported",
    "metrics",
    "metrics-dashboard",
    "migration",
    "minted-key",
    "music",
    "news",
    "news-items",
    "notify",
    "notify-heard",
    "notify-mine",
    "outbound",
    "pairing",
    "part-way",
    "password",
    "pausing",
    "play",
    "playback-stats",
    "playing",
    "plugin-catalogue",
    "plugin-claims",
    "plugin-conformance",
    "plugin-provenance",
    "plugin-recording",
    "plugins",
    "preview",
    "provenance",
    "pull",
    "push-endpoint",
    "push-endpoints",
    "push-key",
    "quality",
    "queue",
    "ran",
    "removal",
    "renewed",
    "repair",
    "replacement",
    "replay",
    "reset",
    "restore",
    "seed",
    "self-update",
    "served",
    "settings",
    "settled",
    "setup",
    "sign-in-code",
    "signed-out",
    "space",
    "stack",
    "standing",
    "start",
    "status",
    "step",
    "stop-seeding",
    "stored",
    "stuck",
    "substitution",
    "subtitle-flag",
    "subtitle-languages",
    "subtitles",
    "title",
    "trace",
    "tuned",
    "undo",
    "uninstall",
    "untuned",
    "update",
    "upgrade",
    "upkeep",
    "version",
    "viewing-history",
    "wake",
    "walkthrough",
    "walkthrough-offer",
    "watch",
    "watched",
    "watcher",
    "wiring",
    "wizard",
    "word",
]
"""The name of every kind the server may send."""

KINDS: typing.Final[frozenset[Kind]] = frozenset(typing.get_args(Kind.__value__))
"""Every kind the server may send."""

type Envelope = (
    AdministratorResetEnvelope
    | AdmissionEnvelope
    | AdoptionEnvelope
    | AlertEnvelope
    | AlertsEnvelope
    | AnnounceEnvelope
    | ApprovalEnvelope
    | ArchivesEnvelope
    | AskableEnvelope
    | AskableKindsEnvelope
    | AskedEnvelope
    | AutomationsEnvelope
    | BackupEnvelope
    | BandwidthEnvelope
    | BesideEnvelope
    | BootEnvelope
    | BundleEnvelope
    | CallerEnvelope
    | CapabilitiesEnvelope
    | CatalogueEnvelope
    | CertificateEnvelope
    | ChannelsEnvelope
    | CleanupEnvelope
    | ClientsEnvelope
    | ConfigEnvelope
    | CopyingEnvelope
    | CredentialsEnvelope
    | CrossSeedEnvelope
    | DashboardEnvelope
    | DeviceChallengeEnvelope
    | DeviceKeyEnvelope
    | DeviceKeyMetadataEnvelope
    | DeviceKeysEnvelope
    | DoctorEnvelope
    | EndedEnvelope
    | ErrorEnvelope
    | FormsEnvelope
    | FrontDoorEnvelope
    | GlossaryEnvelope
    | GrantEnvelope
    | GuideEnvelope
    | HandoffEnvelope
    | HeldEnvelope
    | HistoryEnvelope
    | HostingEnvelope
    | HouseholdEnvelope
    | ImportEnvelope
    | InFlightEnvelope
    | InvitationEnvelope
    | JobEnvelope
    | KeyClaimEnvelope
    | KeysEnvelope
    | LifecycleEnvelope
    | LogEnvelope
    | LogsEnvelope
    | LogsExportedEnvelope
    | MetricsEnvelope
    | MetricsDashboardEnvelope
    | MigrationEnvelope
    | MintedKeyEnvelope
    | MusicEnvelope
    | NewsEnvelope
    | NewsItemsEnvelope
    | NotifyEnvelope
    | NotifyHeardEnvelope
    | NotifyMineEnvelope
    | OutboundEnvelope
    | PairingEnvelope
    | PartWayEnvelope
    | PasswordEnvelope
    | PausingEnvelope
    | PlayEnvelope
    | PlaybackStatsEnvelope
    | PlayingEnvelope
    | PluginCatalogueEnvelope
    | PluginClaimsEnvelope
    | PluginConformanceEnvelope
    | PluginProvenanceEnvelope
    | PluginRecordingEnvelope
    | PluginsEnvelope
    | PreviewEnvelope
    | ProvenanceEnvelope
    | PullEnvelope
    | PushEndpointEnvelope
    | PushEndpointsEnvelope
    | PushKeyEnvelope
    | QualityEnvelope
    | QueueEnvelope
    | RanEnvelope
    | RemovalEnvelope
    | RenewedEnvelope
    | RepairEnvelope
    | ReplacementEnvelope
    | ReplayEnvelope
    | ResetEnvelope
    | RestoreEnvelope
    | SeedEnvelope
    | SelfUpdateEnvelope
    | ServedEnvelope
    | SettingsEnvelope
    | SettledEnvelope
    | SetupEnvelope
    | SignInCodeEnvelope
    | SignedOutEnvelope
    | SpaceEnvelope
    | StackEnvelope
    | StandingEnvelope
    | StartEnvelope
    | StatusEnvelope
    | StepEnvelope
    | StopSeedingEnvelope
    | StoredEnvelope
    | StuckEnvelope
    | SubstitutionEnvelope
    | SubtitleFlagEnvelope
    | SubtitleLanguagesEnvelope
    | SubtitlesEnvelope
    | TitleEnvelope
    | TraceEnvelope
    | TunedEnvelope
    | UndoEnvelope
    | UninstallEnvelope
    | UntunedEnvelope
    | UpdateEnvelope
    | UpgradeEnvelope
    | UpkeepEnvelope
    | VersionEnvelope
    | ViewingHistoryEnvelope
    | WakeEnvelope
    | WalkthroughEnvelope
    | WalkthroughOfferEnvelope
    | WatchEnvelope
    | WatchedEnvelope
    | WatcherEnvelope
    | WiringEnvelope
    | WizardEnvelope
    | WordEnvelope
)
"""The envelope of any kind, told apart by its `kind`."""


__all__ = [
    "CONTRACT_API_VERSION",
    "Envelope",
    "KINDS",
    "Kind",
]
