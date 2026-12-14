# The Sims 4 - Automatic University Take Notes ONLY
# Automatically selects the native Take Notes tone during university classes.
# Does not enroll Sims or alter work, leave, attendance, or class schedules.

import sims4.log
from away_actions.away_action_tracker import AwayActionTracker
from careers.career_base import CareerBase
from sims.university.university_enums import EnrollmentStatus

logger = sims4.log.Logger('AutomaticUniversityTakeNotes')
_AWAY_ACTION_TRACKER_PATCH_MARKER = '_automatic_university_take_notes_away_action_tracker_patched'
_CAREER_TONE_PATCH_MARKER = '_automatic_university_take_notes_career_tone_patched'

def _tuning_name(tuning):
    """Get a stable, lowercase identifier from a tuning instance."""
    if tuning is None:
        return ''

    try:
        name = getattr(tuning, '__name__', None)
        if name:
            return str(name).lower().replace('_', '').replace(' ', '')
    except Exception:
        pass

    try:
        name = getattr(tuning, 'name', None)
        if name:
            return str(name).lower().replace('_', '').replace(' ', '')
    except Exception:
        pass

    try:
        return str(tuning).lower().replace('_', '').replace(' ', '')
    except Exception:
        return ''

def _has_active_university_enrollment(sim_info):
    """Return True for any Sim currently enrolled or on academic probation."""
    try:
        if sim_info is None:
            return False
        tracker = getattr(sim_info, 'degree_tracker', None)
        if tracker is None:
            return False
        return tracker.get_enrollment_status() in (
            EnrollmentStatus.ENROLLED,
            EnrollmentStatus.PROBATION
        )
    except Exception as exc:
        logger.error('Could not validate university enrollment for Sim {}: {}', sim_info, exc)
        return False

def _find_take_notes_tone(career):
    """Find the tuned university away action that represents Take Notes."""
    try:
        for tone in career.get_available_tones_gen():
            tone_name = _tuning_name(tone)
            if 'takenotes' in tone_name:
                return tone
    except Exception as exc:
        logger.error('Could not inspect university class tones for career {}: {}', career, exc)
    return None

if not getattr(AwayActionTracker, _AWAY_ACTION_TRACKER_PATCH_MARKER, False):
    _original_is_sim_info_valid_to_run_away_actions = AwayActionTracker.is_sim_info_valid_to_run_away_actions

    def _auto_university_allow_scoped_npc_away_action(self):
        if getattr(self, '_aue_allow_university_take_notes', False):
            return True
        return _original_is_sim_info_valid_to_run_away_actions(self)

    AwayActionTracker.is_sim_info_valid_to_run_away_actions = _auto_university_allow_scoped_npc_away_action
    setattr(AwayActionTracker, _AWAY_ACTION_TRACKER_PATCH_MARKER, True)


if not getattr(CareerBase, _CAREER_TONE_PATCH_MARKER, False):
    _original_start_tones = CareerBase.start_tones

    def _auto_university_start_tones(self):
        sim_info = getattr(self, 'sim_info', None)
        if (getattr(self, 'is_course_slot', False)
                and _has_active_university_enrollment(sim_info)):
            tracker = getattr(sim_info, 'away_action_tracker', None)
            if tracker is None:
                logger.error('No AwayActionTracker for enrolled Sim {}', sim_info)
                return
            take_notes_tone = _find_take_notes_tone(self)
            if take_notes_tone is None:
                logger.error('Take Notes tone was not found for university course career {}', self)
                return

            try:
                tracker.add_on_away_action_started_callback(self._on_tone_started)
                tracker.add_on_away_action_ended_callback(self._on_tone_ended)
                tracker._aue_allow_university_take_notes = True
                try:
                    tracker.create_and_apply_away_action(take_notes_tone)
                finally:
                    tracker._aue_allow_university_take_notes = False
                logger.info(
                    'University class tone set to Take Notes: Sim={} Career={} Tone={}',
                    sim_info, self, take_notes_tone
                )
                return
            except Exception as exc:
                logger.error('Could not apply Take Notes tone for enrolled Sim {}: {}', sim_info, exc)
                return

        return _original_start_tones(self)

    CareerBase.start_tones = _auto_university_start_tones
    setattr(CareerBase, _CAREER_TONE_PATCH_MARKER, True)
