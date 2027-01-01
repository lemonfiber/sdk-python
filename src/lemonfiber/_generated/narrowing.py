# Copyright (c) 2026 NightWorksIO
"""The signature that narrows an envelope to one kind.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

import typing

from .envelope import Envelope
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


class KindNarrowing(typing.Protocol):
    """Narrows an envelope to the one kind it is expected to be."""

    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["administrator-reset"], /
    ) -> AdministratorResetEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["admission"], /) -> AdmissionEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["adoption"], /) -> AdoptionEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["alert"], /) -> AlertEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["alerts"], /) -> AlertsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["announce"], /) -> AnnounceEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["approval"], /) -> ApprovalEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["archives"], /) -> ArchivesEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["askable"], /) -> AskableEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["askable-kinds"], /
    ) -> AskableKindsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["asked"], /) -> AskedEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["automations"], /) -> AutomationsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["backup"], /) -> BackupEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["bandwidth"], /) -> BandwidthEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["beside"], /) -> BesideEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["boot"], /) -> BootEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["bundle"], /) -> BundleEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["caller"], /) -> CallerEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["capabilities"], /
    ) -> CapabilitiesEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["catalogue"], /) -> CatalogueEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["certificate"], /) -> CertificateEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["channels"], /) -> ChannelsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["cleanup"], /) -> CleanupEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["clients"], /) -> ClientsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["config"], /) -> ConfigEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["copying"], /) -> CopyingEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["credentials"], /) -> CredentialsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["cross-seed"], /) -> CrossSeedEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["dashboard"], /) -> DashboardEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["device-challenge"], /
    ) -> DeviceChallengeEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["device-key"], /) -> DeviceKeyEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["device-key-metadata"], /
    ) -> DeviceKeyMetadataEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["device-keys"], /) -> DeviceKeysEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["doctor"], /) -> DoctorEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["ended"], /) -> EndedEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["error"], /) -> ErrorEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["forms"], /) -> FormsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["front-door"], /) -> FrontDoorEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["glossary"], /) -> GlossaryEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["grant"], /) -> GrantEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["guide"], /) -> GuideEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["handoff"], /) -> HandoffEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["held"], /) -> HeldEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["history"], /) -> HistoryEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["hosting"], /) -> HostingEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["household"], /) -> HouseholdEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["import"], /) -> ImportEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["in-flight"], /) -> InFlightEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["invitation"], /) -> InvitationEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["job"], /) -> JobEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["key-claim"], /) -> KeyClaimEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["keys"], /) -> KeysEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["lifecycle"], /) -> LifecycleEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["log"], /) -> LogEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["logs"], /) -> LogsEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["logs-exported"], /
    ) -> LogsExportedEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["metrics"], /) -> MetricsEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["metrics-dashboard"], /
    ) -> MetricsDashboardEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["migration"], /) -> MigrationEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["minted-key"], /) -> MintedKeyEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["music"], /) -> MusicEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["news"], /) -> NewsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["news-items"], /) -> NewsItemsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["notify"], /) -> NotifyEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["notify-heard"], /
    ) -> NotifyHeardEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["notify-mine"], /) -> NotifyMineEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["outbound"], /) -> OutboundEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["pairing"], /) -> PairingEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["part-way"], /) -> PartWayEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["password"], /) -> PasswordEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["pausing"], /) -> PausingEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["play"], /) -> PlayEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["playback-stats"], /
    ) -> PlaybackStatsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["playing"], /) -> PlayingEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["plugin-catalogue"], /
    ) -> PluginCatalogueEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["plugin-claims"], /
    ) -> PluginClaimsEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["plugin-conformance"], /
    ) -> PluginConformanceEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["plugin-provenance"], /
    ) -> PluginProvenanceEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["plugin-recording"], /
    ) -> PluginRecordingEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["plugins"], /) -> PluginsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["preview"], /) -> PreviewEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["provenance"], /) -> ProvenanceEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["pull"], /) -> PullEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["push-endpoint"], /
    ) -> PushEndpointEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["push-endpoints"], /
    ) -> PushEndpointsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["push-key"], /) -> PushKeyEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["quality"], /) -> QualityEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["queue"], /) -> QueueEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["ran"], /) -> RanEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["removal"], /) -> RemovalEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["renewed"], /) -> RenewedEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["repair"], /) -> RepairEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["replacement"], /) -> ReplacementEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["replay"], /) -> ReplayEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["reset"], /) -> ResetEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["restore"], /) -> RestoreEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["seed"], /) -> SeedEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["self-update"], /) -> SelfUpdateEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["served"], /) -> ServedEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["settings"], /) -> SettingsEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["settled"], /) -> SettledEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["setup"], /) -> SetupEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["sign-in-code"], /) -> SignInCodeEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["signed-out"], /) -> SignedOutEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["space"], /) -> SpaceEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["stack"], /) -> StackEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["standing"], /) -> StandingEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["start"], /) -> StartEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["status"], /) -> StatusEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["step"], /) -> StepEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["stop-seeding"], /
    ) -> StopSeedingEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["stored"], /) -> StoredEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["stuck"], /) -> StuckEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["substitution"], /
    ) -> SubstitutionEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["subtitle-flag"], /
    ) -> SubtitleFlagEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["subtitle-languages"], /
    ) -> SubtitleLanguagesEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["subtitles"], /) -> SubtitlesEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["title"], /) -> TitleEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["trace"], /) -> TraceEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["tuned"], /) -> TunedEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["undo"], /) -> UndoEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["uninstall"], /) -> UninstallEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["untuned"], /) -> UntunedEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["update"], /) -> UpdateEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["upgrade"], /) -> UpgradeEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["upkeep"], /) -> UpkeepEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["version"], /) -> VersionEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["viewing-history"], /
    ) -> ViewingHistoryEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["wake"], /) -> WakeEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["walkthrough"], /) -> WalkthroughEnvelope: ...
    @typing.overload
    def __call__(
        self, envelope: Envelope, kind: typing.Literal["walkthrough-offer"], /
    ) -> WalkthroughOfferEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["watch"], /) -> WatchEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["watched"], /) -> WatchedEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["watcher"], /) -> WatcherEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["wiring"], /) -> WiringEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["wizard"], /) -> WizardEnvelope: ...
    @typing.overload
    def __call__(self, envelope: Envelope, kind: typing.Literal["word"], /) -> WordEnvelope: ...


__all__ = [
    "KindNarrowing",
]
