# The script of the game goes in this file.


# The game starts here.

default day1_command_claim = ""
default day1_briefing_describe_choice = ""
default day1_briefing_generous_leaf = ""
default day1_briefing_shared_split_stop = ""
default day1_briefing_contained_wrong = ""
default day1_briefing_procedural_leaf = ""
default day2_interstitial_choice = ""
default day3_joint_line_choice = ""
default day4_hearing_approach = ""
default day3_search_response = ""
default truth_conclusion = ""
default eli_message_choice = None
default eli_record_addendum = None
default day2_care_approach = ""
default day2_care_second = ""
default day3_jack_self_assessment = ""
default day4_hearing_cp1 = ""
default day4_hearing_cp3 = ""
default day4_iria_judgment = ""
default day4_endorse_coherent = False
default day4_amendment = ""
default jack_institutional_standing = ""
default iria_institutional_standing = ""

label start:

    stop music fadeout 1.0

    call prologue_m1 from _call_prologue_m1
    call day1_morning from _call_day1_morning
    call day1_briefing from _call_day1_briefing
    call day2_callback from _call_day2_callback
    call day2_interstitial from _call_day2_interstitial
    call day3_evening from _call_day3_evening
    call day4_hearing from _call_day4_hearing
    call endings from _call_endings
    call credits from _call_credits_main

    return
