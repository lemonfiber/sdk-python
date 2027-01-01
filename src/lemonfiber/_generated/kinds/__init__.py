# Copyright (c) 2026 NightWorksIO
"""Every kind's envelope, and the shapes only that kind carries.

Generated from the contract vendored in `contract/`. Do not edit: `just generate` rewrites it,
and CI fails on any difference.
"""

from . import administrator_reset as _administrator_reset
from . import admission as _admission
from . import adoption as _adoption
from . import alert as _alert
from . import alerts as _alerts
from . import announce as _announce
from . import approval as _approval
from . import archives as _archives
from . import askable as _askable
from . import askable_kinds as _askable_kinds
from . import asked as _asked
from . import automations as _automations
from . import backup as _backup
from . import bandwidth as _bandwidth
from . import beside as _beside
from . import boot as _boot
from . import bundle as _bundle
from . import caller as _caller
from . import capabilities as _capabilities
from . import catalogue as _catalogue
from . import certificate as _certificate
from . import channels as _channels
from . import cleanup as _cleanup
from . import clients as _clients
from . import config as _config
from . import copying as _copying
from . import credentials as _credentials
from . import cross_seed as _cross_seed
from . import dashboard as _dashboard
from . import device_challenge as _device_challenge
from . import device_key as _device_key
from . import device_key_metadata as _device_key_metadata
from . import device_keys as _device_keys
from . import doctor as _doctor
from . import ended as _ended
from . import error as _error
from . import forms as _forms
from . import front_door as _front_door
from . import glossary as _glossary
from . import grant as _grant
from . import guide as _guide
from . import handoff as _handoff
from . import held as _held
from . import history as _history
from . import hosting as _hosting
from . import household as _household
from . import import_ as _import_
from . import in_flight as _in_flight
from . import invitation as _invitation
from . import job as _job
from . import key_claim as _key_claim
from . import keys as _keys
from . import lifecycle as _lifecycle
from . import log as _log
from . import logs as _logs
from . import logs_exported as _logs_exported
from . import metrics as _metrics
from . import metrics_dashboard as _metrics_dashboard
from . import migration as _migration
from . import minted_key as _minted_key
from . import music as _music
from . import news as _news
from . import news_items as _news_items
from . import notify as _notify
from . import notify_heard as _notify_heard
from . import notify_mine as _notify_mine
from . import outbound as _outbound
from . import pairing as _pairing
from . import part_way as _part_way
from . import password as _password
from . import pausing as _pausing
from . import play as _play
from . import playback_stats as _playback_stats
from . import playing as _playing
from . import plugin_catalogue as _plugin_catalogue
from . import plugin_claims as _plugin_claims
from . import plugin_conformance as _plugin_conformance
from . import plugin_provenance as _plugin_provenance
from . import plugin_recording as _plugin_recording
from . import plugins as _plugins
from . import preview as _preview
from . import provenance as _provenance
from . import pull as _pull
from . import push_endpoint as _push_endpoint
from . import push_endpoints as _push_endpoints
from . import push_key as _push_key
from . import quality as _quality
from . import queue as _queue
from . import ran as _ran
from . import removal as _removal
from . import renewed as _renewed
from . import repair as _repair
from . import replacement as _replacement
from . import replay as _replay
from . import reset as _reset
from . import restore as _restore
from . import seed as _seed
from . import self_update as _self_update
from . import served as _served
from . import settings as _settings
from . import settled as _settled
from . import setup as _setup
from . import sign_in_code as _sign_in_code
from . import signed_out as _signed_out
from . import space as _space
from . import stack as _stack
from . import standing as _standing
from . import start as _start
from . import status as _status
from . import step as _step
from . import stop_seeding as _stop_seeding
from . import stored as _stored
from . import stuck as _stuck
from . import substitution as _substitution
from . import subtitle_flag as _subtitle_flag
from . import subtitle_languages as _subtitle_languages
from . import subtitles as _subtitles
from . import title as _title
from . import trace as _trace
from . import tuned as _tuned
from . import undo as _undo
from . import uninstall as _uninstall
from . import untuned as _untuned
from . import update as _update
from . import upgrade as _upgrade
from . import upkeep as _upkeep
from . import version as _version
from . import viewing_history as _viewing_history
from . import wake as _wake
from . import walkthrough as _walkthrough
from . import walkthrough_offer as _walkthrough_offer
from . import watch as _watch
from . import watched as _watched
from . import watcher as _watcher
from . import wiring as _wiring
from . import wizard as _wizard
from . import word as _word

from .administrator_reset import *
from .admission import *
from .adoption import *
from .alert import *
from .alerts import *
from .announce import *
from .approval import *
from .archives import *
from .askable import *
from .askable_kinds import *
from .asked import *
from .automations import *
from .backup import *
from .bandwidth import *
from .beside import *
from .boot import *
from .bundle import *
from .caller import *
from .capabilities import *
from .catalogue import *
from .certificate import *
from .channels import *
from .cleanup import *
from .clients import *
from .config import *
from .copying import *
from .credentials import *
from .cross_seed import *
from .dashboard import *
from .device_challenge import *
from .device_key import *
from .device_key_metadata import *
from .device_keys import *
from .doctor import *
from .ended import *
from .error import *
from .forms import *
from .front_door import *
from .glossary import *
from .grant import *
from .guide import *
from .handoff import *
from .held import *
from .history import *
from .hosting import *
from .household import *
from .import_ import *
from .in_flight import *
from .invitation import *
from .job import *
from .key_claim import *
from .keys import *
from .lifecycle import *
from .log import *
from .logs import *
from .logs_exported import *
from .metrics import *
from .metrics_dashboard import *
from .migration import *
from .minted_key import *
from .music import *
from .news import *
from .news_items import *
from .notify import *
from .notify_heard import *
from .notify_mine import *
from .outbound import *
from .pairing import *
from .part_way import *
from .password import *
from .pausing import *
from .play import *
from .playback_stats import *
from .playing import *
from .plugin_catalogue import *
from .plugin_claims import *
from .plugin_conformance import *
from .plugin_provenance import *
from .plugin_recording import *
from .plugins import *
from .preview import *
from .provenance import *
from .pull import *
from .push_endpoint import *
from .push_endpoints import *
from .push_key import *
from .quality import *
from .queue import *
from .ran import *
from .removal import *
from .renewed import *
from .repair import *
from .replacement import *
from .replay import *
from .reset import *
from .restore import *
from .seed import *
from .self_update import *
from .served import *
from .settings import *
from .settled import *
from .setup import *
from .sign_in_code import *
from .signed_out import *
from .space import *
from .stack import *
from .standing import *
from .start import *
from .status import *
from .step import *
from .stop_seeding import *
from .stored import *
from .stuck import *
from .substitution import *
from .subtitle_flag import *
from .subtitle_languages import *
from .subtitles import *
from .title import *
from .trace import *
from .tuned import *
from .undo import *
from .uninstall import *
from .untuned import *
from .update import *
from .upgrade import *
from .upkeep import *
from .version import *
from .viewing_history import *
from .wake import *
from .walkthrough import *
from .walkthrough_offer import *
from .watch import *
from .watched import *
from .watcher import *
from .wiring import *
from .wizard import *
from .word import *

__all__: list[str] = []
__all__ += _administrator_reset.__all__
__all__ += _admission.__all__
__all__ += _adoption.__all__
__all__ += _alert.__all__
__all__ += _alerts.__all__
__all__ += _announce.__all__
__all__ += _approval.__all__
__all__ += _archives.__all__
__all__ += _askable.__all__
__all__ += _askable_kinds.__all__
__all__ += _asked.__all__
__all__ += _automations.__all__
__all__ += _backup.__all__
__all__ += _bandwidth.__all__
__all__ += _beside.__all__
__all__ += _boot.__all__
__all__ += _bundle.__all__
__all__ += _caller.__all__
__all__ += _capabilities.__all__
__all__ += _catalogue.__all__
__all__ += _certificate.__all__
__all__ += _channels.__all__
__all__ += _cleanup.__all__
__all__ += _clients.__all__
__all__ += _config.__all__
__all__ += _copying.__all__
__all__ += _credentials.__all__
__all__ += _cross_seed.__all__
__all__ += _dashboard.__all__
__all__ += _device_challenge.__all__
__all__ += _device_key.__all__
__all__ += _device_key_metadata.__all__
__all__ += _device_keys.__all__
__all__ += _doctor.__all__
__all__ += _ended.__all__
__all__ += _error.__all__
__all__ += _forms.__all__
__all__ += _front_door.__all__
__all__ += _glossary.__all__
__all__ += _grant.__all__
__all__ += _guide.__all__
__all__ += _handoff.__all__
__all__ += _held.__all__
__all__ += _history.__all__
__all__ += _hosting.__all__
__all__ += _household.__all__
__all__ += _import_.__all__
__all__ += _in_flight.__all__
__all__ += _invitation.__all__
__all__ += _job.__all__
__all__ += _key_claim.__all__
__all__ += _keys.__all__
__all__ += _lifecycle.__all__
__all__ += _log.__all__
__all__ += _logs.__all__
__all__ += _logs_exported.__all__
__all__ += _metrics.__all__
__all__ += _metrics_dashboard.__all__
__all__ += _migration.__all__
__all__ += _minted_key.__all__
__all__ += _music.__all__
__all__ += _news.__all__
__all__ += _news_items.__all__
__all__ += _notify.__all__
__all__ += _notify_heard.__all__
__all__ += _notify_mine.__all__
__all__ += _outbound.__all__
__all__ += _pairing.__all__
__all__ += _part_way.__all__
__all__ += _password.__all__
__all__ += _pausing.__all__
__all__ += _play.__all__
__all__ += _playback_stats.__all__
__all__ += _playing.__all__
__all__ += _plugin_catalogue.__all__
__all__ += _plugin_claims.__all__
__all__ += _plugin_conformance.__all__
__all__ += _plugin_provenance.__all__
__all__ += _plugin_recording.__all__
__all__ += _plugins.__all__
__all__ += _preview.__all__
__all__ += _provenance.__all__
__all__ += _pull.__all__
__all__ += _push_endpoint.__all__
__all__ += _push_endpoints.__all__
__all__ += _push_key.__all__
__all__ += _quality.__all__
__all__ += _queue.__all__
__all__ += _ran.__all__
__all__ += _removal.__all__
__all__ += _renewed.__all__
__all__ += _repair.__all__
__all__ += _replacement.__all__
__all__ += _replay.__all__
__all__ += _reset.__all__
__all__ += _restore.__all__
__all__ += _seed.__all__
__all__ += _self_update.__all__
__all__ += _served.__all__
__all__ += _settings.__all__
__all__ += _settled.__all__
__all__ += _setup.__all__
__all__ += _sign_in_code.__all__
__all__ += _signed_out.__all__
__all__ += _space.__all__
__all__ += _stack.__all__
__all__ += _standing.__all__
__all__ += _start.__all__
__all__ += _status.__all__
__all__ += _step.__all__
__all__ += _stop_seeding.__all__
__all__ += _stored.__all__
__all__ += _stuck.__all__
__all__ += _substitution.__all__
__all__ += _subtitle_flag.__all__
__all__ += _subtitle_languages.__all__
__all__ += _subtitles.__all__
__all__ += _title.__all__
__all__ += _trace.__all__
__all__ += _tuned.__all__
__all__ += _undo.__all__
__all__ += _uninstall.__all__
__all__ += _untuned.__all__
__all__ += _update.__all__
__all__ += _upgrade.__all__
__all__ += _upkeep.__all__
__all__ += _version.__all__
__all__ += _viewing_history.__all__
__all__ += _wake.__all__
__all__ += _walkthrough.__all__
__all__ += _walkthrough_offer.__all__
__all__ += _watch.__all__
__all__ += _watched.__all__
__all__ += _watcher.__all__
__all__ += _wiring.__all__
__all__ += _wizard.__all__
__all__ += _word.__all__
