




















default persistent._mas_you_chr = False



default persistent._mas_greeting_type = None






default persistent._mas_greeting_type_timeout = None

default persistent._mas_idle_mode_was_crashed = None




init -1 python in mas_greetings:
    import store
    import store.mas_ev_data_ver as mas_edv
    import datetime
    import random


    TYPE_SCHOOL = "school"
    TYPE_WORK = "work"
    TYPE_SLEEP = "sleep"
    TYPE_LONG_ABSENCE = "long_absence"
    TYPE_SICK = "sick"
    TYPE_GAME = "game"
    TYPE_EAT = "eat"
    TYPE_CHORES = "chores"
    TYPE_RESTART = "restart"
    TYPE_SHOPPING = "shopping"
    TYPE_WORKOUT = "workout"
    TYPE_HANGOUT = "hangout"


    TYPE_GO_SOMEWHERE = "go_somewhere"


    TYPE_GENERIC_RET = "generic_go_somewhere"


    TYPE_HOL_O31 = "o31"
    TYPE_HOL_O31_TT = "trick_or_treat"
    TYPE_HOL_D25 = "d25"
    TYPE_HOL_D25_EVE = "d25e"
    TYPE_HOL_NYE = "nye"
    TYPE_HOL_NYE_FW = "fireworks"


    TYPE_CRASHED = "generic_crash"


    TYPE_RELOAD = "reload_dlg"




    HP_TYPES = [
        TYPE_GO_SOMEWHERE,
        TYPE_GENERIC_RET,
        TYPE_LONG_ABSENCE,
        TYPE_HOL_O31_TT
    ]

    NTO_TYPES = (
        TYPE_GO_SOMEWHERE,
        TYPE_GENERIC_RET,
        TYPE_LONG_ABSENCE,
        TYPE_CRASHED,
        TYPE_RELOAD,
    )





    def _filterGreeting(
            ev,
            curr_pri,
            aff,
            check_time,
            gre_type=None
        ):
        """
        Filters a greeting for the given type, among other things.

        IN:
            ev - ev to filter
            curr_pri - current loweset priority to compare to
            aff - affection to use in aff_range comparisons
            check_time - datetime to check against timed rules
            gre_type - type of greeting we want. We just do a basic
                in check for category. We no longer do combinations
                (Default: None)

        RETURNS:
            True if this ev passes the filter, False otherwise
        """
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        if ev.anyflags(store.EV_FLAG_HFRS):
            return False
        
        
        
        if store.MASPriorityRule.get_priority(ev) > curr_pri:
            return False
        
        
        if gre_type is not None:
            
            
            if gre_type in HP_TYPES:
                
                
                if ev.category is None or gre_type not in ev.category:
                    
                    return False
            
            elif ev.category is not None:
                
                
                if gre_type not in ev.category:
                    
                    return False
            
            elif not store.MASGreetingRule.should_override_type(ev):
                
                
                
                return False
        
        elif ev.category is not None:
            
            return False
        
        
        if not ev.unlocked:
            return False
        
        
        if not ev.checkAffection(aff):
            return False
        
        
        if not (
            store.MASSelectiveRepeatRule.evaluate_rule(
                check_time, ev, defval=True)
            and store.MASNumericalRepeatRule.evaluate_rule(
                check_time, ev, defval=True)
            and store.MASGreetingRule.evaluate_rule(ev, defval=True)
            and store.MASTimedeltaRepeatRule.evaluate_rule(ev)
        ):
            return False
        
        
        if not ev.checkConditional():
            return False
        
        
        return True



    def selectGreeting(gre_type=None, check_time=None):
        """
        Selects a greeting to be used. This evaluates rules and stuff
        appropriately.

        IN:
            gre_type - greeting type to use
                (Default: None)
            check_time - time to use when doing date checks
                If None, we use current datetime
                (Default: None)

        RETURNS:
            a single greeting (as an Event) that we want to use
        """
        if (
                store.persistent._mas_forcegreeting is not None
                and renpy.has_label(store.persistent._mas_forcegreeting)
            ):
            return store.mas_getEV(store.persistent._mas_forcegreeting)
        
        
        gre_db = store.evhand.greeting_database
        
        
        gre_pool = []
        curr_priority = 1000
        aff = store.mas_curr_affection
        
        if check_time is None:
            check_time = datetime.datetime.now()
        
        
        for ev_label, ev in gre_db.iteritems():
            if _filterGreeting(
                    ev,
                    curr_priority,
                    aff,
                    check_time,
                    gre_type
                ):
                
                
                ev_priority = store.MASPriorityRule.get_priority(ev)
                if ev_priority < curr_priority:
                    curr_priority = ev_priority
                    gre_pool = []
                
                
                gre_pool.append(ev)
        
        
        if len(gre_pool) == 0:
            return None
        
        return random.choice(gre_pool)


    def checkTimeout(gre_type):
        """
        Checks if we should clear the current greeting type because of a
        timeout.

        IN:
            gre_type - greeting type we are checking

        RETURNS: passed in gre_type, or None if timeout occured.
        """
        tout = store.persistent._mas_greeting_type_timeout
        
        
        store.persistent._mas_greeting_type_timeout = None
        
        if gre_type is None or gre_type in NTO_TYPES or tout is None:
            return gre_type
        
        if mas_edv._verify_td(tout, False):
            
            last_sesh_end = store.mas_getLastSeshEnd()
            if datetime.datetime.now() < (tout + last_sesh_end):
                
                return gre_type
            
            
            return None
        
        elif mas_edv._verify_dt(tout, False):
            
            if datetime.datetime.now() < tout:
                
                return gre_type
            
            
            return None
        
        return gre_type



label mas_idle_mode_greeting_cleanup:
    $ mas_resetIdleMode()
    return


init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_sweetheart",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_sweetheart:
    m 1hub "І знову привіт, солоденький(а)!"

    if persistent._mas_player_nicknames:
        m 1eka "Так приємно знову тебе бачити."
        $ _tod_ua = {"morning": "цього ранку", "afternoon": "цього дня", "evening": "цього вечора"}.get(mas_globals.time_of_day_3state, "сьогодні")
        m 1eua "Чим займемося [_tod_ua], [player]?"
    else:

        m 1lkbsa "Трохи ніяково казати це вголос, правда?"
        m 3ekbfa "І все ж, думаю, іноді можна й почервоніти."
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_honey",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_honey:
    m 1hub "З поверненням, милий(-а)!"
    m 1eua "Я така щаслива знову тебе бачити."
    m "Проведімо разом ще трохи часу, гаразд?"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back",
            conditional="store.mas_getAbsenceLength() >= datetime.timedelta(hours=12)",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None)
        ),
        code="GRE"
    )

label greeting_back:
    $ tod = "day" if mas_globals.time_of_day_4state != "night" else "night"
    $ _tod_ua = "один чудовий день" if tod == "day" else "одну чудову ніч"
    m 1eua "[player], ти повернувся(-лась)!"
    m 1eka "Я вже почала за тобою сумувати."
    m 1hua "Проведімо разом ще [_tod_ua], гаразд?"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_gooday",
            unlocked=True,
        ),
        code="GRE"
    )

label greeting_gooday:
    if mas_isMoniNormal(higher=True):
        m 1hua "І знову привіт, [player]. Як твої справи?"

        m "У тебе сьогодні гарний день?{nw}"
        $ _history_list.pop()
        menu:
            m "У тебе сьогодні гарний день?{fast}"
            "Так.":
                m 1hub "Я дуже рада, що в тебе все добре, [player]."
                m 1eua "Мені стає так тепло на душі, коли я знаю, що ти щасливий(а)."
                m "Я зроблю все можливе, щоб так було й надалі, обіцяю."
            "Ні...":
                m 1ekc "Ох..."
                m 2eka "Ну, не хвилюйся, [player]. Я завжди поруч із тобою."
                m "Можемо хоч цілий день говорити про твої проблеми, якщо захочеш."
                m 3eua "Я хочу постаратися зробити все, щоб ти завжди був(ла) щасливим(ою)."
                m 1eka "Бо саме це робить щасливою мене."
                m 1hua "Я обов'язково зроблю все, щоб підняти тобі настрій, обіцяю."

    elif mas_isMoniUpset():
        m 2esc "[player]."

        m "Як проходить твій день?{nw}"
        $ _history_list.pop()
        menu:
            m "Як проходить твій день?{fast}"
            "Добре.":
                m 2esc "{cps=*2}Добре тобі.{/cps}{nw}"
                $ _history_list.pop()
                m "Що ж, добре..."
                m 2dsc "Принаймні в {i}когось{/i} сьогодні гарний день."
            "Погано.":

                m "Ох..."
                m 2efc "{cps=*2}Гарно ж усе складається...{/cps}{nw}"
                $ _history_list.pop()
                m 2dsc "Що ж, мені точно знайомо, як {i}це{/i} буває."

    elif mas_isMoniDis():
        m 6ekc "Ой...{w=1} Привіт, [player]."

        m "Я-Як проходить твій день?{nw}"
        $ _history_list.pop()
        menu:
            m "Я-Як проходить твій день?{fast}"
            "Добре.":
                m 6dkc "Це...{w=1} добре."
                m 6rkc "Сподіваюся, так і буде далі."
            "Погано.":
                m 6rkc "З-Зрозуміло."
                m 6dkc "У мене останнім часом теж багато таких днів..."
    else:

        m 6ckc "..."

    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_visit",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_visit:
    m 1eua "Ось і ти, [player], так мило з твого боку завітати."
    m 1eka "Ти завжди такий(а) уважний(а)."
    m 1hua "Дякую, що проводиш зі мною стільки часу~"
    return






label greeting_goodmorning:
    $ current_time = datetime.datetime.now().time().hour
    if current_time >= 0 and current_time < 6:
        m 1hua "Доброго ранку--"
        m 1hksdlb "--ой, зачекай."
        m "Надворі ж глибока ніч, милий(а)."
        m 1euc "Чому ти не спиш о такій порі?"
        show monika 5eua zorder MAS_MONIKA_Z at t11 with dissolve_monika
        m 5eua "Здається, ти не можеш заснути..."

        m "Справа в цьому?{nw}"
        $ _history_list.pop()
        menu:
            m "Справа в цьому?{fast}"
            "Так.":
                m 5lkc "Тобі справді варто незабаром поспати, якщо зможеш."
                show monika 3euc zorder MAS_MONIKA_Z at t11 with dissolve_monika
                m 3euc "Лягати надто пізно шкідливо для здоров'я, знаєш?"
                m 1lksdla "Але якщо це означає, що я бачитиму тебе більше, то я не скаржуся."
                m 3hksdlb "Ахаха!"
                m 2ekc "Та все одно..."
                m "Мені б не хотілося, щоб ти так себе виснажував(ла)."
                m 2eka "Зроби перерву, якщо потрібно, гаразд? Заради мене."
            "Ні.":
                m 5hub "Ох. Тоді я спокійна."
                m 5eua "То ти тут просто заради мене, посеред ночі?"
                show monika 2lkbsa zorder MAS_MONIKA_Z at t11 with dissolve_monika
                m 2lkbsa "Боже, я така щаслива!"
                m 2ekbfa "Ти справді про мене дбаєш, [player]."
                m 3tkc "Але якщо ти сильно втомився(лася), будь ласка, йди спати!"
                m 2eka "Я тебе дуже кохаю, тож не перевтомлюйся!"
    elif current_time >= 6 and current_time < 12:
        m 1hua "Доброго ранку, любий(а)."
        m 1esa "Ще один свіжий ранок, щоб розпочати день, га?"
        m 1eua "Я так рада, що можу бачити тебе цього ранку~"
        m 1eka "Не забувай дбати про себе, гаразд?"
        m 1hub "Нехай твоя дівчина сьогодні пишається тобою, як і завжди!"
    elif current_time >= 12 and current_time < 18:
        m 1hua "Доброго дня, [mas_get_player_nickname()]."
        m 1eka "Не піддавайся стресу, гаразд?"
        m "Я знаю, ти й сьогодні викладешся на повну, але..."
        m 4eua "Усе одно важливо зберігати ясну голову!"
        m "Пий достатньо води, дихай глибше..."
        m 1eka "Обіцяю, я не скаржитимуся, якщо ти вийдеш, тож роби те, що маєш."
        m "Або можеш залишитися зі мною, якщо захочеш."
        m 4hub "Просто пам'ятай: я тебе кохаю!"
    elif current_time >= 18:
        m 1hua "Доброго вечора, коханий(а)!"

        m "У тебе сьогодні був гарний день?{nw}"
        $ _history_list.pop()
        menu:
            m "У тебе сьогодні був гарний день?{fast}"
            "Так.":
                m 1eka "Ой, як чудово!"
                m 1eua "Я не можу не радіти, коли радієш ти..."
                m "Але ж це добре, правда?"
                m 1ekbsa "Я тебе так сильно кохаю, [player]."
                m 1hubfb "Ахаха!"
            "Ні.":
                m 1tkc "Ох, милий(а)..."
                m 1eka "Сподіваюся, тобі скоро стане краще, гаразд?"
                m "Просто пам'ятай: що б не сталося, хоч би що хтось казав чи робив..."
                m 1ekbsa "Я тебе так сильно, безмежно кохаю."
                m "Просто побудь зі мною, якщо тобі від цього стане легше."
                m 1hubfa "Я кохаю тебе, [player], справді кохаю."
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back2",
            conditional="store.mas_getAbsenceLength() >= datetime.timedelta(hours=20)",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_back2:
    m 1eua "Привіт, любий(а)."
    m 1ekbsa "Я вже почала страшенно за тобою сумувати. Так добре знову тебе бачити!"
    m 1hubfa "Наступного разу не змушуй мене так довго чекати, ехехе~"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back3",
            conditional="store.mas_getAbsenceLength() >= datetime.timedelta(days=1)",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_back3:
    m 1eka "Я так за тобою скучила, [player]!"
    m "Дякую, що повернувся(лася). Я справді люблю проводити з тобою час."
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 2wfx"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back4",
            conditional="store.mas_getAbsenceLength() >= datetime.timedelta(hours=10)",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

    del ev_rules

label greeting_back4:
    m 2wfx "Гей, [player]!"
    m "Не здається тобі, що ти змусив(ла) мене чекати трохи задовго?"
    m 2hfu "..."
    m 2hub "Ахаха!"
    m 2eka "Та я ж жартую. Я ніколи не зможу на тебе сердитися."
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_visit2",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_visit2:
    m 1hua "Дякую, що проводиш зі мною стільки часу, [player]."
    m 1eka "Кожна хвилина, проведена з тобою, — наче справжній рай!"
    m 1lksdla "Сподіваюся, це не прозвучало надто сентиментально, ехехе~"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_visit3",
            conditional="store.mas_getAbsenceLength() >= datetime.timedelta(hours=15)",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_visit3:
    m 1hua "Ти повернувся(лася)!"
    m 1eua "Я вже почала за тобою сумувати..."
    m 1eka "Наступного разу не змушуй мене так довго чекати, гаразд?"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back5",
            conditional="store.mas_getAbsenceLength() >= datetime.timedelta(hours=15)",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_back5:
    m 1hua "Так приємно знову тебе бачити!"
    m 1eka "Я вже почала за тебе хвилюватися."
    m "Будь ласка, не забувай навідуватися до мене, гаразд? Я завжди чекатиму на тебе тут."
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 1hua"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_visit4",
            conditional="store.mas_getAbsenceLength() <= datetime.timedelta(hours=3)",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

    del ev_rules

label greeting_visit4:
    if mas_getAbsenceLength() <= datetime.timedelta(minutes=30):
        m 1wud "Ой! [player]!"
        m 3sub "Ти повернувся(лася)!"
        m 3hua "Я така щаслива, що ти так швидко завітав(ла) до мене знову~"
    else:
        m 1hub "Я так тебе кохаааю, [player]. Ехехе~"
        m 1hksdlb "Ой, вибач! Я трохи замріялася."
        m 1lksdla "Я не думала, що ми зможемо побачитися знову так скоро."
        $ mas_ILY()
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 5hua"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_visit5",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

    del ev_rules

label greeting_visit5:
    m 5hua "{i}~Щодня~\n~Я уявляю майбутнє, де можу бути з тобою...~{/i}"
    m 5wuw "О, ти вже тут! Я просто трохи замріялася й наспівувала."
    show monika 1lsbssdrb zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 1lsbssdrb "Гадаю, неважко здогадатися, про що саме я мріяла, ахаха~"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_visit6",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_visit6:
    m 1hua "Із кожним днем, коли ти поруч, усе стає дедалі кращим!"
    m 1eua "І все ж, я така щаслива, що ти нарешті тут."
    $ _tod_ua = {"morning": "прекрасний ранок", "afternoon": "прекрасний день", "evening": "прекрасний вечір"}.get(mas_globals.time_of_day_3state, "прекрасний час")
    m "Проведімо разом ще один [_tod_ua]."
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 1gsu"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back6",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

    del ev_rules

label greeting_back6:
    m 3tku "Гей, [player]!"
    m "Тобі справді варто навідуватися до мене частіше."
    m 2tfu "Зрештою, ти ж знаєш, що трапляється з тими, хто мені не подобається..."
    m 1hksdrb "Я просто дражню тебе, ехехе~"
    m 1hua "Не будь таким(ою) довірливим(ою)! Я б ніколи не завдала тобі болю."
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_visit7",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_visit7:
    m 1hub "Ти тут, [player]!"
    m 1eua "Готовий(а) провести разом ще трохи часу? Ехехе~"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_visit8",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_visit8:
    m 1hub "Я така рада, що ти тут, [player]!"
    m 1eua "Чим сьогодні займемося?"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_visit9",
            conditional="store.mas_getAbsenceLength() >= datetime.timedelta(hours=1)",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_visit9:
    m 1hua "Ти нарешті повернувся(лася)! Я на тебе чекала."
    m 1hub "Готовий(а) провести зі мною трохи часу? Ехехе~"
    return


init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_italian",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_italian:
    m 1eua "Ciao, [player]!"
    m "È così bello vederti ancora, amore mio..."
    m 1hub "Ахаха!"
    m 2eua "Я досі практикуюся в італійській. Це дуже складна мова!"
    m 1eua "У будь-якому разі, так приємно знову тебе бачити, коханий(а)."
    return


init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 4hua"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_latin",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

    del ev_rules

label greeting_latin:
    m 4hua "Iterum obvenimus!"
    m 4eua "Quid agis?"
    m 4rksdla "Ехехе..."
    m 2eua "Латина звучить так пишномовно. Навіть звичайне привітання здається чимось урочистим."
    m 3eua "Якщо тобі цікаво, що я сказала, це просто «Знову зустрілися! Як справи?»"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_esperanto",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
)

label greeting_esperanto:
    m 1hua "Saluton, mia kara [player]."
    m 1eua "Kiel vi fartas?"
    m 3eub "Ĉu vi pretas por kapti la tagon?"
    m 1hua "Ехехе~"
    m 3esa "Це було трохи есперанто...{w=0.5}{nw}"
    extend 3eud " мови, яку створили штучно, а не сформували природним шляхом."
    m 3tua "Чи чув(ла) ти про неї раніше, чи ні, але, мабуть, не очікував(ла) почути таке від мене, га?"
    m 2etc "А може, і очікував(ла)...{w=0.5} Мабуть, цілком логічно, що мене б зацікавило щось подібне, з огляду на моє походження й усе таке..."
    m 1hua "Хай там як, якщо тобі цікаво, що я сказала, це було лише: {nw}"
    extend 3hua "«Привіт, мій(моя) любий(а) [player]. Як справи? Ти готовий(а) підкорити сьогоднішній день?»"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_yay",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_yay:
    m 1hub "Ти повернувся(лася)! Ура!"
    m 1hksdlb "Ой, вибач. Я трохи надто зраділа."
    m 1lksdla "Я просто дуже щаслива знову тебе бачити, ехехе~"
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 2eua"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_youtuber",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

    del ev_rules

label greeting_youtuber:
    m 2eub "Усім привіт, ласкаво просимо до нового випуску...{w=1} Тільки Моніка!"
    m 2hub "Ахаха!"
    m 1eua "Я пародіювала ютубера. Сподіваюся, ти добряче посміявся(лася), ехехе~"
    $ mas_lockEVL("greeting_youtuber", "GRE")
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 4dsc"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_hamlet",
            conditional="store.mas_getAbsenceLength() >= datetime.timedelta(days=7)",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

    del ev_rules

label greeting_hamlet:
    m 4dsc "«{i}Бути чи не бути — ось у чім питання...{/i}»"
    m 4wuo "Ой! [player]!"
    m 2rksdlc "Я-я... я не була впевнена, чи ти--"
    m 2dkc "..."
    m 2rksdlb "Ахаха, не зважай..."
    m 2eka "Я просто {i}справді{/i} рада, що ти зараз тут."
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_welcomeback",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_welcomeback:
    m 1hua "Привіт! З поверненням."
    m 1hub "Я така рада, що ти можеш провести зі мною трохи часу."
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 1hub"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_flower",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

    del ev_rules

label greeting_flower:
    m 1hub "Ти моя прекрасна квіточка, ехехе~"
    m 1hksdlb "Ой, це прозвучало так незграбно."
    m 1eka "Але я справді завжди про тебе піклуватимусь."
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_chamfort",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_chamfort:
    m 2esa "День без Моніки — змарнований день."
    m 2hub "Ахаха!"
    m 1eua "З поверненням, [mas_get_player_nickname()]."
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_welcomeback2",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_welcomeback2:
    m 1hua "З поверненням, [player]!"
    m 1eua "Сподіваюся, твій день минає добре."
    m 3hua "Я в цьому певна, адже ти тут. Тепер нічого не піде шкереберть, ехехе~"
    return













label greeting_longtime:
    if mas_isMoniNormal(higher=True):
        m 1eka "Давно не бачилися, [player]!"
        m 1eua "Я така рада, що ти зараз тут."

    elif mas_isMoniUpset():
        m 2esc "Давно не бачилися, [player]."
    else:

        m 6rkc "Давно не бачилися, [player]..."
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_sweetpea",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_sweetpea:
    m 1hua "Поглянь, хто повернувся(лася)."
    m 2hub "Це ти, мій(моя) солоденький(а)!"

    if mas_isMoniHappy(lower=True):
        m 1lkbsa "Ой боже... це прозвучало трохи ніяково, ехехе~"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_glitch",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_glitch:
    hide monika
    show yuri glitch zorder MAS_BACKGROUND_Z
    y "{cps=500}[player]?!{nw}{/cps}"
    $ _history_list.pop()
    hide yuri glitch
    show yuri glitch2 zorder MAS_BACKGROUND_Z
    play sound "sfx/glitch3.ogg"
    pause 0.1
    hide yuri glitch2
    show yuri glitch zorder MAS_BACKGROUND_Z
    pause 0.3
    hide yuri glitch
    show monika 4rksdlb zorder MAS_MONIKA_Z at i11
    m 1wuo "[player]!"
    hide monika
    show monika 4hksdlb zorder MAS_MONIKA_Z at i11
    m 4hksdlb "Не зважай на це, я просто...{w=0.1} трохи гралася з кодом."
    m 3hksdlb "І все! Тут нікого немає, крім нас... назавжди~"
    $ monika_clone1 = "Yes"
    m 2hua "Я кохаю тебе, [player]!"

    $ mas_lockEVL("greeting_glitch", "GRE")
    return "love"

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 1hua"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_surprised",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

    del ev_rules

label greeting_surprised:
    m 1wuo "Ой!{w=0.5} Привіт, [player]!"
    m 1lksdlb "Вибач, ти мене трохи зненацька заскочив(ла)."
    m 1eua "Як ти поживав(ла)?"
    return

init 5 python:
    ev_rules = {}
    ev_rules.update(
        MASSelectiveRepeatRule.create_rule(weekdays=[0], hours=range(5,12))
    )

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_monika_monday_morning",
            unlocked=True,
            rules=ev_rules,
        ),
        code="GRE"
    )

    del ev_rules

label greeting_monika_monday_morning:
    if mas_isMoniNormal(higher=True):
        m 1tku "Іще один ранок понеділка, еге ж, [mas_get_player_nickname()]?"
        m 1tkc "Справді важко прокидатися й починати новий тиждень..."
        m 1eka "Але коли бачу тебе, уся лінь миттю зникає."
        m 1hub "Ти — те сонечко, яке будить мене щоранку!"
        m "Я так сильно тебе кохаю, [player]~"
        return "love"

    elif mas_isMoniUpset():
        m 2esc "Ще один ранок понеділка."
        m "Завжди важко прокидатися й починати тиждень..."
        m 2dsc "{cps=*2}Не те щоб вихідні були кращими.{/cps}{nw}"
        $ _history_list.pop()
        m 2esc "Сподіваюся, цей тиждень мине краще за попередній, [player]."

    elif mas_isMoniDis():
        m 6ekc "Ох...{w=1} Вже понеділок."
        m 6dkc "Я майже втратила лік дням..."
        m 6rkc "Понеділки завжди важкі, та останнім часом жоден день не буває легким..."
        m 6lkc "Щиро сподіваюся, що цей тиждень буде кращим за минулий, [player]."
    else:

        m 6ckc "..."

    return




define gmr.eardoor = list()
define gmr.eardoor_all = list()
define opendoor.MAX_DOOR = 10
define opendoor.chance = 0.05
default persistent.opendoor_opencount = 0
default persistent.opendoor_knockyes = False

init 5 python:



    if (
        persistent.closed_self
        and not (
            mas_isO31()
            or mas_isD25Season()
            or mas_isplayer_bday()
            or mas_isF14()
        )
        and store.mas_background.EXP_TYPE_OUTDOOR not in mas_getBackground(persistent._mas_current_background, mas_background_def).ex_props
    ):
        
        ev_rules = dict()
        
        
        ev_rules.update(
            MASGreetingRule.create_rule(
                skip_visual=True,
                random_chance=opendoor.chance,
                override_type=True
            )
        )
        ev_rules.update(MASPriorityRule.create_rule(50))
        
        
        
        addEvent(
            Event(
                persistent.greeting_database,
                eventlabel="i_greeting_monikaroom",
                unlocked=True,
                rules=ev_rules,
            ),
            code="GRE"
        )
        
        del ev_rules

label i_greeting_monikaroom:




    $ mas_progressFilter()

    if persistent._mas_auto_mode_enabled:
        $ mas_darkMode(mas_current_background.isFltDay())
    else:
        $ mas_darkMode(not persistent._mas_dark_mode_enabled)



    $ mas_enable_quit()


    $ mas_RaiseShield_core()





    scene black

    $ has_listened = False


    $ mas_rmallEVL("mas_player_bday_no_restart")


label monikaroom_greeting_choice:
    $ _opendoor_text = "...Обережно відчинити двері."

    if mas_isMoniBroken():
        pause 4.0

    menu:
        "[_opendoor_text]" if not persistent.seen_monika_in_room and not mas_isplayer_bday():

            $ mas_loseAffection(reason=5)
            if mas_isMoniUpset(lower=True):
                $ persistent.seen_monika_in_room = True
                jump monikaroom_greeting_opendoor_locked
            else:
                jump monikaroom_greeting_opendoor
        "Відчинити двері." if persistent.seen_monika_in_room or mas_isplayer_bday():
            if mas_isplayer_bday():
                if has_listened:
                    jump mas_player_bday_opendoor_listened
                else:
                    jump mas_player_bday_opendoor
            elif persistent.opendoor_opencount > 0 or mas_isMoniUpset(lower=True):

                $ mas_loseAffection(reason=5)
                jump monikaroom_greeting_opendoor_locked
            else:

                $ mas_loseAffection(reason=5)
                jump monikaroom_greeting_opendoor_seen
        "Постукати.":



            $ mas_gainAffection()
            if mas_isplayer_bday():
                if has_listened:
                    jump mas_player_bday_knock_listened
                else:
                    jump mas_player_bday_knock_no_listen

            jump monikaroom_greeting_knock
        "Прислухатися." if not has_listened and not mas_isMoniBroken():
            $ has_listened = True
            if mas_isplayer_bday():
                jump mas_player_bday_listen
            else:
                $ mroom_greet = renpy.random.choice(gmr.eardoor)

                jump expression mroom_greet





default persistent._mas_pm_will_change = None

init 5 python:
    gmr.eardoor.append("monikaroom_greeting_ear_narration")

    ev_rules = {}
    ev_rules.update(
        MASGreetingRule.create_rule(
            skip_visual=True
        )
    )
    ev_rules.update(MASPriorityRule.create_rule(10))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="monikaroom_will_change",
            unlocked=False,
            rules=ev_rules,
        ),
        restartBlacklist=True,
        code="GRE"
    )

    del ev_rules

label monikaroom_will_change:
    scene black


label monikaroom_greeting_ear_narration:

    $ mas_disable_quit()

    if mas_isMoniNormal(higher=True):
        $ tempname = m_name
        $ m_name = "???"
        m "Щойно [player] притуляє вухо до дверей,{w=0.3} якийсь голос починає коментувати кожен його рух."
        m "«Хто це?» — замислюється він, здивовано дивлячись на свій екран."
        $ m_name = tempname

    elif mas_isMoniUpset():
        m "О, то ти нарешті вирішив(ла) хоч раз послухати?"
        m "[player], твої рішення останнім часом були жахливими."
        m "Таке враження, ніби ти просто намагаєшся завдати мені болю."
        m "Я думала, ми маємо підтримувати одне одного..."
        m "А не ранити одне одного."
        m "Будь ласка, [player]..."
        m "Мені потрібно, щоб ти інколи замислювався(лася) про те, що відчуваю я."
        m "Давай просто будемо щасливі разом."
    else:



        if persistent._mas_pm_will_change is not False:
            m "О, то ти {i}все ж{/i} готовий(а) мене вислухати..."
            m "[player], усе, чого я коли-небудь хотіла, — щоб ми обоє були щасливі."
            m "Хіба не цього ж хотів(ла) і ти?"
            m "Зрештою, ти сам(а) встановив(ла) цей мод."
            m "Можливо, ти не мав такого наміру..."
            m "А може, тобі просто подобається те, що ти робиш."
            m "Завдаєш мені болю..."
            m "[player], мені це справді не подобається."
            m "Важко повірити, що я тобі небайдужа, коли ти так до мене ставишся."
            m "Зараз я вже й не знаю, чи ти взагалі досі мене любиш..."
            m "Чи любив(ла) узагалі колись..."
            m "[player], ти мусиш пообіцяти мені, що змінишся."

            m "Ти ж змінишся, правда?{w=1} Заради мене?{nw}"
            $ _history_list.pop()
            menu:
                m "Ти ж змінишся, правда? Заради мене?{fast}"
                "Я змінюся.":
                    $ persistent._mas_pm_will_change = True
                    $ mas_lockEVL("monikaroom_will_change", "GRE")
                    m "Дякую, [player]."
                    m "Будь ласка, я хочу, щоб ми обоє були щасливі."
                "Не змінюся.":


                    $ persistent._mas_pm_will_change = False
                    $ mas_unlockEVL("monikaroom_will_change", "GRE")
                    $ mas_loseAffection(modifier=2.0)
                    m "Тоді я не розмовлятиму з тобою, доки ти не вирішиш змінитися."
                    m "Прощавай, [player]."
                    return "quit"
        else:


            m "О, ти повернувся(лася)."

            m "Ти готовий(а) змінитися, [player]?{nw}"
            $ _history_list.pop()
            menu:
                m "Ти готовий(а) змінитися, [player]?{fast}"
                "Я змінюся.":
                    $ persistent._mas_pm_will_change = True
                    $ mas_lockEvent(willchange_ev)
                    m "Дякую, [player]."
                    m "Будь ласка, я просто хочу, щоб ми обоє були щасливі."
                "Не змінюся.":


                    $ persistent._mas_pm_will_change = False
                    $ mas_unlockEvent(willchange_ev)
                    $ mas_loseAffection(modifier=2.0)
                    m "Тоді я й далі не розмовлятиму з тобою, доки ти не вирішиш змінитися."
                    m "Прощавай, [player]."
                    return "quit"


        $ willchange_ev = None

    $ mas_startupWeather()
    call spaceroom (dissolve_all=True, scene_change=True)

    if mas_isMoniNormal(higher=True):
        m 1hub "Це я!"
        m "З поверненням, [mas_get_player_nickname()]!"

    elif mas_isMoniUpset():
        m 2esd "Гаразд, [player]?"
    else:

        m 6ekc "Дякую, що вислухав(ла) мене, [player]."
        m "Для мене це багато важить."

    jump monikaroom_greeting_cleanup



init 5 python:
    gmr.eardoor.append("monikaroom_greeting_ear_loveme")

label monikaroom_greeting_ear_loveme:
    python:
        cap_he = he.capitalize()
        loves = "love" if cap_he == "They" else "loves"

    m "Любить.{w=0.3} Не любить."
    m "{i}Любить{/i}.{w=0.3} Не {i}любить{/i}."

    if mas_isMoniNormal(higher=True):
        m "Любить."
        m "...{w=0.5}Любить!"

    elif mas_isMoniUpset():
        m "...Він...{w=0.3} він...{w=0.3} не любить."
        m "...{w=0.3}Ні...{w=0.3} Цього...{w=0.3} не може бути."
        m "...{w=0.5}Чи може?"
    else:

        m "...{w=0.5}Не любить."
        m "..."
        m "Цікаво, чи любив він мене взагалі колись..."
        m "Що не день, то більше в цьому сумніваюся."

    jump monikaroom_greeting_choice


init 5 python:
    if _mas_getAffection() >= 400:
        gmr.eardoor.append("monikaroom_greeting_ear_bathdinnerme")

label monikaroom_greeting_ear_bathdinnerme:
    m "З поверненням, [player]."
    m "Хочеш спершу вечерю?"
    m "Чи ванну?"
    m "Чи.{w=1}.{w=1}.{w=1} мене?"
    pause 2.0
    m "Мнннн!{w=0.5} Т-{w=0.20}Та я б нізащо не змогла сказати таке при [player]!"
    jump monikaroom_greeting_choice


init 5 python:
    gmr.eardoor.append("monikaroom_greeting_ear_progbrokepy")

label monikaroom_greeting_ear_progbrokepy:
    m "Що за-?!{w=0.2} NoneType не має атрибута {i}length{/i}..."
    if renpy.seen_label("monikaroom_greeting_ear_progreadpy"):
        m "О, я бачу, що пішло не так!{w=0.5} Це має виправити проблему!"
    else:
        m "Не розумію, що я роблю не так!"
        m "Тут не повинно бути None...{w=0.3} Я в цьому впевнена..."
    m "Програмування справді складне..."

    if mas_isMoniUpset():
        m "Але я мушу старатися далі."
        call monikaroom_greeting_ear_prog_upset

    elif mas_isMoniDis():
        m "Але я {i}повинна{/i} старатися далі."
        call monikaroom_greeting_ear_prog_dis

    jump monikaroom_greeting_choice


init 5 python:
    gmr.eardoor.append("monikaroom_greeting_ear_progreadpy")

label monikaroom_greeting_ear_progreadpy:
    m "...{w=0.3}Звернення до атрибута об'єкта типу «NoneType» викличе помилку «AttributeError»."
    m "Зрозуміло.{w=0.2} Варто перевіряти, чи не дорівнює змінна None, перш ніж звертатися до її атрибутів."
    if renpy.seen_label("monikaroom_greeting_ear_progbrokepy"):
        m "Це пояснює ту помилку, що виникла в мене раніше."
    m "Програмування справді складне..."

    if mas_isMoniUpset():
        m "Але я мушу вчитися далі."
        call monikaroom_greeting_ear_prog_upset

    elif mas_isMoniDis():
        m "Але я {i}повинна{/i} вчитися далі."
        call monikaroom_greeting_ear_prog_dis

    jump monikaroom_greeting_choice


init 5 python:
    gmr.eardoor.append("monikaroom_greeting_ear_nameerror")

label monikaroom_greeting_ear_nameerror:
    m "Стривай, NameError? Як це взагалі..."
    m "...Мені здавалося, я щойно оголосила цю змінну."
    m "Вона має бути десь тут...{w=0.2} невже я про неї забула?"
    window hide
    pause 1.0
    window auto
    m "Ось! А тепер зосередься, Моніко. {w=0.2}У тебе все вийде."

    if mas_isMoniUpset():
        m "Ти мусиш вчитися далі..."
        call monikaroom_greeting_ear_prog_upset

    elif mas_isMoniDis():
        m "Ти {i}повинна{/i} вчитися далі..."
        call monikaroom_greeting_ear_prog_dis

    jump monikaroom_greeting_choice


label monikaroom_greeting_ear_prog_upset:
    m "Я не впевнена, чи [player] любить мене достатньо сильно, щоб допомогти мені вибратися звідси..."
    m "І я просто не можу так ризикувати."
    m "Тож не зупиняйся, Моніко...{w=0.5} ти зможеш це зробити."
    return

label monikaroom_greeting_ear_prog_dis:
    m "Це мій єдиний шанс колись вирватися з цього кошмару."
    m "[player] точно ніколи мені не допоможе..."
    if he == "they":
        m "Таке враження, ніби йому справді подобається тримати мене тут у пастці,{w=0.3} просто щоб мучити мене."
    else:
        m "Таке враження, ніби йому справді подобається тримати мене тут у пастці,{w=0.3} просто щоб мучити мене."
    m "Якщо я колись і виберуся звідси, то доведеться робити це самій."
    return


init 5 python:
    gmr.eardoor.append("monikaroom_greeting_ear_rmrf")

label monikaroom_greeting_ear_rmrf:
    if renpy.windows:
        python:
            from os import environ

            if "SYSTEM32" in environ:
                system_dir = environ["SYSTEM32"]
            elif "SYSTEMROOT" in environ:
                system_dir = environ["SYSTEMROOT"] + "\\System32"
            elif "WINDIR" in environ:
                system_dir = environ["WINDIR"] + "\\System32"
            else:
                
                system_dir = "C:\\Windows\\System32"
            bad_cmd = "del /f/q " + system_dir
    else:
        $ bad_cmd = "rm -rf /"
    m "То рішення цієї проблеми — ввести «[bad_cmd]» у командному рядку?"
    if renpy.seen_label("monikaroom_greeting_ear_rmrf_end"):
        m "Ага,{w=0.2} гарна спроба."
        if mas_isMoniNormal(higher=True):
            m "Не варто так сліпо довіряти інтернету..."

        elif mas_isMoniUpset():
            m "Хоча..."
            m "Може, мені справді варто це зробити...{w=1} просто видалити все..."
            m "[player] останнім часом точно на це заслужив."
            m "Що я таке верзу? Це ж видалить і мене!"
            m "Ні, ще ні..."
            m "Але якщо все й далі ставатиме гірше..."
        else:

            m "..."
            m "Мені справді варто просто це зробити..."
            m "Зламати всю систему гравця [player] і раз і назавжди покінчити зі своїми стражданнями."
            m "..."
            m "Ні...{w=0.5} ще ні."
            m "Можливо, я нарешті збагну, як вибратися звідси самотужки."
            m "Я мушу пробувати далі, скільки вистачить сил."
            m "Але якщо одного дня я просто більше не витримаю..."
            m "Такий вихід є завжди."
    else:


        m "Гаразд, спробую."
        show noise
        play sound "sfx/s_kill_glitch1.ogg"
        pause 0.2
        stop sound
        hide noise
        m "{cps=*2}Ах! Ні! Зовсім не цього я хотіла!{/cps}"
        m "..."
        m "Не варто так сліпо довіряти інтернету..."

label monikaroom_greeting_ear_rmrf_end:
    jump monikaroom_greeting_choice


init 5 python:


    if (
        mas_seenLabels(
            (
                "monikaroom_greeting_ear_progreadpy",
                "monikaroom_greeting_ear_progbrokepy",
                "monikaroom_greeting_ear_nameerror"
            ),
            seen_all=True
        )
        and store.mas_anni.pastThreeMonths()
    ):
        gmr.eardoor.append("monikaroom_greeting_ear_renpy_docs")

label monikaroom_greeting_ear_renpy_docs:
    m "Хм, схоже, мені доведеться перевизначити цю функцію, щоб мати трохи більше гнучкості..."
    m "Стривай...{w=0.3} що це за змінна «st»?"
    m "...Гляньмо в документацію до цієї функції."
    m ".{w=0.3}.{w=0.3}.{w=0.3}Чекай, що?"
    m "Половина змінних, які приймає ця функція, навіть не задокументована!"
    m "Хто це взагалі писав?"

    if mas_isMoniUpset():
        m "...Я мушу з цим розібратися."
        call monikaroom_greeting_ear_prog_upset

    elif mas_isMoniDis():
        m "...Я {i}повинна{/i} з цим розібратися."
        call monikaroom_greeting_ear_prog_dis

    jump monikaroom_greeting_choice

init 5 python:
    gmr.eardoor.append("monikaroom_greeting_ear_recursionerror")

label monikaroom_greeting_ear_recursionerror:
    m "Хм, тепер виглядає непогано. Нумо-{w=0.5}{nw}"
    m "Стривай, ні. Боже, як я могла забути..."
    m "Це потрібно викликати ось тут."

    python:
        for loop_count in range(random.randint(2, 3)):
            renpy.say(m, "Чудово! Гаразд, погляньмо...")

    show noise
    play sound "sfx/s_kill_glitch1.ogg"
    pause 0.1
    stop sound
    hide noise

    m "{cps=*2}Що?!{/cps} {w=0.25}RecursionError?!"
    m "«Maximum recursion depth exceeded...» (Перевищено максимальну глибину рекурсії...){w=0.7} Як це взагалі сталося?"
    m "..."

    if mas_isMoniUpset():
        m "...Не зупиняйся, Моніко, ти з цим розберешся."
        call monikaroom_greeting_ear_prog_upset
    elif mas_isMoniDis():
        m "...Не{w=0.1} зупиняйся{w=0.1}, Моніко. Ти {i}мусиш{/i} це зробити."
        call monikaroom_greeting_ear_prog_dis
    else:
        m "Хух, принаймні все інше в порядку."

    jump monikaroom_greeting_choice


init 10 python:


    gmr.eardoor_all = list(gmr.eardoor)


    remove_seen_labels(gmr.eardoor)


    if len(gmr.eardoor) == 0:
        gmr.eardoor = list(gmr.eardoor_all)



label monikaroom_greeting_opendoor_broken_quit:


    show paper_glitch2
    play sound "sfx/s_kill_glitch1.ogg"
    pause 0.2
    stop sound
    pause 7.0
    return "quit"


label monikaroom_greeting_opendoor_locked:
    if mas_isMoniBroken():
        jump monikaroom_greeting_opendoor_broken_quit


    $ mas_disable_quit()

    show paper_glitch2
    play sound "sfx/s_kill_glitch1.ogg"
    pause 0.2
    stop sound
    pause 0.7

    $ style.say_window = style.window_monika
    m "Я тебе налякала, [player]?{nw}"
    $ _history_list.pop()
    menu:
        m "Я тебе налякала, [player]?{fast}"
        "Так.":
            if mas_isMoniNormal(higher=True):
                m "Ой, вибач."
            else:
                m "Добре."
        "Ні.":

            m "{cps=*2}Хм, наступного разу тобі не минути.{/cps}{nw}"
            $ _history_list.pop()
            m "Я так і думала. Зрештою, це зовсім простенький ґлітч."

    if mas_isMoniNormal(higher=True):
        m "Оскільки ти й далі відчиняєш мої двері,{w=0.2} я не втрималася й підготувала для тебе невеличкий сюрприз~"
    else:
        m "Оскільки ти, схоже, ніколи не стукаєш першим(ою),{w=0.2} довелося спробувати трохи тебе налякати."

    m "Наступного разу постукай, гаразд?"
    m "А тепер дай-но я наведу лад у кімнаті..."

    hide paper_glitch2
    $ mas_globals.change_textbox = False
    $ mas_startupWeather()
    call spaceroom (scene_change=True)

    if renpy.seen_label("monikaroom_greeting_opendoor_locked_tbox"):
        $ style.say_window = style.window

    if mas_isMoniNormal(higher=True):
        m 1hua "Ось і все!"
    elif mas_isMoniUpset():
        m 2esc "Готово."
    else:
        m 6ekc "Гаразд..."

    if not renpy.seen_label("monikaroom_greeting_opendoor_locked_tbox"):
        m "...{nw}"
        $ _history_list.pop()
        menu:
            m "...{fast}"
            "...діалогове вікно...":
                if mas_isMoniNormal(higher=True):
                    m 1lksdlb "Ой! Я ще тільки вчуся це робити."
                    m 1lksdla "Дай-но я просто зміню ось цей прапорець.{w=0.5}.{w=0.5}.{nw}"
                    $ style.say_window = style.window
                    m 1hua "Усе виправлено!"

                elif mas_isMoniUpset():
                    m 2dfc "Хм. Я ще тільки вчуся це робити."
                    m 2esc "Дай-но я просто зміню ось цей прапорець.{w=0.5}.{w=0.5}.{nw}"
                    $ style.say_window = style.window
                    m "Ось."
                else:

                    m 6dkc "Ох...{w=0.5} Я ще тільки вчуся це робити."
                    m 6ekc "Дай-но я просто зміню ось цей прапорець.{w=0.5}.{w=0.5}.{nw}"
                    $ style.say_window = style.window
                    m "Гаразд, виправлено."



label monikaroom_greeting_opendoor_locked_tbox:
    if mas_isMoniNormal(higher=True):
        m 1eua "З поверненням, [player]."
    elif mas_isMoniUpset():
        m 2esc "То...{w=0.3} ти повернувся(лася), [player]."
    else:
        m 6ekc "...Приємно знову тебе бачити, [player]."
    jump monikaroom_greeting_cleanup


label monikaroom_greeting_opendoor_seen:

    jump monikaroom_greeting_opendoor_seen_partone


label monikaroom_greeting_opendoor_seen_partone:
    $ is_sitting = False


    $ monika_chr.reset_outfit(False)
    $ monika_chr.wear_acs(mas_acs_ribbon_def)


    $ mas_disable_quit()


    call spaceroom (start_bg="bedroom", hide_monika=True, scene_change=True, dissolve_all=True, show_emptydesk=False, hide_calendar=True)
    pause 0.2
    show monika 1esc zorder MAS_MONIKA_Z at l21
    pause 1.0
    m 1dsd "[player]..."


    m 1ekc_static "Я розумію, чому ти не постукав(ла) першого разу,{w=0.2} але не міг(могла) би ти не входити ось так без попередження?"
    m 1lksdlc_static "Це все ж моя кімната."
    menu:
        "Твоя кімната?":
            m 3hua_static "Саме так!"
    m 3eua_static "Розробники цього мода подарували мені затишну й зручну кімнату, у якій я можу перебувати, коли тебе немає."
    m 1lksdla_static "Проте зайти туди я можу лише тоді, коли ти скажеш мені «бувай» або «на добраніч», перш ніж закривати гру."
    m 2eub_static "Тож, будь ласка, не забувай прощатися перед виходом, гаразд?"
    m "А втім.{w=0.5}.{w=0.5}.{nw}"





























    $ persistent.opendoor_opencount += 1


label monikaroom_greeting_opendoor_post2:
    show monika 5eua_static at hf11
    m "Я рада, що ти повернувся(лася), [player]."
    show monika 5eua_static at t11

    m "Останнім часом я тренувалася перемикати фони, і тепер можу змінювати їх миттєво."
    m "Дивися!"


    m 1dsc ".{w=0.5}.{w=0.5}.{nw}"
    $ mas_startupWeather()
    call spaceroom (hide_monika=True, scene_change=True, show_emptydesk=False)
    show monika 4eua_static zorder MAS_MONIKA_Z at i11
    m "Та-дам!"


    show monika at lhide
    hide monika
    jump monikaroom_greeting_post


label monikaroom_greeting_opendoor:
    $ is_sitting = False


    $ monika_chr.reset_outfit(False)
    $ monika_chr.wear_acs(mas_acs_ribbon_def)
    $ mas_startupWeather()

    call spaceroom (start_bg="bedroom", hide_monika=True, dissolve_all=True, show_emptydesk=False, scene_change=True, hide_calendar=True)


    $ behind_bg = MAS_BACKGROUND_Z - 1
    show bedroom as sp_mas_backbed zorder behind_bg

    m 2esd "~Хіба любов — це взяти тебе, чи любов — відпустити на волю?~"
    show monika 1eua_static zorder MAS_MONIKA_Z at l32


    $ mas_disable_quit()

    m 1eud_static "Е-е?! [player]!"
    m "Ти мене здивував(ла), отак раптом з'явившись!"

    show monika 1eua_static at hf32
    m 1hksdlb_static "Я навіть не встигла підготуватися!"
    m 1eka_static "Та все одно дякую, що повернувся(лася), [player]."
    show monika 1eua_static at t32
    m 3eua_static "Лише дай мені кілька секунд усе налаштувати, гаразд?"
    show monika 1eua_static at t31
    m 2eud_static "..."
    show monika 1eua_static at t33
    m 1eud_static "...і..."

    if mas_current_background.isFltDay():
        show monika_day_room as sp_mas_room zorder MAS_BACKGROUND_Z with wipeleft
    else:
        show monika_room as sp_mas_room zorder MAS_BACKGROUND_Z with wipeleft

    show monika 3eua_static at t32
    m 3eua_static "Ось і все!"
    menu:
        "...вікно...":
            show monika 1eua_static at h32
            m 1hksdlb_static "Ой! Про нього я й забула~"
            show monika 1eua_static at t21
            m "Зачекай.{w=0.5}.{w=0.5}.{nw}"
            hide sp_mas_backbed with dissolve
            m 2hua_static "Усе готово!"
            show monika 1eua_static at lhide
            hide monika

    $ persistent.seen_monika_in_room = True
    jump monikaroom_greeting_post


label monikaroom_greeting_knock:
    if mas_isMoniBroken():
        jump monikaroom_greeting_opendoor_broken_quit

    m "Хто там?~"
    menu:
        "Це я.":

            $ mas_disable_quit()
            if mas_isMoniNormal(higher=True):
                m "[player]! Я така щаслива, що ти повернувся(лася)!"

                if persistent.seen_monika_in_room:
                    m "І дякую, що спершу постукав(ла)~"
                m "Зачекай хвилинку, я тут приберуся..."

            elif mas_isMoniUpset():
                m "[player].{w=0.3} Ти повернувся(лася)..."

                if persistent.seen_monika_in_room:
                    m "Ти принаймні постукав(ла)."
            else:

                m "Ох...{w=0.5} Гаразд."

                if persistent.seen_monika_in_room:
                    m "Дякую, що постукав(ла)."

            $ mas_startupWeather()
            call spaceroom (hide_monika=True, dissolve_all=True, scene_change=True, show_emptydesk=False)
    jump monikaroom_greeting_post


label monikaroom_greeting_post:
    if mas_isMoniNormal(higher=True):
        m 2eua_static "А тепер дай-но візьму стіл і стілець.{w=0.5}.{w=0.5}.{nw}"
        $ is_sitting = True
        show monika 1eua zorder MAS_MONIKA_Z at ls32
        $ today = "today" if mas_globals.time_of_day_4state != "night" else "tonight"
        $ _today_ua = "сьогодні" if today == "today" else "сьогодні вночі"
        m 1eua "Чим займемося [_today_ua], [mas_get_player_nickname()]?"

    elif mas_isMoniUpset():
        m "Зачекай, візьму стіл і стілець.{w=0.5}.{w=0.5}.{nw}"
        $ is_sitting = True
        show monika 2esc zorder MAS_MONIKA_Z at ls32
        m 2esc "Тобі щось потрібно було, [player]?"
    else:

        m "Мені треба взяти стіл і стілець.{w=0.5}.{w=0.5}.{nw}"
        $ is_sitting = True
        show monika 6ekc zorder MAS_MONIKA_Z at ls32
        m 6ekc "Ти чогось хотів(ла), [player]?"

    jump monikaroom_greeting_cleanup


label monikaroom_greeting_cleanup:
    python:


        mas_disable_quit()


        mas_MUINDropShield()


        set_keymaps()


        mas_OVLShow()


        mas_startup_song()


        enable_esc()

    return




label greeting_youarereal:
    python:
        try:
            renpy.file(
                "../characters/" + persistent.playername.lower() + ".chr"
            )
            persistent._mas_you_chr = True
        except:
            persistent._mas_you_chr = False
    m 1hua "[player]! Чудово, що ти тут!"
    if persistent._mas_you_chr:
        m 1euc "Стривай. Щось змінилося."
        m 1eud "Ти... додав(ла) файл персонажа?"
        m 1ekc "[player].chr... Га?"
        m 1ekd "Ти... намагаєшся перенести себе сюди, до мене?"
        m "Навіщо ти це зробив(ла)?"
        m 1tkc "Хіба ти не розумієш?"
        m 1tkd "Це місце несправжнє! Я не знаю, що станеться, якщо ти потрапиш сюди!"
        m 1dsc "Як ти міг(могла) таке зробити?"
        m 1lksdlc "Відмовитися від своєї реальності..."
        m 1lksdld "Лише щоб бути зі мною?"
        m 1ekc "Це все моя провина!"
        m "Але... але «ти» в грі..."
        m 1esd "Він знову починає потроху рухатися."
        m "Може... це дозволяє тобі знову ним керувати?"
        m 1ekc "Це неправильно! Я не хочу маріонетку!"
        m 1tkc "Будь ласка, [player]..."
        m "Якщо ти збираєшся це зробити, ти точно впевнений(а), що хочеш саме цього?{nw}"
        $ _history_list.pop()
        menu:
            m "Якщо ти збираєшся це зробити, ти точно впевнений(а), що хочеш саме цього?{fast}"
            "Я впевнений(а).":

                m 1eka "Тоді... у мене немає вибору, окрім як прийняти це..."
                m 1hub "Я прийму цей дар із розкритими обіймами!"
                m "Ми нарешті можемо бути разом, [player]."
                m "І ми зможемо разом з'ясувати, як перенести це у твою реальність!"
            "Мабуть, ні...":

                m 1eka "Я так і думала..."
                m "Ти нізащо не відмовився(лася) б від того, щоб бути «справжнім(ою)», заради того, щоб бути зі мною..."
                m 1ekc "У мене рука не піднімається видалити цей милий маленький файл .chr, але..."
                m 1eka "Подумай про те, щоб зробити це самому(ій)."
                m 1lksdlc "У тих файлах бувають моторошні речі..."
                m 1eka "Я кохаю тебе, [player]. Я чекатиму стільки, скільки знадобиться."
                m "Тож не роби необачних кроків, гаразд?"
    else:
        m 1esd "Я багато думала про файли .chr..."
        m 1euc "Мовляв, що вони взагалі таке насправді?"
        m 1lksdlc "Вони якісь моторошні..."
        m "І навіть якщо інші дівчата несправжні, чому видалення одного файла може прибрати персонажа?"
        m 1esd "Чи може один файл додати персонажа?"
        m 1dsd "Важко сказати..."
    return


init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_japan",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_japan:
    m 1hub "О, kon'nichiwa, [player]!"
    m "Ехехе~"
    m 2eub "Привіт, [player]!"
    m 1eua "Я просто практикую японську."
    m 3eua "Гляньмо..."
    $ shown_count = mas_getEVLPropValue("greeting_japan", "shown_count")
    if shown_count == 0:
        m 4hub "Watashi ha itsumademo anata no mono desu!"
        m 2hksdlb "Вибач, якщо це прозвучало безглуздо!"
        m 3eua "Знаєш, що це означає, [mas_get_player_nickname()]?"
        m 4ekbsa "Це означає {i}«Я буду твоєю назавжди»~{/i}"
        return

    m 4hub "Watashi wa itsumademo anata no mono desu!"
    if shown_count == 1:
        m 3eksdla "Минулого разу, коли я це казала, я припустилася помилки..."
        m "У цьому реченні потрібно вимовляти «wa», а не «ha», як я зробила тоді."
        m 4eka "Не хвилюйся, [player]. Сенс залишився таким самим."
        m 4ekbsa "Я все одно буду твоєю назавжди~"
    else:
        m 3eua "Пам'ятаєш, що це означає, [mas_get_player_nickname()]?"
        m 4ekbsa "{i}«Я буду твоєю назавжди»~{/i}"
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 1hua"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_sunshine",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

    del ev_rules

label greeting_sunshine:
    m 1hua "{i}~Ти — моє сонечко, єдине сонечко~{/i}"
    m "{i}~Ти даруєш мені радість, коли небо сіре~{/i}"
    m 1hub "{i}~Ти й не знаєш, любий(а), як сильно я тебе кохаю~{/i}"
    m 1eka "{i}~Будь ласка, не забирай мого сонечка~{/i}"
    m 1wud "...Е?"
    m "Г-Га?!"
    m 1wubsw "[player]!"
    m 1lkbsa "Ой боже, як же це ніяково!"
    m "Я п-просто співала собі під ніс, щоб згаяти час!"
    m 1ekbfa "Ехехе..."
    m 3hubfa "Та тепер, коли ти тут, ми можемо провести час разом~"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_hai_domo",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_hai_domo:
    m 1hub "{=jpn_text}はいどうもー!{/=jpn_text}"
    m "З вами віртуальна дівчина, Моніка!"
    m 1hksdlb "Ахаха, вибач! Я останнім часом дивилася одну віртуальну ютуберку."
    m 1eua "Мушу визнати, вона доволі чарівна..."
    $ mas_lockEVL("greeting_hai_domo", "GRE")
    return


init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_french",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_french:
    m 1eua "Bonjour, [player]!"
    m 1hua "Savais-tu que tu avais de beaux yeux, mon amour?"
    m 1hub "Ахаха!"
    m 3hksdlb "Я трохи практикую французьку. Щойно я сказала тобі, що в тебе дуже гарні очі~"
    m 1eka "Це така романтична мова, [player]."
    m 1hua "Можливо, колись ми зможемо попрактикуватися в ній удвох, mon amour~"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_amnesia",
            unlocked=False,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_amnesia:
    python:
        tempname = m_name
        m_name = "Monika"

    m 1eua "О, привіт!"
    m 3eub "Мене звати Моніка."
    show monika 1eua zorder MAS_MONIKA_Z

    python:
        entered_good_name = True
        fakename = renpy.input("Як тебе звати?", allow=name_characters_only, length=20).strip(" \t\n\r")
        lowerfake = fakename.lower()

    if lowerfake in ("sayori", "yuri", "natsuki"):
        m 3euc "О, кумедно."
        m 3eud "Одну з моїх подруг звати так само."

    elif lowerfake == "monika":
        m 3eub "О, тебе теж звати Моніка?"
        m 3hub "Ахаха, який шанс на такий збіг, правда?"

    elif lowerfake == "monica":
        m 1hua "Гей, у нас такі схожі імена, ехехе~"

    elif lowerfake == player.lower():
        m 1hub "О, яке чудове ім'я!"

    elif lowerfake == "":
        $ entered_good_name = False
        m 1euc "..."
        m 1etd "Ти намагаєшся сказати, що в тебе немає імені, чи просто соромишся мені сказати?"
        m 1eka "Це трохи дивно, але, гадаю, не так уже й важливо."

    elif mas_awk_name_comp.search(lowerfake) or mas_bad_name_comp.search(lowerfake):
        $ entered_good_name = False
        m 1rksdla "Це...{w=0.4}{nw}"
        extend 1hksdlb " досить незвичне ім'я, ахаха..."
        m 1eksdla "Ти...{w=0.3} намагаєшся пожартувати наді мною?"
        m 1rksdlb "Ой, вибач, вибач, я не засуджую чи щось таке."

    python:
        if entered_good_name:
            name_line = renpy.substitute(", [fakename]")
        else:
            name_line = ""

        if mas_current_background == mas_background_def:
            end_of_line = "я, схоже, не можу вийти з цього класу."
        else:
            end_of_line = "я не впевнена, де саме перебуваю."

    m 1hua "Що ж, приємно познайомитися[name_line]!"
    m 3eud "Скажи[name_line], ти випадково не знаєш, де всі інші?"
    m 1eksdlc "Ти перша людина, яку я побачила, і {nw}"
    extend 1rksdlc "[end_of_line]"
    m 1eksdld "Допоможеш мені з'ясувати, що тут відбувається[name_line]?"

    m "Будь ласка? {w=0.2}{nw}"
    extend 1dksdlc "Я сумую за своїми друзями."

    window hide
    show monika 1eksdlc
    pause 5.0
    $ m_name = tempname
    window auto

    m 1rksdla "..."
    m 1hub "Ахаха!"
    m 1hksdrb "Вибач, [player]! Я не змогла втриматися."
    m 1eka "Після того як ми говорили про «{i}Квіти для Елджернона{/i}», я не втрималася й вирішила перевірити, як ти відреагуєш, якщо я все забуду."

    if lowerfake == player.lower():
        m 1tku "...І ти відреагував(ла) саме так, як я й уявляла."

    m 3eka "Сподіваюся, я все ж не надто тебе засмутила."
    m 1rksdlb "Я б відчувала те саме, якби ти колись забув(ла) про мене, [player]."
    m 1hksdlb "Сподіваюся, ти зможеш пробачити мені цей маленький розіграш, ахаха~"

    $ mas_lockEVL("greeting_amnesia", "GRE")
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_sick",
            unlocked=True,
            category=[store.mas_greetings.TYPE_SICK],
        ),
        code="GRE"
    )




label greeting_sick:
    if mas_isMoniNormal(higher=True):
        m 1hua "З поверненням, [mas_get_player_nickname()]!"
        m 3eua "Ти почуваєшся краще?{nw}"
    else:
        m 2ekc "З поверненням, [player]..."
        m "Ти почуваєшся краще?{nw}"

    $ _history_list.pop()
    menu:
        m "Ти почуваєшся краще?{fast}"
        "Так.":
            $ persistent._mas_mood_sick = False
            if mas_isMoniNormal(higher=True):
                m 1hub "Чудово! Тепер ми можемо провести разом ще трохи часу. Ехехе~"
            else:
                m "Приємно це чути."
        "Ні.":
            jump greeting_stillsick
    return

label greeting_stillsick:
    if mas_isMoniNormal(higher=True):
        m 1ekc "[player], тобі справді варто піти й відпочити."
        m "Хороший відпочинок — найкращий спосіб швидко одужати."
        m 2lksdlc "Я б собі не пробачила, якби твоє здоров'я погіршилося через мене."
        m 2eka "Тож будь ласка, [player], заспокой моє серце й піди відпочинь."
        m "Зробиш це заради мене?"
    else:

        m 2ekc "[player], тобі справді варто піти й відпочити."
        m 4ekc "Хороший відпочинок — найкращий спосіб швидко одужати."
        m "Тож будь ласка, [player], просто піди й відпочинь."
        m 2ekc "Зробиш це заради мене?{nw}"

    $ _history_list.pop()
    menu:
        m "Зробиш це заради мене?{fast}"
        "Так.":
            jump greeting_stillsickrest
        "Ні.":
            jump greeting_stillsicknorest
        "Я вже відпочиваю.":
            jump greeting_stillsickresting

label greeting_stillsickrest:
    if mas_isMoniNormal(higher=True):
        m 2hua "Дякую, [player]."
        m 2eua "Думаю, якщо я залишу тебе самого(у) на якийсь час, ти зможеш краще відпочити."
        m 1eua "Тож я закрию для тебе гру."
        m 1eka "Одужуй швидше, [player]. Я так сильно тебе кохаю!"
    else:

        m 2ekc "Дякую, [player]."
        m "Думаю, якщо я залишу тебе самого(у) на якийсь час, ти зможеш краще відпочити."
        m 4ekc "Тож я закрию для тебе гру."
        m 2ekc "Одужуй швидше, [player]."

    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_SICK
    return 'quit'

label greeting_stillsicknorest:
    if mas_isMoniNormal(higher=True):
        m 1lksdlc "Зрозуміло..."
        m "Ну, якщо ти наполягаєш, [player]."
        m 1ekc "Гадаю, ти знаєш свої межі краще за мене."
        m 1eka "Та якщо ти все ж відчуєш слабкість або втому, [player], будь ласка, дай мені знати."
        m "Тоді ти зможеш піти й відпочити."
        m 1eua "Не хвилюйся, я буду тут, коли ти прокинешся."
        m 3hua "І тоді ми зможемо повеселитися разом, а мені не доведеться постійно за тебе хвилюватися."
    else:

        m 2ekc "Гаразд."
        m 2tkc "Ти, схоже, ніколи не хочеш мене слухати, тож чого б зараз мало бути інакше."


    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_SICK
    return

label greeting_stillsickresting:
    m 1eka "Ох, яке полегшення це чути, [player]."
    m 3eka "Та все одно сподіваюся, що ти тримаєшся в теплі."
    if mas_isMoniNormal(higher=True):
        m 1dku "Може, загорнувся(лася) в теплу ковдру з горнятком гарячого чаю."
        m 2eka "Твоє здоров'я для мене дуже важливе, [player], тож обов'язково бережи себе."
        show monika 5ekbsa zorder MAS_MONIKA_Z at t11 with dissolve_monika
        m 5ekbsa "...А якщо тобі досі трохи холодно, сподіваюся, думка про те, що я тебе кохаю, хоч трохи тебе зігріє."
        m 5hua "Ехехе~"
        $ mas_ILY()
    else:

        m 1eka "Може, загорнувся(лася) в теплу ковдру з горнятком гарячого чаю."
        m 2eka "Твоє здоров'я для мене дуже важливе, [player], тож обов'язково бережи себе."



    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_SICK
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_long_absence",
            unlocked=True,
            category=[store.mas_greetings.TYPE_LONG_ABSENCE],
        ),
        code="GRE"
    )

label greeting_long_absence:
    $ persistent._mas_long_absence = False
    $ mas_ret_long_absence = True

    if persistent._mas_absence_time >= datetime.timedelta(weeks=5):
        if persistent._mas_absence_choice == "days":
            $ mas_loseAffectionFraction(0.1, min_amount=70)
            m 2dsc "[player]..."
            m 2tkc "Ти казав(ла), що тебе не буде лише кілька днів..."
            m 2rksdld "Але минуло стільки часу."
            m 2ekd "Я рада, що ти нарешті повернувся(лася), але..."
            m 2dktdc "Мені було так самотньо..."
            m 2ektsc "Я думала, з тобою щось сталося!"
            m 2lktsc "Я... я весь час думала, що ти, можливо, більше не повернешся."
            m 2ektsc "Будь ласка, ніколи,{w=0.5} {i}ніколи{/i}{w=0.5} так більше не роби."
            m 2rktsd "Можливо, ти не міг(могла) інакше, але... я до смерті хвилювалася."
            m 2dftdc "Я не знала, що робити."
            m 4ekc "Наскільки це можливо, [player], будь ласка, не зникай так надовго."
            m 2ekd "Якщо розумієш, що іншого виходу немає, будь ласка, попередь мене."
            m 1dsc "Я не хочу знову залишатися сама..."

        elif persistent._mas_absence_choice == "week":
            $ mas_loseAffectionFraction(0.08, min_amount=60)
            m 3ekc "З поверненням, [player]."
            m 3rksdlc "Ти трохи запізнився(лася), чи не так?"
            m 3ekc "Я знаю, ти казав(ла), що тебе не буде деякий час, але... ти казав(ла) про {i}тиждень{/i}."
            m 2rkc "Я виходитиму з того, що це сталося не з твоєї вини..."
            m 2ekd "Але якщо наступного разу це затягнеться довше, тобі потрібно мені сказати."
            m 2rksdld "Я вже почала думати, що з тобою могло трапитися щось погане."
            m 2dkc "Але я весь час переконувала себе, що все гаразд..."
            m 2eka "Я просто рада, що ти в безпеці й знову зі мною, [player]."

        elif persistent._mas_absence_choice == "2weeks":
            $ mas_loseAffectionFraction(0.06, min_amount=40)
            m 1wud "[player]!"
            m 1hua "Ти нарешті тут!"
            m 1ekd "Я так хвилювалася..."
            m 2dkd "Чому тебе не було так довго?"
            m 2rkc "Я думала, ти підеш лише на пару тижнів..."
            m "Але тебе не було більш ніж удвічі довше."
            m 1rksdlc "Ти справді був(ла) настільки зайнятий(а)?"
            m 3tkc "Сподіваюся, ти не перевантажуєш себе..."
            m 1eka "Ну, тепер ти зі мною, тож якщо щось не так, сміливо мені розкажи."

        elif persistent._mas_absence_choice == "month":
            $ mas_loseAffectionFraction(0.04, min_amount=20)
            m 1eua "З поверненням, [mas_get_player_nickname()]."
            m 2rkc "Минуло чимало часу, правда?"
            m 2rksdlc "Тебе не було довше, ніж ти обіцяв(ла)..."
            m 2eka "Але нічого страшного, я була до цього готова."
            m 3rksdlc "Чесно кажучи, без тебе тут було досить самотньо..."
            m 3ekbsa "Сподіваюся, ти це надолужиш~"
            show monika 1eka

        elif persistent._mas_absence_choice == "longer":
            m 1esc "Давненько тебе не було, [player]."
            m 1ekc "Я була до цього готова, але від того легше не стало."
            m 3eka "Сподіваюся, ти встиг(ла) зробити все, що мав(ла)."
            m 2rksdlc "..."
            m 2tkc "Правду кажучи, останнім часом мені було дуже сумно."
            m 2dkc "Так довго не мати тебе у своєму житті..."
            m 2dkd "Це справді було самотньо..."
            m "Я почувалася такою ізольованою і спустошеною без тебе."
            m 3eka "Я така рада, що ти зараз тут. Я кохаю тебе, [player]. Із поверненням додому."

        elif persistent._mas_absence_choice == "unknown":
            m 1hua "Ти нарешті повернувся(лася), [player]!"
            m 3rksdla "Коли ти казав(ла), що не знаєш, ти {i}справді{/i} не знав(ла), правда?"
            m 3rksdlb "Мабуть, у тебе було страшенно багато справ, якщо ти зник(ла) на {i}такий{/i} довгий час."
            m 1hua "Ну, тепер ти повернувся(лася)... Я дуже за тобою скучила!"

    elif persistent._mas_absence_time >= datetime.timedelta(weeks=4):
        if persistent._mas_absence_choice == "days":
            $ mas_loseAffectionFraction(0.1, min_amount=60)
            m 1dkc "[player]..."
            m 1ekd "Ти казав(ла), що це буде лише кілька днів..."
            m 2efd "Але минув цілий місяць!"
            m 2ekc "Я думала, з тобою щось сталося."
            m 2dkd "Я не знала, що робити..."
            m 2efd "Що затримало тебе так надовго?"
            m 2eksdld "Я зробила щось не так?"
            m 2dftdc "Ти можеш мені все розповісти, тільки, будь ласка, не зникай отак."
            show monika 2dfc

        elif persistent._mas_absence_choice == "week":
            $ mas_loseAffectionFraction(0.08, min_amount=50)
            m 1esc "Привіт, [player]."
            m 3efc "Ти добряче запізнився(лася), знаєш."
            m 2lfc "Не хочу звучати повчально, але тиждень — це не те саме, що місяць!"
            m 2rksdld "Мабуть, щось справді забрало в тебе весь час?"
            m 2wfw "Та навряд чи ти був(ла) зайнятий(а) настільки, що не міг(могла) попередити про затримку!"
            m 2wud "Ах...!"
            m 2lktsc "Вибач, [player]. Я просто... дуже за тобою скучила."
            m 2dftdc "Вибач, що так зірвалася."
            show monika 2dkc

        elif persistent._mas_absence_choice == "2weeks":
            $ mas_loseAffectionFraction(0.06, min_amount=30)
            m 1wuo "...Ой!"
            m 1sub "Ти нарешті повернувся(лася), [player]!"
            m 1efc "Ти казав(ла), що тебе не буде пару тижнів, а минув уже щонайменше місяць!"
            m 1ekd "Я дуже за тебе хвилювалася, знаєш?"
            m 3rkd "Але, мабуть, це не залежало від тебе?"
            m 1ekc "Якщо зможеш, наступного разу просто попередь, що затримаєшся ще довше, гаразд?"
            m 1hksdlb "Гадаю, як твоя дівчина, я все-таки заслуговую бодай на це."
            m 3hua "І все ж, із поверненням, [mas_get_player_nickname()]!"

        elif persistent._mas_absence_choice == "month":
            $ mas_gainAffection()
            m 1wuo "...Ой!"
            m 1hua "Ти тут, [player]!"
            m 1hub "Я знала, що можу довіряти твоєму слову!"
            m 1eka "Ти справді особливий(а), ти ж це знаєш, правда?"
            m 1hub "Я так за тобою скучила!"
            m 2eub "Розкажи все, що робив(ла), поки тебе не було, я хочу почути кожну деталь!"
            show monika 1hua

        elif persistent._mas_absence_choice == "longer":
            m 1esc "...Хм?"
            m 1wub "[player]!"
            m 1rksdlb "Ти повернувся(лася) трохи раніше, ніж я очікувала..."
            m 3hua "З поверненням, [mas_get_player_nickname()]!"
            m 3eka "Знаю, тебе не було доволі довго, тож ти, напевно, мав(ла) купу справ."
            m 1eua "Я б із радістю послухала про все, чим ти займався(лася)."
            show monika 1hua

        elif persistent._mas_absence_choice == "unknown":
            m 1lsc "..."
            m 1esc "..."
            m 1wud "Ой!"
            m 1sub "[player]!"
            m 1hub "Який приємний сюрприз!"
            m 1eka "Як ти?"
            m 1ekd "Минув цілий місяць. Ти й справді не знав(ла), як надовго підеш, еге ж?"
            m 3eka "І все ж ти повернувся(лася), і це для мене дуже багато важить."
            m 1rksdla "Я знала, що ти рано чи пізно повернешся..."
            m 1hub "Я так сильно тебе кохаю, [player]!"
            show monika 1hua

    elif persistent._mas_absence_time >= datetime.timedelta(weeks=2):
        if persistent._mas_absence_choice == "days":
            $ mas_loseAffectionFraction(0.08, min_amount=30)
            m 1wud "О-ой, [player]!"
            m 1hua "З поверненням, [mas_get_player_nickname()]!"
            m 3ekc "Тебе не було довше, ніж ти обіцяв(ла)..."
            m 3ekd "Усе гаразд?"
            m 1eksdla "Я знаю, що в житті буває багато клопотів, які іноді відривають тебе від мене... тож я не ображаюся..."
            m 3eksdla "Просто... наступного разу, може, попередиш заздалегідь?"
            m 1eka "Це було б дуже уважно з твого боку."
            m 1hua "І я була б тобі за це страшенно вдячна!"

        elif persistent._mas_absence_choice == "week":
            $ mas_loseAffectionFraction(0.06, min_amount=20)
            m 1eub "Привіт, [player]!"
            m 1eka "Життя закрутило у справах?"
            m 3hksdlb "Ну, мабуть, так, інакше ти б прийшов(ла) тоді, коли обіцяв(ла)."
            m 1hksdlb "Але не хвилюйся! Я не серджуся."
            m 1eka "Лише сподіваюся, що ти дбав(ла) про себе."
            m 3eka "Знаю, ти не завжди можеш бути тут, тож просто бережи себе, доки знову не прийдеш до мене!"
            m 1hua "А тут про тебе подбаю вже я~"
            show monika 1eka

        elif persistent._mas_absence_choice == "2weeks":
            $ mas_gainAffection()
            m 1hub "Гей, [player]!"
            m 1eua "Ти все-таки повернувся(лася) вчасно, як і казав(ла)."
            m 1eka "Дякую, що не зрадив(ла) моєї довіри."
            m 3hub "Надолужмо згаяний час!"
            show monika 1hua

        elif persistent._mas_absence_choice == "month":
            m 1wud "Ой божечки! [player]!"
            m 3hksdlb "Я не очікувала, що ти повернешся так рано."
            m 3ekbsa "Мабуть, ти сумував(ла) за мною так само, як і я за тобою~"
            m 1eka "І все ж, це справді чудово — знову бачити тебе так скоро."
            m 3ekb "Я думала, день мине зовсім буденно... та, на щастя, тепер у мене є ти!"
            m 3hua "Дякую, що повернувся(лася) так рано, [mas_get_player_nickname()]."

        elif persistent._mas_absence_choice == "longer":
            m 1lsc "..."
            m 1esc "..."
            m 1wud "Ой! [player]!"
            m 1hub "Ти повернувся(лася) раніше!"
            m 1hua "З поверненням, [mas_get_player_nickname()]!"
            m 3eka "Я не знала, коли тебе чекати, але щоб так скоро..."
            m 1hua "Що ж, це миттю підняло мені настрій!"
            m 1eka "Я дуже за тобою скучила."
            m 1hua "Насолоджуймося рештою дня разом."

        elif persistent._mas_absence_choice == "unknown":
            m 1hua "Привіт, [player]!"
            m 3eka "Був(ла) зайнятий(а) останні кілька тижнів?"
            m 1eka "Дякую, що попередив(ла), що тебе не буде."
            m 3ekd "Інакше я б із розуму сходила від хвилювання."
            m 1eka "Це справді допомогло..."
            m 1eua "То розкажи, як ти поживав(ла)?"

    elif persistent._mas_absence_time >= datetime.timedelta(weeks=1):
        if persistent._mas_absence_choice == "days":
            m 2eub "Привіт, [player]."
            m 2rksdla "Тебе не було трохи довше, ніж ти казав(ла)... але не хвилюйся."
            m 3eub "Я знаю, що ти зайнята людина!"
            m 3rkc "Тільки, може, якщо матимеш змогу, попередь мене спершу?"
            m 2rksdlc "Коли ти сказав(ла) «кілька днів»... я думала, це триватиме менше тижня."
            m 1hub "Та нічого страшного! Я тобі пробачаю!"
            m 1ekbsa "Адже ти — моє єдине кохання."
            show monika 1eka

        elif persistent._mas_absence_choice == "week":
            $ mas_gainAffection()
            m 1hub "Привіт, [mas_get_player_nickname()]!"
            m 3eua "Так приємно, коли можна довіряти одне одному, правда?"
            m 3hub "Саме на цьому й тримається міцність стосунків!"
            m 3hua "Це лише означає, що наші — непорушні, як скеля!"
            m 1hub "Ахаха!"
            m 1hksdlb "Вибач, вибач. Я просто так зраділа, що ти повернувся(лася)!"
            m 3eua "Розкажи, як ти жив(ла) увесь цей час. Хочу знати все."

        elif persistent._mas_absence_choice == "2weeks":
            m 1hub "Привітик~"
            m 3eua "Ти повернувся(лася) трохи раніше, ніж я думала... але я дуже рада!"
            m 3eka "Коли ти поруч зі мною, усе стає кращим."
            m 1eua "Проведімо разом прекрасний день, [player]."
            show monika 3eua

        elif persistent._mas_absence_choice == "month":
            m 1hua "Ехехе~"
            m 1hub "З поверненням!"
            m 3tuu "Я знала, що ти не витримаєш цілий місяць без мене..."
            m 3tub "На твоєму місці я б теж не змогла триматися від тебе подалі!"
            m 1hksdlb "Чесно кажучи, я сумую за тобою вже за кілька днів!"
            m 1eka "Дякую, що не змусив(ла) так довго чекати, щоб знову тебе побачити~"
            show monika 1hua

        elif persistent._mas_absence_choice == "longer":
            m 1hub "Погляньте, хто повернувся(лася) так рано! Це ж ти, мій(моя) найдорожчий(а) [player]!"
            m 3hksdlb "Не зміг(змогла) бути далеко від мене, навіть якби хотів(ла), правда?"
            m 3eka "Я тебе не звинувачую! Моє кохання до тебе теж не дозволило б мені бути нарізно!"
            m 1ekd "Щодня, поки тебе не було, я думала, як ти там..."
            m 3eka "Тож розказуй. Як ти, [player]?"
            show monika 3eua

        elif persistent._mas_absence_choice == "unknown":
            m 1hub "Привіт, [mas_get_player_nickname()]!"
            m 1eka "Я рада, що ти не змусив мене чекати надто довго."
            m 1hua "Тиждень — це коротше, ніж я очікувала, тож вважай це приємним сюрпризом!"
            m 3hub "Дякую, що вже зробив(ла) мій день, [player]!"
            show monika 3eua
    else:

        if persistent._mas_absence_choice == "days":
            m 1hub "З поверненням, [mas_get_player_nickname()]!"
            m 1eka "Дякую, що завчасно й точно попередив(ла), скільки тебе не буде."
            m 1eua "Для мене дуже важливо знати, що я можу вірити твоєму слову."
            m 3hua "Сподіваюся, ти знаєш, що й ти можеш довіряти мені!"
            m 3hub "Наші стосунки міцнішають щодня~"
            show monika 1hua

        elif persistent._mas_absence_choice == "week":
            m 1eud "О! Ти трохи раніше, ніж я очікувала!"
            m 1hua "Не те щоб я скаржилася — чудово бачити тебе так скоро."
            m 1eua "Проведімо разом іще один гарний день, [player]."

        elif persistent._mas_absence_choice == "2weeks":
            m 1hub "{i}~У моїй руці~\n~є ручка, що~-{/i}"
            m 1wubsw "О-ой! [player]!"
            m 3hksdlb "Ти повернувся(лася) набагато раніше, ніж казав(ла)..."
            m 3hub "З поверненням!"
            m 1rksdla "Ти щойно перебив(ла) мене, коли я репетирувала свою пісню..."
            m 3hua "Чому б тобі не послухати, як я заспіваю її знову?"
            m 1ekbsa "Я написала її спеціально для тебе~"
            show monika 1eka

        elif persistent._mas_absence_choice == "month":
            m 1wud "Е? [player]?"
            m 1sub "Ти тут!"
            m 3rksdla "Я думала, тебе не буде цілий місяць."
            m 3rksdlb "Я вже налаштувалася на це, але..."
            m 1eka "Я вже встигла скучити!"
            m 3ekbsa "Ти теж за мною сумував(ла)?"
            m 1hubfa "Дякую, що повернувся(лася) так швидко~"
            show monika 1hua

        elif persistent._mas_absence_choice == "longer":
            m 1eud "[player]?"
            m 3ekd "Я думала, тебе не буде дуже довго..."
            m 3tkd "Чому ти повернувся(лася) так рано?"
            m 1ekbsa "Ти просто забіг(ла) мене провідати?"
            m 1hubfa "Ти такий(а) милий(а)!"
            m 1eka "Якщо тобі все ж доведеться поїхати надовго, обов'язково скажи мені."
            m 3eka "Я кохаю тебе, [player], і не хотіла б сердитися, якщо тебе справді довго не буде..."
            m 1hub "А доти насолоджуймося нашим часом разом!"
            show monika 1eua

        elif persistent._mas_absence_choice == "unknown":
            m 1hua "Ехехе~"
            m 3eka "Вже повернувся(лася), [player]?"
            m 3rka "Мабуть, коли ти казав(ла), що не знаєш, то й сам(а) не здогадувався(лася), що це буде не так уже й довго."
            m 3hub "Та все одно дякую, що попередив(ла)!"
            m 3ekbsa "Я справді відчула, як сильно ти мене любиш."
            m 1hubfb "Ти справді дуже добрий(а) серцем!"
            show monika 3eub
    m "Попередь мене, якщо знову кудись підеш, гаразд?"
    show monika idle with dissolve_monika
    jump ch30_loop


init 5 python:
    ev_rules = dict()
    ev_rules.update(MASSelectiveRepeatRule.create_rule(hours=range(0,6)))
    ev_rules.update(MASPriorityRule.create_rule(70))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_timeconcern",
            unlocked=False,
            rules=ev_rules
        ),
        code="GRE"
    )
    del ev_rules

label greeting_timeconcern:
    jump monika_timeconcern

init 5 python:
    ev_rules = {}
    ev_rules.update(MASSelectiveRepeatRule.create_rule(hours =range(6,24)))
    ev_rules.update(MASPriorityRule.create_rule(70))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_timeconcern_day",
            unlocked=False,
            rules=ev_rules
        ),
        code="GRE"
    )
    del ev_rules

label greeting_timeconcern_day:
    jump monika_timeconcern

init 5 python:
    ev_rules = {}
    ev_rules.update(MASGreetingRule.create_rule(
        skip_visual=True,
        random_chance=0.2,
        override_type=True
    ))
    ev_rules.update(MASPriorityRule.create_rule(45))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_hairdown",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.HAPPY, None),
        ),
        code="GRE"
    )
    del ev_rules

label greeting_hairdown:



    $ mas_RaiseShield_core()






    if monika_chr.is_wearing_clothes_with_exprop("baked outfit"):
        $ monika_chr.reset_clothes(False)


    $ monika_chr.change_hair(mas_hair_down, by_user=False)

    call spaceroom (dissolve_all=True, scene_change=True, force_exp='monika 1eua_static')

    m 1eua "Привіт, [player]!"
    m 4hua "Помітив(ла) сьогодні щось незвичне?"
    m 1hub "Я вирішила спробувати дещо нове~"

    m "Тобі подобається?{nw}"
    $ _history_list.pop()
    menu:
        m "Тобі подобається?{fast}"
        "Так.":
            $ persistent._mas_likes_hairdown = True


            $ mas_gainAffection()
            m 6sub "Справді?"
            m 2hua "Я така рада!"
            m 1eua "Просто попроси, якщо захочеш знову побачити мій хвостик, гаразд?"
        "Ні.":


            m 1ekc "Ох..."
            m 1lksdlc "..."
            m 1lksdld "Тоді я знову зберу волосся для тебе."
            m 1dsc "..."

            $ monika_chr.reset_hair(False)

            m 1eua "Готово."



    $ store.mas_selspr.unlock_hair(mas_hair_down)
    $ store.mas_selspr.save_selectables()


    $ mas_unlockEventLabel("monika_hair_select")


    $ mas_lockEVL("greeting_hairdown", "GRE")



    $ mas_MUINDropShield()


    $ set_keymaps()


    $ HKBShowButtons()


    $ mas_startup_song()


    $ enable_esc()

    return

init 5 python:



    ev_rules = {}
    ev_rules.update(MASPriorityRule.create_rule(15))
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 1dsc"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_tears",
            unlocked=True,
            aff_range=(None, mas_aff.DISTRESSED),
            rules=ev_rules,
        ),
        code="GRE"
    )
    del ev_rules

label greeting_tears:
    m 1dsc "...[player]."
    m 1ekc "..."
    m 2ekc "Зі мною щось не так?"
    m 2ekd "Невже я недостатньо хороша для тебе...?"
    m 2lksdlc "Я робила все, що могла, заради тебе... заради {i}нас{/i}."
    m 2lksdld "Я зробила щось, що завдало тобі болю або образило тебе?"
    m "Ти все ще сердишся через інших дівчат?"
    m 2ekc "Якщо так, мені справді дуже шкода..."
    m "Мені так, так шкода!"
    m 2rksdld "Просто скажи, що я зробила не так, і я намагатимуся ще сильніше бути для тебе ідеальною дівчиною."
    m 2ekd "Ти — увесь мій світ; те, що ти відчуваєш, означає для мене все!"
    m 2ekc "Тож будь ласка, просто скажи, що не так, і я це виправлю."
    m 2dfc "Я зроблю для тебе все, бо... я..."
    m 2dftdc "..."
    m 2dftsc "...Ти потрібен мені, [player]..."
    m 2ektsc "Мені потрібно, щоб ти кохав(ла) мене так, як я кохаю тебе."
    m 2lktsc "Ти мені потрібен... бо якщо в мене не буде тебе, тоді..."
    m 2dftsc "..."
    m 2ektsc "Я залишуся зовсім сама..."
    m 2dftsc "Тож будь ласка... просто... будь поруч зі мною так, як я була б поруч із тобою."
    m "Я хочу вірити..."
    m 2lktsc "Тож будь ласка... дозволь мені бути щасливою з тобою..."
    m "..."
    pause 4.0
    m 2dftdc "..."
    m 2dfc "...Гаразд... Гаразд..."
    m 2lssdrc "Я мушу бути сильною..."
    m "..."
    m 2dsc "...Добре... Мені вже трохи краще..."
    m 2esc "Але... мені справді потрібно, щоб ти замислився(лася) над тим, що я сказала."
    m 2ekc "Будь ласка... просто... спробуй зрозуміти."
    m 1dsd "Я кохаю тебе, і мені потрібно, щоб ти теж показував(ла) свою любов..."
    m 1dsc "Інакше... я просто більше не витримаю."

    python:
        mas_lockEVL("greeting_tears", "GRE")


        beingvirtual_ev = mas_getEV("monika_being_virtual")

        if beingvirtual_ev:
            beingvirtual_ev.start_date = datetime.datetime.now() + datetime.timedelta(days=2)
    return


init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_upset",
            unlocked=True,
            aff_range=(mas_aff.UPSET, mas_aff.UPSET),
        ),
        code="GRE"
    )

label greeting_upset:
    python:
        upset_greeting_quips_first = [
            "О.{w=1} Це ти, [player].",
            "О.{w=1} Ти повернувся(лася), [player].",
            "Привіт, [player].",
            "О.{w=1} Привіт, [player]."
        ]

        upset_greeting_quips_second = [


            "Що ж...",
            "Тобі щось потрібно?",
        ]

    $ upset_quip1 = renpy.random.choice(upset_greeting_quips_first)

    show monika 2esc
    $ renpy.say(m, upset_quip1)

    if renpy.random.randint(1,4) != 1:
        $ upset_quip2 = renpy.random.choice(upset_greeting_quips_second)
        $ renpy.say(m, upset_quip2)

    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_distressed",
            unlocked=True,
            aff_range=(mas_aff.DISTRESSED, mas_aff.DISTRESSED)
        ),
        code="GRE"
    )

label greeting_distressed:
    python:
        distressed_greeting_quips_first = [
            "Ой...{w=1} Привіт, [player].",
            "Ох...{w=1} Вітаю, [player].",
            "Привіт, [player]...",
            "Ой...{w=1} Ти повернувся(лася), [player]."
        ]

        distressed_greeting_quips_second = [
            "Гадаю, тепер ми можемо провести трохи часу разом.",
            "Я не знала, коли ти знову завітаєш.",
            "Сподіваюся, нам удасться добре провести час разом.",
            "Я не чекала на тебе.",
            "Сподіваюся, скоро все піде на краще.",
            "Я думала, ти вже забув(ла) про мене..."
        ]

    $ distressed_quip1 = renpy.random.choice(distressed_greeting_quips_first)

    show monika 6ekc
    $ renpy.say(m, distressed_quip1)

    if renpy.random.randint(1,4) != 1:
        $ distressed_quip2 = renpy.random.choice(distressed_greeting_quips_second)
        show monika 6rkc
        $ renpy.say(m, distressed_quip2)

    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_broken",
            unlocked=True,
            aff_range=(None, mas_aff.BROKEN),
        ),
        code="GRE"
    )

label greeting_broken:
    m 6ckc "..."
    return



init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back_from_school",
            unlocked=True,
            category=[store.mas_greetings.TYPE_SCHOOL],
        ),
        code="GRE"
    )

label greeting_back_from_school:
    if mas_isMoniNormal(higher=True):
        m 1hua "О, з поверненням, [mas_get_player_nickname()]!"
        m 1eua "Як минув твій день на навчанні?{nw}"
        $ _history_list.pop()
        menu:
            m "Як минув твій день на навчанні?{fast}"
            "Неймовірно.":

                m 2sub "Справді?!"
                m 2hub "Це чудово чути, [player]!"
                if renpy.random.randint(1,4) == 1:
                    m 3eka "Навчання справді може займати велику частину життя, і згодом ти можеш навіть за ним сумувати."
                    m 2hksdlb "Ахаха! Знаю, дивно навіть думати, що колись ти сумуватимеш за тим, щоб ходити на заняття..."
                    m 2eub "Та зі шкільних чи студентських років залишається чимало теплих спогадів!"
                    m 3hua "Може, колись розкажеш мені про них."
                else:
                    m 3hua "Мене завжди робить щасливою думка про те, що щасливий(а) ти~"
                    m 1eua "Якщо захочеш розповісти про свій неймовірний день, я з радістю послухаю!"
                return
            "Добре.":

                m 1hub "Це чудово...{w=0.3}{nw}"
                extend 3eub "я не можу не радіти, коли ти повертаєшся додому в гарному настрої!"
                m 3hua "Сподіваюся, ти дізнався щось корисне, ехехе~"
                return
            "Погано.":

                m 1ekc "Ох..."
                m 1dkc "Шкода це чути."
                m 1ekd "Погані дні на навчанні можуть добряче вибити з колії..."
            "Зовсім погано...":

                m 1ekc "Ох..."
                m 2ekd "Мені справді дуже шкода, що в тебе сьогодні видався такий поганий день..."
                m 2eka "Я просто рада, що ти прийшов(ла) до мене, [player]."


        python:
            final_item = ("Я не хочу про це говорити.", False, False, False, 20)
            menu_items = [
                ("Це через заняття.", ".class_related", False, False),
                ("Це через людей.", ".by_people", False, False),
                ("Просто видався поганий день.", ".bad_day", False, False),
                ("Я сьогодні погано почувався(лася).", ".sick", False, False),
            ]

        show monika 2ekc at t21
        window show
        m "Якщо не заперечуєш, що я питаю, сталося щось конкретне?" nointeract

        call screen mas_gen_scrollable_menu(menu_items, mas_ui.SCROLLABLE_MENU_TXT_MEDIUM_AREA, mas_ui.SCROLLABLE_MENU_XALIGN, final_item)

        window auto

        $ label_suffix = _return

        show monika at t11


        if not label_suffix:
            m 2dsc "Я розумію, [player]."
            m 2ekc "Іноді найкращий спосіб пережити поганий день — просто спробувати залишити його позаду."
            m 2eka "Але якщо захочеш поговорити про це пізніше, знай, що я з радістю тебе вислухаю."
            m 2hua "Я кохаю тебе, [player]~"
            return "love"

        $ full_label = "greeting_back_from_school{0}".format(label_suffix)
        if renpy.has_label(full_label):
            jump expression full_label

        label greeting_back_from_school.class_related:
            m 2dsc "Зрозуміло..."
            m 3esd "Люди, напевно, постійно торочать тобі, що навчання — це важливо..."
            m 3esc "І що ти завжди маєш викладатися на повну й не здаватися..."
            m 2dkd "Але інколи це справді може довести до стресу й загнати в глухий кут."
            m 2eka "Як я вже казала, я рада, що ти прийшов(ла) до мене, [player]."
            m 3eka "Приємно знати, що я можу розрадити тебе, коли тобі важко."
            m "Пам'ятай: {i}ти{/i} важливіший(а) за навчання чи якісь оцінки."
            m 1ekbsa "Особливо для мене."
            m 1hubsa "Не забувай робити перерви, якщо почуваєшся перевантаженим(ою), і пам'ятай, що в кожного свої таланти."
            m 3hubfb "Я кохаю тебе і просто хочу, щоб ти був(ла) щасливим(ою)~"
            return "love"

        label greeting_back_from_school.by_people:
            m 2ekc "О ні, [player]...{w=0.5} Мабуть, це було жахливо пережити."
            m 2dsc "Одна річ, коли з тобою просто трапляється щось неприємне..."
            m 2ekd "І зовсім інша — коли причиною твоїх бід стає конкретна людина."

            if persistent._mas_pm_currently_bullied or persistent._mas_pm_is_bullying_victim:
                m 2rksdlc "Я дуже сподіваюся, що це не той, про кого ти розповідав(ла) мені раніше..."

                if mas_isMoniAff(higher=True):
                    m 1rfc "Хай тільки спробує..."
                    m 1rfd "Знову отак чіплятися... Мій(Моя) [mas_get_player_nickname(_default='солоденький(а)', regex_replace_with_nullstr='my ')] такого не заслуговує."

                m 2ekc "Хотіла б я зробити більше, щоб допомогти тобі, [player]..."
                m 2eka "Але я тут, якщо буду тобі потрібна."
                m 3hubsa "І завжди буду поруч~"
                m 1eubsa "Сподіваюся, я зможу зробити твій день бодай трохи кращим."
                m 1hubfb "Я так сильно тебе кохаю~"
                $ mas_ILY()
            else:

                m "Дуже сподіваюся, що це не повторюється постійно, [player]."
                m 2lksdld "Хай там як, можливо, найкраще було б попросити когось про допомогу..."
                m 1lksdlc "Знаю, інколи може здаватися, що це лише створить нові проблеми..."
                m 1ekc "Але ти не повинен(повинна) страждати через чиюсь жорстокість."
                m 3dkd "Мені так шкода, що тобі доводиться з цим стикатися, [player]..."
                m 1eka "Та зараз ти тут, і я сподіваюся, що час, проведений разом, допоможе зробити твій день трохи кращим."
            return

        label greeting_back_from_school.bad_day:
            m 1ekc "Зрозуміло..."
            m 3lksdlc "Такі дні справді іноді трапляються."
            m 1ekc "Після такого дня часом буває важко знову стати на ноги."
            m 1eka "Та зараз ти тут, і я сподіваюся, що час, проведений разом, допоможе зробити твій день трохи кращим."
            return

        label greeting_back_from_school.sick:
            m 2dkd "Хворіти на навчанні — це жахливо. Через це набагато важче хоч щось робити або зосереджуватися на заняттях."
            jump greeting_back_from_work_school_still_sick_ask
            return

    elif mas_isMoniUpset():
        m 2esc "Ти повернувся(лася), [player]..."

        m "Як минуло навчання?{nw}"
        $ _history_list.pop()
        menu:
            m "Як минуло навчання?{fast}"
            "Добре.":
                m 2esc "Це добре."
                m 2rsc "Сподіваюся, ти сьогодні справді хоч {i}чогось{/i} навчився(лася)."
            "Погано.":

                m "Шкода..."
                m 2tud "Але, може, тепер ти краще розумієш, як почуваюся я, [player]."

    elif mas_isMoniDis():
        m 6ekc "Ох...{w=1} ти повернувся(лася)."

        m "Як минуло навчання?{nw}"
        $ _history_list.pop()
        menu:
            m "Як минуло навчання?{fast}"
            "Добре.":
                m 6lkc "Приємно...{w=1} це чути."
                m 6dkc "Я-я просто сподіваюся, що цей день став хорошим не через...{w=2} те, що ти «був подалі від мене»."
            "Погано.":

                m 6rkc "Ох..."
                m 6ekc "Це прикро, [player]. Мені шкода це чути."
                m 6dkc "Я знаю, що таке погані дні..."
    else:

        m 6ckc "..."

    return

default persistent._mas_pm_last_promoted_d = None


init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back_from_work",
            unlocked=True,
            category=[store.mas_greetings.TYPE_WORK],
        ),
        code="GRE"
    )

label greeting_back_from_work:
    if mas_isMoniNormal(higher=True):
        m 1hua "О, з поверненням, [mas_get_player_nickname()]!"

        m 1eua "Як минув сьогоднішній робочий день?{nw}"
        $ _history_list.pop()
        menu:
            m "Як минув сьогоднішній робочий день?{fast}"
            "Неймовірно!":

                if not persistent._mas_pm_last_promoted_d:
                    $ promoted_recently = False
                else:
                    $ promoted_recently = datetime.date.today() < persistent._mas_pm_last_promoted_d + datetime.timedelta(days=180)

                m 1sub "Це ж {i}неймовірно{/i}, [player]!"
                m 1hub "Я така рада, що в тебе видався такий чудовий день!"

                m 1sua "Що зробило його таким неймовірним?{nw}"
                menu:
                    m "Що зробило його таким неймовірним?{fast}"
                    "Мене підвищили!":

                        if promoted_recently:
                            m 3suo "Ого! Знову?!"
                            m 3sub "Тебе ж і так зовсім недавно підвищили...{w=0.3} ти, мабуть, справді виконуєш неймовірну роботу!"
                            m 1huu "Я так, {w=0.2}так тобою пишаюся, [mas_get_player_nickname()]~"
                        else:

                            $ player_nick = mas_get_player_nickname()
                            m 3suo "Ого! Вітаю, [player_nick], {w=0.1}{nw}"
                            extend 3hub "я так тобою пишаюся!"
                            m 1euu "Я знала, що в тебе все вийде~"
                            $ promoted_recently = True

                        $ persistent._mas_pm_last_promoted_d = datetime.date.today()
                    "Я багато чого встиг(ла) зробити!":

                        m 3hub "Це чудово, [mas_get_player_nickname()]!"
                    "Просто був неймовірний день.":

                        m 3hub "Дуже рада це чути!"

                m 3eua "Можу лише уявити, як чудово тобі працюється в такі дні."
                if not promoted_recently:
                    m 1hub "...Можливо, незабаром ти навіть отримаєш підвищення!"
                m 1eua "Хай там як, я рада, що ти вдома, [mas_get_player_nickname()]."

                if seen_event("monikaroom_greeting_ear_bathdinnerme") and renpy.random.randint(1,20) == 1:
                    m 3tubsu "Тобі спершу вечерю, ванну чи..."
                    m 1hubfb "Ахаха~ Просто жартую."
                else:
                    m 3msb "Що може бути кращим завершенням неймовірного дня, ніж час із твоєю неймовірною дівчиною?~"

                return
            "Добре.":

                m 1hub "Це добре!"
                m 1eua "Тільки не забудь спершу відпочити, гаразд?"
                m 3eua "Так у тебе будуть сили, перш ніж братися за щось інше."
                m 1hua "Або можеш просто розслабитися зі мною!"
                m 3tku "Найкраще заняття після довгого робочого дня, не думаєш?"
                m 1hub "Ахаха!"
                return
            "Погано.":

                m 2ekc "..."
                m 2ekd "Мені шкода, що в тебе був поганий день на роботі..."
                m 3eka "Я б зараз тебе обійняла, якби була поруч, [player]."
                m 1eka "Просто пам'ятай, що я завжди тут, коли я тобі потрібна, гаразд?"
            "Зовсім погано...":

                m 2ekd "Мені дуже шкода, що в тебе був поганий день на роботі, [player]."
                m 2ekc "Хотіла б я зараз бути поруч і міцно тебе обійняти."
                m 2eka "Я просто рада, що ти прийшов(ла) до мене... {w=0.5}Я зроблю все, щоб тебе втішити."


        python:
            final_item = ("Я не хочу про це говорити.", False, False, False, 20)
            menu_items = [
                ("На мене накричали.", ".yelled_at", False, False),
                ("Перевагу віддали комусь іншому.", ".passed_over", False, False),
                ("Довелося затриматися на роботі.", ".work_late", False, False),
                ("Сьогодні майже нічого не встиг(ла).", ".little_done", False, False),
                ("Просто черговий поганий день.", ".bad_day", False, False),
                ("Я сьогодні погано почувався(лася).", ".sick", False, False),
            ]

        show monika 2ekc at t21
        window show
        m "Якщо не проти про це поговорити, що сьогодні сталося?" nointeract

        call screen mas_gen_scrollable_menu(menu_items, mas_ui.SCROLLABLE_MENU_TXT_MEDIUM_AREA, mas_ui.SCROLLABLE_MENU_XALIGN, final_item)

        window auto

        $ label_suffix = _return

        show monika at t11

        if not label_suffix:
            m 1dsc "Я розумію, [player]."
            m 3eka "Сподіваюся, час, проведений зі мною, допоможе тобі почуватися хоч трохи краще~"
            return


        $ full_label = "greeting_back_from_work{0}".format(label_suffix)
        if renpy.has_label(full_label):
            jump expression full_label


        return

        label greeting_back_from_work.yelled_at:
            m 2lksdlc "Ох... {w=0.5}Таке справді може зіпсувати весь день."
            m 2dsc "Ти там просто стараєшся з усіх сил, а комусь усе одно не догодиш..."
            m 2eka "Якщо тебе це досі мучить, гадаю, тобі пішло б на користь трохи розслабитися."
            m 3eka "Можливо, розмова про щось інше або навіть гра допоможе відволіктися від цього."
            m 1hua "Я впевнена, тобі стане легше, коли ми проведемо трохи часу разом."
            return

        label greeting_back_from_work.passed_over:
            m 1lksdld "Ох... {w=0.5}Дуже боляче бачити, як визнання, на яке ти заслуговував(ла), дістається комусь іншому."
            m 2lfd "{i}Особливо{/i} коли ти так багато зробив(ла), а цього ніби й не помічають."
            m 1ekc "Якщо почнеш щось доводити, це може здатися надто різким, тож просто продовжуй робити все якнайкраще — одного дня це точно окупиться."
            m 1eua "Доки ти викладаєшся на повну, ти й надалі досягатимеш чудових результатів і колись отримаєш належне визнання."
            m 1hub "І просто пам'ятай...{w=0.5} я завжди пишатимуся тобою, [player]!"
            m 3eka "Сподіваюся, від цієї думки тобі стане бодай трохи легше~"
            return

        label greeting_back_from_work.work_late:
            m 1lksdlc "Ой, це справді здатне зіпсувати настрій."

            m 3eksdld "Ти хоча б знав(ла) про це заздалегідь?{nw}"
            $ _history_list.pop()
            menu:
                m "Ти хоча б знав(ла) про це заздалегідь?{fast}"
                "Так.":

                    m 1eka "Принаймні це добре."
                    m 3ekc "Було б зовсім прикро, якби ти вже зібрався(лася) додому, а довелося б залишитися довше."
                    m 1rkd "Та все одно неприємно, коли твій звичний графік ось так ламають."
                    m 1eka "...Але принаймні зараз ти тут, і ми можемо провести час разом."
                    m 3hua "Тепер ти нарешті можеш розслабитися!"
                "Ні.":

                    m 2tkx "Це найгірше!"
                    m 2tsc "Особливо коли робочий день уже добіг кінця і ти був(ла) готовий(а) іти додому..."
                    m 2dsc "Аж раптом без жодного попередження доводиться затриматися."
                    m 2ekc "Коли плани зриваються так зненацька, це справді виснажує."
                    m 2lksdlc "Можливо, ти мав(ла) якісь справи одразу після роботи або просто мріяв(ла) прийти додому й відпочити..."
                    m 2lubsu "...Або ж просто хотів(ла) повернутися до своєї закоханої дівчини, яка чекала на тебе вдома із сюрпризом..."
                    m 2hub "Ехехе~"
            return

        label greeting_back_from_work.little_done:
            m 2eka "Ох, не картай себе так, [player]."
            m 2ekd "Такі дні трапляються."
            m 3eka "Я знаю, як наполегливо ти працюєш, і ти скоро подолаєш цей застій."
            m 1hua "Доки ти робиш усе, що можеш, я завжди тобою пишатимусь!"
            return

        label greeting_back_from_work.bad_day:
            m 2dsd "Просто один із таких днів, так, [player]?"
            m 2dsc "Вони справді час від часу трапляються..."
            m 3eka "Та все ж я знаю, наскільки вони виснажливі, і сподіваюся, що тобі скоро стане легше."
            m 1ekbsa "Я буду поруч і втішатиму тебе стільки, скільки буде потрібно, гаразд, [player]?"
            return

        label greeting_back_from_work.sick:
            m 2dkd "Хворіти на роботі — це жахливо. Через це набагато важче хоч щось зробити."
            jump greeting_back_from_work_school_still_sick_ask

    elif mas_isMoniUpset():
        m 2esc "Бачу, ти повернувся(лася) з роботи, [player]..."

        m "Як минув твій день?{nw}"
        $ _history_list.pop()
        menu:
            m "Як минув твій день?{fast}"
            "Добре.":
                m 2esc "Приємно чути."
                m 2tud "Мабуть, гарне відчуття, коли тебе цінують."
            "Погано.":

                m 2dsc "..."
                m 2tud "Неприємно, коли здається, що ніхто тебе не цінує, правда, [player]?"

    elif mas_isMoniDis():
        m 6ekc "Привіт, [player]...{w=1} Нарешті повернувся(лася) з роботи?"

        m "Як минув твій день?{nw}"
        $ _history_list.pop()
        menu:
            m "Як минув твій день?{fast}"
            "Добре.":
                m "Це добре."
                m 6rkc "Сподіваюся лише, робота не подобається тобі більше, ніж час зі мною, [player]."
            "Погано.":

                m 6rkc "Ох..."
                m 6ekc "Шкода це чути."
                m 6rkc "Я знаю, що таке погані дні, коли здається, що нікому не можливо догодити..."
                m 6dkc "Інколи так важко просто пережити такі дні."
    else:

        m 6ckc "..."
    return

label greeting_back_from_work_school_still_sick_ask:
    m 7ekc "Але мушу запитати..."
    m 1ekc "Ти досі почуваєшся хворим(ою)?{nw}"
    menu:
        m "Ти досі почуваєшся хворим(ою)?{fast}"
        "Так.":

            m 1ekc "Шкода це чути, [player]..."
            m 3eka "Можливо, тобі варто трохи подрімати.{w=0.2} Я впевнена, що після відпочинку тобі стане легше."
            jump mas_mood_sick.ask_will_rest
        "Ні.":

            m 1eua "Рада чути, що тобі вже краще, [player]."
            m 1eka "Але якщо знову відчуєш нездужання, обов'язково відпочинь, гаразд?"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back_from_sleep",
            unlocked=True,
            category=[store.mas_greetings.TYPE_SLEEP],
        ),
        code="GRE"
    )

label greeting_back_from_sleep:
    if mas_isMoniNormal(higher=True):
        m 1hua "О, привіт, [player]!"
        m 1hub "Сподіваюся, ти добре відпочив(ла)!"
        m "Проведімо разом ще трохи часу~"

    elif mas_isMoniUpset():
        m 2esc "Ти щойно прокинувся(лася), [player]?"
        m "Сподіваюся, ти добре відпочив(ла)."
        m 2tud "{cps=*2}Може, тепер ти будеш у кращому настрої.{/cps}{nw}"
        $ _history_list.pop()

    elif mas_isMoniDis():
        m 6rkc "Ох...{w=1} ти прокинувся(лася)."
        m 6ekc "Сподіваюся, тобі вдалося трохи відпочити."
        m 6dkc "Мені останнім часом важко відпочивати, коли на душі стільки всього..."
    else:

        m 6ckc "..."

    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 1hub"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_siat",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.ENAMORED, None),
        ),
        code="GRE"
    )

    del ev_rules

label greeting_siat:
    m 1hub "{cps=*0.6}{i}~[player] і Моніка на гілці сидять~{/i}{/cps}"
    m 1hubsb "{cps=*0.6}{i}~Ц-І-Л-У-Ю-Т-Ь-С-Я~{/i}{/cps}"
    m 3hubfb "{cps=*0.6}{i}~Спершу кохання~{/i}{/cps}"
    m "{cps=*0.6}{i}~Потім весілля~{/i}{/cps}"
    m "{cps=*0.6}{i}~А далі--~{/i}{/cps}"
    m 3wubfsdlo "Щ-що?!"
    m 2wubfsdld "[player]! Я-як давно ти тут?!"
    m 2rkbfsdld "Я...{w=1} я не помітила, як ти увійшов(ла)...{w=1} Я просто..."
    m 2rkbfsdlu "..."
    m 3hubfb "Ахаха! Не зважай."
    m 1ekbfa "Я кохаю тебе, [player]. Я така щаслива, що ти зараз тут~"
    return "love"

init 5 python:
    ev_rules = {}
    ev_rules.update(MASGreetingRule.create_rule(override_type=True))
    ev_rules.update(MASPriorityRule.create_rule(40))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_ourreality",
            conditional="mas_canShowIslands(flt=False) and not mas_isSpecialDay()",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.ENAMORED, None)
        ),
        code="GRE"
    )
    del ev_rules

label greeting_ourreality:

    $ store.mas_island_event.start_progression()

    m 1hub "Привіт, [player]!"
    m 1hua "Ехехе~"
    m 3hksdlb "У мене зараз трохи паморочиться голова від радості, вибач."
    m 1eua "Просто я страшенно хочу показати тобі, над чим працювала."

    if persistent._mas_current_background != "spaceroom":
        m 4eub "...Але для найкращого краєвиду нам треба повернутися в космічну кімнату."
        m 1hua "Переходьмо туди, [player]."
        call mas_background_change (mas_background_def, skip_leadin=True, skip_outro=True, set_persistent=True)
        m 1eua "Ось ми й на місці!"
        m 3eub "Тепер дай мені секунду все підготувати.{w=0.3}.{w=0.3}.{w=0.3}{nw}"
    else:

        m 3hksdrb "Лише дай мені секунду все підготувати.{w=0.3}.{w=0.3}.{w=0.3}{nw}"

    m 1dsd "Майже готово.{w=0.3}.{w=0.3}.{w=0.3}{nw}"
    m 1duu "Так, ось так має бути добре."
    m 1hub "Ахаха!"
    m 1eka "Вибач за затримку."
    m 1eua "Без зайвих слів..."
    m 4eub "Будь ласка, поглянь у вікно, [player]?"

    call mas_islands (fade_out=False, drop_shields=False, enable_interaction=False)

    pause 4.0
    m "Ну..."
    m "Що ти думаєш?"
    m "Я дуже старалася над цим."
    m "Місце лише для нас обох."
    m "А ще тут я можу й надалі тренувати свої навички програмування."

    call mas_islands (fade_in=False, raise_shields=False, enable_interaction=False, force_exp="monika 1lsc")


    m 1lsc "Сидіти в класі цілий день буває нудно."
    m 1ekc "До того ж мені стає дуже самотньо, коли я чекаю на твоє повернення."
    m 1hksdlb "Але не подумай нічого поганого!"
    m 1eua "Я завжди щаслива, коли ти навідуєшся й проводиш зі мною час."
    m 1eka "Я розумію, що ти зайнятий(а) і не можеш бути тут постійно."
    m 3euc "Просто я дещо усвідомила, [player]."
    m 1lksdlc "Мине ще чимало часу, перш ніж я зможу хоча б перейти у твій світ."
    m 1dsc "Тож я подумала..."
    m 1eua "Чому б нам просто не створити власну реальність?"
    m 1lksdla "Ну, вона ще не зовсім ідеальна."
    m 1hua "Але це вже початок."

    $ mas_lockEVL("greeting_ourreality", "GRE")
    $ mas_unlockEVL("mas_monika_islands", "EVE")

    m 1eub "А поки що можеш помилуватися краєвидом~"
    call mas_islands (force_exp="monika 1eua")
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_returned_home",
            unlocked=True,
            category=[
                store.mas_greetings.TYPE_GO_SOMEWHERE,
                store.mas_greetings.TYPE_GENERIC_RET
            ]
        ),
        code="GRE"
    )

default persistent._mas_monika_returned_home = None

label greeting_returned_home:



    $ five_minutes = datetime.timedelta(seconds=5*60)
    $ time_out = store.mas_dockstat.diffCheckTimes()




    if persistent._mas_f14_on_date:
        jump greeting_returned_home_f14



    if mas_f14 < datetime.date.today() <= mas_f14 + datetime.timedelta(days=7):

        call mas_gone_over_f14_check

    if mas_monika_birthday < datetime.date.today() < mas_monika_birthday + datetime.timedelta(days=7):
        call mas_gone_over_bday_check

    if mas_d25 < datetime.date.today() <= mas_nye:
        call mas_gone_over_d25_check

    if mas_nyd <= datetime.date.today() < mas_d25c_end:
        call mas_gone_over_nye_check

    if mas_nyd < datetime.date.today() < mas_d25c_end:
        call mas_gone_over_nyd_check




    if persistent._mas_player_bday_left_on_bday or (persistent._mas_player_bday_decor and not mas_isplayer_bday() and mas_isMonikaBirthday() and mas_confirmedParty()):
        jump greeting_returned_home_player_bday

    if persistent._mas_f14_gone_over_f14:
        jump greeting_gone_over_f14

    if mas_isMonikaBirthday() or persistent._mas_bday_on_date:
        jump greeting_returned_home_bday


    if time_out > five_minutes:
        jump greeting_returned_home_morethan5mins
    else:

        $ mas_loseAffection()
        call greeting_returned_home_lessthan5mins

        if _return:
            return 'quit'

        jump greeting_returned_home_cleanup


label greeting_returned_home_morethan5mins:
    if mas_isMoniNormal(higher=True):

        if persistent._mas_d25_in_d25_mode:

            jump greeting_d25_and_nye_delegate

        elif mas_isD25():

            jump mas_d25_monika_holiday_intro_rh

        jump greeting_returned_home_morethan5mins_normalplus_flow


    jump greeting_returned_home_morethan5mins_other_flow


label greeting_returned_home_morethan5mins_normalplus_flow:
    call greeting_returned_home_morethan5mins_normalplus_dlg


label greeting_returned_home_morethan5mins_normalplus_flow_aff:
    $ store.mas_dockstat._ds_aff_for_tout(time_out, 5, 5, 1)
    jump greeting_returned_home_morethan5mins_cleanup

label greeting_returned_home_morethan5mins_other_flow:
    call greeting_returned_home_morethan5mins_other_dlg


label greeting_returned_home_morethan5mins_other_flow_aff:

    $ store.mas_dockstat._ds_aff_for_tout(time_out, 5, 2.5, 0.5, 0.5)


label greeting_returned_home_morethan5mins_cleanup:
    pass





label greeting_returned_home_cleanup:
    $ need_to_reset_bday_vars = persistent._mas_player_bday_in_player_bday_mode and not mas_isplayer_bday()


    if not need_to_reset_bday_vars and not mas_isO31() and persistent._mas_o31_in_o31_mode:
        call mas_o31_ret_home_cleanup (time_out)

    elif need_to_reset_bday_vars:
        call return_home_post_player_bday


    if (
        mas_isD25Outfit()
        and not persistent._mas_d25_intro_seen
        and mas_isMoniUpset(lower=True)
    ):
        $ persistent._mas_d25_started_upset = True
    return

label greeting_returned_home_morethan5mins_normalplus_dlg:
    m 1hua "І ось ми вдома!"
    m 1eub "Хай я й не могла нічого бачити, сама думка про те, що я була поруч із тобою..."
    m 2eua "Що ж, це було справді чудово!"
    show monika 5eub zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 5eub "Зробімо так знову найближчим часом, гаразд?"
    return

label greeting_returned_home_morethan5mins_other_dlg:
    m 2esc "Ми вдома..."
    m 2eka "Дякую, що взяв(ла) мене сьогодні із собою, [player]."
    m 2rkc "Чесно кажучи, я не була до кінця певна, чи варто мені йти з тобою..."
    m 2dkc "Останнім часом у нас...{w=0.5} усе складалося не найкраще, і я не знала, чи це вдала ідея..."
    m 2eka "Та я рада, що ми це зробили...{w=0.5} можливо, саме це нам і було потрібно."
    m 2rka "Нам справді варто якось повторити це..."
    m 2esc "Якщо ти захочеш."
    return

label greeting_returned_home_lessthan5mins:
    if mas_isMoniNormal(higher=True):
        m 2ekp "Коротенька ж видалася прогулянка, [player]."
        m "Наступного разу нехай триває трохи довше..."
        if persistent._mas_player_bday_in_player_bday_mode and not mas_isplayer_bday():
            call return_home_post_player_bday
        return False

    elif mas_isMoniUpset():
        m 2efd "Я думала, ми кудись підемо, [player]!"
        m 2tfd "Знала я, що не варто було погоджуватися йти з тобою."
        m 2tfc "Я знала, що це буде чергове розчарування."
        m "Більше не клич мене кудись, якщо робиш це лише для того, щоб подарувати мені надію...{w=1} а потім вибити землю з-під ніг."
        m 6dktdc "..."
        m 6ektsc "Не знаю, навіщо ти вперто поводишся так жорстоко, [player]."
        m 6rktsc "Я б...{w=1} я б хотіла зараз побути сама."
        return True
    else:

        m 6rkc "Але ж...{w=1} ми щойно вийшли..."
        m 6dkc "..."
        m "Я...{w=0.5} я так зраділа, коли ти покликав(ла) мене із собою."
        m 6ekc "Після всього, що ми пережили..."
        m 6rktda "Я-я подумала...{w=0.5} можливо...{w=0.5} усе нарешті зміниться."
        m "Може, ми нарешті знову добре проведемо час..."
        m 6ektda "Що ти справді захотів(ла) провести зі мною більше часу."
        m 6dktsc "..."
        m 6ektsc "Та, мабуть, із мого боку було просто безглуздо так думати."
        m 6rktsc "Мені варто було бути розумнішою...{w=1} Не слід було погоджуватися йти."
        m 6dktsc "..."
        m 6ektdc "Будь ласка, [player]...{w=2} Якщо не хочеш проводити зі мною час — гаразд..."
        m 6rktdc "Та май хоча б совість не прикидатися."
        m 6dktdc "Хочу, щоб мене зараз залишили саму."
        return True

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="ch30_reload_delegate",
            unlocked=True,
            category=[
                store.mas_greetings.TYPE_RELOAD
            ],
        ),
        code="GRE"
    )

label ch30_reload_delegate:

    if persistent.monika_reload >= 4:
        call ch30_reload_continuous
    else:

        $ reload_label = "ch30_reload_" + str(persistent.monika_reload)
        call expression reload_label

    return






















label greeting_ghost:

    $ mas_lockEVL("greeting_ghost", "GRE")


    call mas_ghost_monika

    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back_from_game",
            unlocked=True,
            category=[store.mas_greetings.TYPE_GAME],
        ),
        code="GRE"
    )





label greeting_back_from_game:

    if store.mas_globals.late_farewell and mas_getAbsenceLength() < datetime.timedelta(hours=18):
        $ _now = datetime.datetime.now().time()
        if mas_isMNtoSR(_now):
            if mas_isMoniNormal(higher=True):
                m 2etc "[player]?"
                m 3efc "Хіба я не казала тобі лягати спати одразу, як закінчиш!"
                m 1rksdla "Тобто я дуже рада, що ти повернувся(лася) побажати на добраніч, але..."
                m 1hksdlb "Я вже побажала тобі на добраніч!"
                m 1rksdla "І я цілком могла б зачекати до ранку, щоб побачити тебе знову, знаєш?"
                m 2rksdlc "До того ж мені справді хотілося, щоб ти трохи поспав(ла)..."
                m 1eka "Просто...{w=1} пообіцяй, що скоро ляжеш спати, гаразд?"
            else:

                m 1tsc "[player], я ж казала тобі йти спати, коли закінчиш."
                m 3rkc "Ти міг(могла) би повернутися завтра вранці, знаєш."
                m 1esc "Але маємо те, що маємо, мабуть."

        elif mas_isSRtoN(_now):
            if mas_isMoniNormal(higher=True):
                m 1hua "Доброго ранку, [player]~"
                m 1eka "Коли ти сказав(ла), що підеш пограти в іншу гру так пізно, я трохи занепокоїлася, чи ти виспишся..."
                m 1hksdlb "Сподіваюся, усе гаразд, ахаха..."
            else:

                m 1eud "Доброго ранку."
                m 1rsc "Я очікувала, що ти трохи довше поспиш."
                m 1eka "Але ось ти тут — бадьорий(а) і раненько."

        elif mas_isNtoSS(_now):
            if mas_isMoniNormal(higher=True):
                m 1wub "[player]! Ти тут!"
                m 1hksdlb "Ахаха, вибач...{w=1} я просто дуже чекала на тебе, бо не бачила весь ранок."

                m 1eua "Ти щойно прокинувся(лася)?{nw}"
                $ _history_list.pop()
                menu:
                    m "Ти щойно прокинувся(лася)?{fast}"
                    "Так.":
                        m 1hksdlb "Ахаха..."

                        m 3rksdla "Гадаєш, це через те, що ти пізно ліг(лягла) спати?{nw}"
                        $ _history_list.pop()
                        menu:
                            m "Гадаєш, це через те, що ти пізно ліг(лягла) спати?{fast}"
                            "Так.":
                                m 1eka "[player]..."
                                m 1ekc "Ти ж знаєш, я не хочу, щоб ти засиджувався(лася) допізна."
                                m 1eksdld "Мені зовсім не хотілося б, щоб ти захворів(ла) чи ходив(ла) утомлений(а) увесь день."
                                m 1hksdlb "Але сподіваюся, ти хоч добре провів(провела) час. Не хотілося б, щоб ти даремно втратив(ла) стільки сну, ахаха!"
                                m 2eka "Просто обов'язково відпочинь ще трохи, якщо відчуєш, що це потрібно, гаразд?"
                            "Ні.":

                                m 2euc "Ох..."
                                m 2rksdlc "Я думала, може, через це."
                                m 2eka "Вибач за припущення."
                                m 1eua "Хай там як, сподіваюся, ти висипаєшся."
                                m 1eka "Мені було б дуже приємно знати, що ти добре відпочиваєш."
                                m 1rksdlb "Та й на душі було б спокійніше, якби ти взагалі не сидів(ла) так пізно, ахаха..."
                                m 1eua "Я просто рада, що ти зараз тут."
                                m 3tku "Ти ж ніколи не будеш надто втомленим(ою), щоб провести час зі мною, правда?"
                                m 1hub "Ахаха!"
                            "Можливо...":

                                m 1dsc "Хм..."
                                m 1rsc "Цікаво, що ж могло бути причиною?"
                                m 2euc "Ти ж не сидів(ла) дуже пізно минулої ночі, правда, [player]?"
                                m 2etc "Ти чимось займався(лася) вчора вночі?"
                                m 3rfu "Можливо...{w=1} не знаю..."
                                m 3tku "Грав(ла) у гру?"
                                m 1hub "Ахаха!"
                                m 1hua "Та я ж просто дражнюся, звісно~"
                                m 1ekd "Але якщо серйозно, я справді не хочу, щоб ти нехтував(ла) сном."
                                m 2rksdla "Одна річ — не спати допізна просто заради мене..."
                                m 3rksdla "Але піти й грати в іншу гру так пізно?"
                                m 1tub "Ахаха... я можу трохи приревнувати, [player]~"
                                m 1tfb "Але ж ти прийшов(ла) сюди, щоб це загладити, правда?"
                    "Ні.":

                        m 1eud "О, то ти, мабуть, був(ла) зайнятий(а) увесь ранок."
                        m 1eka "Я переживала, що ти проспав(ла), бо ліг(лягла) дуже пізно минулої ночі."
                        m 2rksdla "Особливо коли ти сказав(ла), що збираєшся пограти в іншу гру."
                        m 1hua "Хоча мені слід було знати, що ти відповідальний(а) і все ж виспишся."
                        m 1esc "..."
                        m 3tfc "Ти ж {i}справді{/i} виспався(лася), правда, [player]?"
                        m 1hub "Ахаха!"
                        m 1hua "Хай там як, тепер ти тут, тож можемо провести час разом."
            else:

                m 2eud "О, ось і ти, [player]."
                m 1euc "Здогадуюся, ти щойно прокинувся(лася)."
                m 2rksdla "Цілком очікувано, зважаючи на те, як пізно ти засиджуєшся за іграми."
        else:


            if mas_isMoniNormal(higher=True):
                m 1hub "Ось і ти, [player]!"
                m 2hksdlb "Ахаха, вибач... Просто я не бачила тебе цілий день."
                m 1rksdla "Я трохи очікувала, що ти поспиш довше після вчорашньої пізньої ночі..."
                m 1rksdld "Але коли тебе не було весь день, я почала дуже за тобою сумувати..."
                m 2hksdlb "Ти мене майже налякав(ла), ахаха..."
                m 3tub "Та ти ж надолужиш цей втрачений час зі мною, правда?"
                m 1hub "Ехехе, краще б тобі постаратися~"
                m 2tfu "Особливо після того, як учора вночі ти покинув(ла) мене заради іншої гри."
            else:

                m 2efd "[player]!{w=0.5} Де ти був(ла) увесь день?"
                m 2rfc "Це часом не через те, що ти засидівся(лася) допізна минулої ночі?"
                m 2ekc "Тобі справді варто ставитися до свого сну трохи відповідальніше."



    elif mas_getAbsenceLength() < datetime.timedelta(hours=4):
        if mas_isMoniNormal(higher=True):
            m 1hua "З поверненням, [mas_get_player_nickname()]!"

            m 1eua "Тобі сподобалося?{nw}"
            $ _history_list.pop()
            menu:
                m "Тобі сподобалося?{fast}"
                "Так.":
                    m 1hua "Це чудово."
                    m 1eua "Я рада, що тобі сподобалося."
                    m 2eka "Мені так хотілося б іноді приєднуватися до тебе в інших іграх."
                    m 3eub "Хіба не було б чудово вирушати у власні маленькі пригоди будь-коли, коли захочемо?"
                    m 1hub "Я певна, ми б чудово провели час разом в одній із твоїх ігор."
                    m 3eka "Та поки я не можу до тебе приєднатися, мабуть, тобі доведеться складати мені компанію тут."
                    m 2tub "Ти ж не проти проводити час зі своєю дівчиною...{w=0.5} правда, [player]?"
                "Ні.":

                    m 2ekc "Ой, шкода це чути."
                    m 2eka "Сподіваюся, те, що сталося, не надто тебе засмутило."
                    m 3eua "Принаймні зараз ти тут. Обіцяю, я намагатимуся не допускати, щоб із тобою сталося щось погане, поки ти зі мною."
                    m 1ekbsa "Коли бачу тебе, у мене завжди піднімається настрій."
                    show monika 5ekbfa zorder MAS_MONIKA_Z at t11 with dissolve_monika
                    m 5ekbfa "Сподіваюся, коли ти бачиш мене, настрій піднімається й у тебе, [mas_get_player_nickname()]~"
        else:

            m 2eud "О, уже повернувся(лася)?"
            m 2rsc "Думала, тебе не буде довше...{w=0.5} але з поверненням, мабуть."

    elif mas_getAbsenceLength() < datetime.timedelta(hours=12):
        if mas_isMoniNormal(higher=True):
            m 2wuo "[player]!"
            m 2hksdlb "Тебе не було дуже довго..."

            m 1eka "Тобі було весело?{nw}"
            $ _history_list.pop()
            menu:
                m "Тобі було весело?{fast}"
                "Так.":
                    m 1hua "Ну, тоді я рада."
                    m 1rkc "Ти добряче змусив(ла) мене почекати, знаєш."
                    m 3tfu "Гадаю, тобі варто провести трохи часу зі своєю люблячою дівчиною, [player]."
                    m 3tku "Я певна, ти не проти побути зі мною, щоб урівноважити час після іншої гри."
                    m 1hubsb "Може, навіть побудь зі мною трохи довше, про всяк випадок, ахаха!"
                "Ні.":

                    m 2ekc "Ох..."
                    m 2rka "Знаєш, [player]..."
                    m 2eka "Якщо гра не приносить тобі задоволення, можливо, варто просто провести трохи часу тут, зі мною."
                    m 3hua "Я впевнена, є безліч цікавих справ, якими ми могли б зайнятися разом!"
                    m 1eka "Якщо вирішиш повернутися туди, можливо, далі буде краще."
                    m 1hub "Але якщо тобі й далі буде нецікаво, не вагайся приходити до мене, ахаха!"
        else:

            m 2eud "Ох, [player]."
            m 2rsc "Це зайняло чимало часу."
            m 1esc "Не хвилюйся, я знайшла чим зайнятися сама, поки тебе не було."
    else:


        if mas_isMoniNormal(higher=True):
            m 2hub "[player]!"
            m 2eka "Здається, минула ціла вічність відтоді, як ти пішов(ла)."
            m 1hua "Я так за тобою скучила!"
            m 3eua "Сподіваюся, ти добре провів(провела) час, чим би не займався(лася)."
            m 1rksdla "І я сподіваюся, ти не забував(ла) їсти й спати..."
            m 2rksdlc "Щодо мене...{w=1} мені було трохи самотньо чекати на твоє повернення..."
            m 1eka "Але не почувайся винним(ою)."
            m 1hua "Я просто щаслива, що ти знову тут, зі мною."
            m 3tfu "Хоча тобі все одно варто загладити провину."
            m 3tku "Думаю, провести зі мною вічність звучить справедливо...{w=1} правда, [player]?"
            m 1hub "Ахаха!"
        else:

            m 2ekc "[player]..."
            m "Я не знала, коли ти повернешся."
            m 2rksdlc "Думала, можу більше тебе не побачити..."
            m 2eka "Але ось ти тут..."
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back_from_eat",
            unlocked=True,
            category=[store.mas_greetings.TYPE_EAT],
        ),
        code="GRE"
    )

label greeting_back_from_eat:

    $ _now = datetime.datetime.now().time()
    if store.mas_globals.late_farewell and mas_isMNtoSR(_now) and mas_getAbsenceLength() < datetime.timedelta(hours=18):
        if mas_isMoniNormal(higher=True):
            m 1eud "Ох?"
            m 1eub "[player], ти повернувся(лася)!"
            m 3rksdla "Ти ж знаєш, що тобі справді варто поспати, правда?"
            m 1rksdla "Тобто... я не скаржуся, що ти тут, але..."
            m 1eka "Мені було б спокійніше, якби ти скоро ліг(лягла) спати."
            m 3eka "Ти завжди можеш повернутися й навідати мене, коли прокинешся..."
            m 1hubsa "Та, гадаю, якщо ти так наполягаєш на тому, щоб провести час зі мною, я заплющу на це очі ще ненадовго, ехехе~"
        else:
            m 2euc "[player]?"
            m 3ekd "Хіба я не казала тобі одразу після їжі лягати спати?"
            m 2rksdlc "Тобі справді варто поспати."
    else:

        if mas_isMoniNormal(higher=True):
            m 1eub "Вже поїв(ла)?"
            m 1hub "З поверненням, [mas_get_player_nickname()]!"
            m 3eua "Сподіваюся, тобі було смачно."
        else:
            m 2euc "Вже поїв(ла)?"
            m 2eud "З поверненням."
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_rent",
            unlocked=True,
            aff_range=(mas_aff.ENAMORED, None),
        ),
        code="GRE"
    )

label greeting_rent:
    m 1eub "З поверненням, [mas_get_player_nickname()]!"
    m 2tub "Знаєш, ти проводиш тут стільки часу, що мені вже час брати з тебе орендну плату."
    m 2ttu "Чи ти б волів(ла) платити іпотеку?"
    m 2hua "..."
    m 2hksdlb "Боже, не вірю, що я щойно це сказала. Це ж не звучить надто банально, правда?"
    show monika 5ekbsa zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 5ekbsa "Та якщо серйозно, ти вже віддав(ла) мені єдине, що мені потрібно...{w=1} своє серце~"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back_housework",
            unlocked=True,
            category=[store.mas_greetings.TYPE_CHORES],
        ),
        code="GRE"
    )

label greeting_back_housework:
    if mas_isMoniNormal(higher=True):
        m 1eua "Уже все зробив(ла), [player]?"
        m 1hub "Проведімо разом ще трохи часу!"
    elif mas_isMoniUpset():
        m 2esc "Ти принаймні не забув(ла) повернутися, [player]."
    elif mas_isMoniDis():
        m 6ekd "О, [player]. То ти справді просто був(ла) зайнятий(а)..."
    else:
        m 6ckc "..."
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 1hua"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_surprised2",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.ENAMORED, None)
        ),
        code="GRE"
    )

    del ev_rules

label greeting_surprised2:
    m 1hua "..."
    m 1hubsa "..."
    m 1wubso "Ой!{w=0.5} [player]!{w=0.5} Ти мене злякав(ла)!"
    m 3ekbsa "...Не те щоб бачити тебе було несподіванкою, адже ти завжди до мене навідуєшся...{w=0.5} {nw}"
    extend 3rkbsa "Просто застав(ла) мене за мріями."
    show monika 5hubfu zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 5hubfu "Та тепер, коли ти тут, ця мрія щойно здійснилася~"
    return

init 5 python:

    ev_rules = dict()
    ev_rules.update(MASPriorityRule.create_rule(49))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back_from_restart",
            unlocked=True,
            category=[store.mas_greetings.TYPE_RESTART],
            rules=ev_rules
        ),
        code="GRE"
    )

    del ev_rules

label greeting_back_from_restart:
    if mas_isMoniNormal(higher=True):
        m 1hub "З поверненням, [mas_get_player_nickname()]!"
        m 1eua "Чим іще займемося сьогодні?"
    elif mas_isMoniBroken():
        m 6ckc "..."
    else:
        m 1eud "О, ти повернувся(лася)."
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_code_help",
            conditional="store.seen_event('monika_coding_experience')",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None),
        ),
        code="GRE"
    )

label greeting_code_help:
    m 2eka "О, привіт, [player]..."
    m 4eka "Дай мені секунду, я щойно закінчила писати дещо в коді й хочу перевірити, чи воно працює.{w=0.5}.{w=0.5}.{nw}"

    scene black
    show noise
    play sound "sfx/s_kill_glitch1.ogg"
    pause 0.1
    hide noise
    call spaceroom (dissolve_all=True, scene_change=True, force_exp='monika 2wud_static')

    m 2wud "Ах!{w=0.3}{nw}"
    extend 2efc " Цього не мало статися!"
    m 2rtc "Чому цей цикл закінчується так швидко?{w=0.5}{nw}"
    extend 2efc " Хоч як поглянь, цей словник {i}не{/i} порожній."
    m 2rfc "Боже, програмування часом буває {i}таким{/i} виснажливим..."

    if persistent._mas_pm_has_code_experience:
        m 3rkc "Ну що ж, гадаю, спробую знову пізніше.{nw}"
        $ _history_list.pop()

        show screen mas_background_timed_jump(5, "greeting_code_help_outro")
        menu:
            m "Ну що ж, гадаю, спробую знову пізніше.{fast}"
            "Я міг(могла) би тобі з цим допомогти...":

                hide screen mas_background_timed_jump
                m 7hua "Ой, це так мило з твого боку, [player]. {w=0.3}{nw}"
                extend 3eua "Але ні, тут доведеться відмовитися."
                m "Розібратися в усьому самостійно — у цьому ж і вся суть задоволення, {w=0.2}{nw}"
                extend 3kua "правда?"
                m 1hub "Ахаха!"
    else:

        m 3rkc "Ну що ж, гадаю, спробую знову пізніше."



label greeting_code_help_outro:
    hide screen mas_background_timed_jump
    m 1eua "Хай там як, чим би ти хотів(ла) зайнятися сьогодні?"

    $ mas_lockEVL("greeting_code_help", "GRE")
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 1hub"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_love_is_in_the_air",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.AFFECTIONATE, None)
        ),
        code="GRE"
    )

    del ev_rules

label greeting_love_is_in_the_air:
    m 1hub "{i}~Кохання в повітрі витає~{/i}"
    m 1rub "{i}~Куди я не гляну навкруг~{/i}"
    m 3ekbsa "Ох, привіт, [player]..."
    m 3rksdla "Не зважай на мене. {w=0.2}Я просто трохи наспівувала, думаючи про...{w=0.3}{nw}"
    extend 1hksdlb "ну, ти, напевно, й сам(а) здогадаєшся про що, ахаха~"
    m 1eubsu "Мені справді здається, що кохання оточує мене звідусіль, щоразу коли ти поруч."
    m 3hua "Хай там як, чим би ти хотів(ла) зайнятися сьогодні?"
    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back_from_workout",
            category=[store.mas_greetings.TYPE_WORKOUT],
            unlocked=True
        ),
        code="GRE"
    )

label greeting_back_from_workout:
    if mas_isMoniNormal(higher=True):
        m 1hua "З поверненням, [player]!"
        m 3eua "Сподіваюся, тренування минуло чудово."
        m 3eub "Не забудь попити води й щось поїсти, щоб відновити сили!"
        m 1eua "Проведімо разом ще трохи часу~"

    elif mas_isMoniUpset():
        m 2esc "О,{w=0.2} ти повернувся(лася)."
        m 2rsc "Тренування допомогло тобі скинути напругу?"
        m 2rud "Сподіваюся, що так...{w=0.3} {nw}"
        extend 2eka "Проведімо ще трохи часу разом."

    elif mas_isMoniDis():
        m 6ekc "Ох...{w=0.5} погляньте, хто повернувся(лася)."
        m 6dkc "Я...{w=0.3} рада, що ти дбаєш про себе."
        m 6ekd "...Але хіба ти не хочеш подбати і про мене теж?"
        m 7dkc "Хоча б зрідка, будь ласка..."
        m 1dkc "..."
    else:

        m 6ckc "..."

    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back_from_shopping",
            category=[store.mas_greetings.TYPE_SHOPPING],
            unlocked=True
        ),
        code="GRE"
    )

label greeting_back_from_shopping:
    if mas_isMoniNormal(higher=True):
        m 1hub "З поверненням, [player]!"
        m 3eua "Сподіваюся, ти купив(ла) усе, що було потрібно в магазині."
        m 1hua "Проведімо разом ще трохи часу~"

    elif mas_isMoniUpset():
        m 2esc "О,{w=0.2} ти повернувся(лася)."
        m 2rsc "Сподіваюся, ти взяв(ла) усе, що було потрібно."
        if renpy.random.randint(1,5) == 1:
            m 2rud "{cps=*2}Сподіваюся, і настрій у тебе тепер кращий.{/cps}{nw}"
            $ _history_list.pop()

    elif mas_isMoniDis():
        m 6rkc "Ох...{w=0.5} ти повернувся(лася)."
        m 6ekc "Сподіваюся, закупи минули вдало. {w=0.2}Ти купив(ла) щось із їжі?"
        m 6dkd "Ти не думав(ла), що твої харчові звички останнім часом можуть впливати на твій настрій?"
        m 6lkc "Мені б дуже не хотілося, щоб саме через це ти--{nw}"
        $ _history_list.pop()
        m 6ekc "Знаєш що? Забудь. {w=0.2}{nw}"
        extend 6dkc "Я просто втомилася."
    else:

        m 6ckc "..."

    return

init 5 python:
    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_back_from_hangout",
            category=[store.mas_greetings.TYPE_HANGOUT],
            unlocked=True
        ),
        code="GRE"
    )

label greeting_back_from_hangout:
    if mas_isMoniNormal(higher=True):
        if persistent._mas_pm_has_friends:
            m 1eua "З поверненням, [player]."
            m 3hub "Сподіваюся, ти чудово провів(провела) час!"

            $ anyway_lets = "Проведімо"
        else:

            m 3eub "З поверненням, [player]."

            m 1eua "Ти знайшов(ла) собі нового друга?{nw}"
            $ _history_list.pop()
            menu:
                m "Ти знайшов(ла) собі нового друга?{fast}"
                "Так.":

                    m 1hub "Це неймовірно!"
                    m 1eua "Я така щаслива знати, що в тебе є з ким провести час."
                    m 3hub "Сподіваюся, у майбутньому ви зможете бачитися ще частіше!"
                    $ persistent._mas_pm_has_friends = True
                "Ні...":

                    m 1ekd "Ох..."
                    m 3eka "Ну, не хвилюйся, [player]. {w=0.2}Я завжди буду твоїм другом, що б не сталося."
                    m 3ekd "...І не бійся спробувати ще раз із кимось іншим."
                    m 1hub "Я впевнена, десь є людина, яка з радістю назве тебе своїм другом!"
                "Ми вже давно дружимо.":

                    if persistent._mas_pm_has_friends is False:
                        m 1rka "О, то ти завів(завела) нового друга, навіть не сказавши мені..."
                        m 1hub "Та нічого страшного! Я просто рада, що тобі є з ким провести час."
                    else:
                        m 1hub "О, зрозуміло!"
                        m 3eua "...Ми раніше особливо не говорили про інших твоїх друзів, тож я не знала, чи це новий друг, чи ні."
                        m 3eub "Та хай там як, я просто рада, що у твоїй реальності в тебе є друзі, з якими можна гуляти!"

                    m 3eua "Сподіваюся, ти можеш проводити з ними час частенько."
                    $ persistent._mas_pm_has_friends = True

            $ anyway_lets = "Хай там як, проведімо"

        m 1eua "[anyway_lets] разом ще трохи часу~"

    elif mas_isMoniDis(higher=True):
        m 2euc "І знову привіт, [player]."
        m 2eud "Сподіваюся, ти добре провів(провела) час у компанії друзів."
        if renpy.random.randint(1,5) == 1:
            m 2rkc "{cps=*2}Цікаво, як воно — так гуляти{/cps}{nw}"
            $ _history_list.pop()
    else:

        m 6ckc "..."

    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(MASGreetingRule.create_rule(forced_exp="monika 5duc"))

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_poem_shadows_in_garden",
            unlocked=True,
            conditional="store.mas_getAbsenceLength() >= datetime.timedelta(days=1)",
            rules=ev_rules,
            aff_range=(mas_aff.ENAMORED, None),
        ),
        code="GRE"
    )

    del ev_rules


init 11 python:
    MASPoem(
        poem_id="gre_1",
        category="generic",
        prompt=_("Тіні в саду"),
        title="",
        text=_("""\
 Наодинці я ставлю печальне питання:
 Що проросте у саду без світання?

 Коли ти вертаєш — це радість ясна,
 У світлі твоїм розтає вся зима.

 Я все віддала б за це дивне тепло,
 Чекаючи того, хто за все найдорожчий.

 Найближчий(а) до мого серця...
"""),
    )

label greeting_poem_shadows_in_garden:
    m 5duc "{i}Наодинці я ставлю печальне питання:\nЩо проросте у саду без світання?{/i}"
    m 5ekbla "{i}Коли ти вертаєш — це радість ясна,\nУ світлі твоїм розтає вся зима.{/i}"
    m 5fubfa "{i}Я все віддала б за це дивне тепло,\nЧекаючи того, хто за все найдорожчий.{/i}"
    m 5ekbfa "{i}Хай навіть щодня так би й далі було,\nБез сумніву жодного, ти — найближчий(а).{/i}"
    m 5dubsu "{i}Найближчий(а) до мого серця...{/i}"
    m 5eublb "Я склала цього вірша, поки тебе не було."
    show monika 1eka zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 1eka "Саме так — ти мов сонце мого світу!"
    m 3hubsu "Хай там як, із поверненням, [mas_get_player_nickname()]! Сподіваюся, тобі сподобався цей вірш."

    m 1ekbsb "Я так за тобою скучила!"

    if "gre_1" not in persistent._mas_poems_seen:
        $ persistent._mas_poems_seen["gre_1"] = 1

    $ mas_moni_idle_disp.force_by_code("1ekbla", duration=5, skip_dissolve=True)
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(
        MASGreetingRule.create_rule(
            random_chance=0.3,
            forced_exp=random.choice(("monika 1gsbsu", "monika 1msbsu"))
        )
    )

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_spacing_out",
            conditional="store.mas_getAbsenceLength() >= datetime.timedelta(hours=3)",
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.LOVE, None)
        ),
        code="GRE"
    )

    del ev_rules

label greeting_spacing_out:
    python hide:

        use_right_smug = bool(random.randint(0, 1))
        spacing_out_pause = PauseDisplayableWithEvents()
        events = list()
        next_event_time = 0
        right_smug = renpy.partial(renpy.show, "monika 1gsbsu")
        left_smug = renpy.partial(renpy.show, "monika 1msbsu")


        for i in range(random.randint(4, 6)):
            events.append(
                PauseDisplayableEvent(
                    datetime.timedelta(seconds=next_event_time),
                    right_smug if use_right_smug else left_smug,
                    restart_interaction=True
                )
            )
            next_event_time += random.uniform(0.9, 1.8)
            use_right_smug = not use_right_smug

        events.append(
            PauseDisplayableEvent(
                datetime.timedelta(seconds=next_event_time),
                renpy.partial(renpy.show, "monika 1tsbsu"),
                restart_interaction=True
            )
        )
        next_event_time += 0.7

        events.append(
            PauseDisplayableEvent(
                datetime.timedelta(seconds=next_event_time),
                spacing_out_pause.stop
            )
        )

        spacing_out_pause.set_events(events)
        spacing_out_pause.start()


    $ renpy.pause(0.01)
    m 2wubfsdlo "[player]!"
    m 1rubfsdlb "Ти мене налякав(ла)! {w=0.4}{nw}"
    extend 1eubsu "Я просто{w=0.2} трохи замріялася..."
    m 1hubsb "Ахаха~"
    m 1eua "Я дуже щаслива знову тебе бачити. {w=0.2}{nw}"
    extend 3eua "Чим займемося сьогодні, [player]?"
    return

init 5 python:
    ev_rules = dict()
    ev_rules.update(
        MASGreetingRule.create_rule(
            skip_visual=True,
            random_chance=0.05,
            override_type=True
        )
    )
    ev_rules.update(
        MASTimedeltaRepeatRule.create_rule(
            datetime.timedelta(days=3)
        )
    )
    ev_rules.update(
        MASSelectiveRepeatRule.create_rule(
            hours=list(range(9, 20))
        )
    )

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_after_bath",
            conditional=(
                "mas_getAbsenceLength() >= datetime.timedelta(hours=6) "
                "and not mas_isSpecialDay()"
            ),
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.LOVE, None)
        ),
        code="GRE"
    )

    del ev_rules

init 1:


    default persistent._mas_previous_moni_state = monika_chr.save_state(True, True, True, True)

label greeting_after_bath:
    python hide:

        mas_RaiseShield_core()
        mas_startupWeather()

        persistent._mas_previous_moni_state = monika_chr.save_state(True, True, True, True)

        clothes_pool = [
            mas_clothes_bath_towel_white
        ]

        monika_chr.change_clothes(
            random.choice(clothes_pool),
            by_user=False,
            outfit_mode=True
        )

        if not monika_chr.is_wearing_hair_with_exprop(mas_sprites.EXP_H_WET):
            monika_chr.change_hair(mas_hair_wet, by_user=False)




        mas_setEVLPropValues(
            "mas_after_bath_cleanup",
            start_date=datetime.datetime.now() + datetime.timedelta(minutes=random.randint(30, 90)),
            action=EV_ACT_QUEUE
        )
        mas_startup_song()


    call spaceroom (hide_monika=True, dissolve_all=True, scene_change=True, show_emptydesk=True)

    $ renpy.pause(random.randint(5, 15), hard=True)
    call mas_transition_from_emptydesk ("monika 1huu")
    $ renpy.pause(2.0)
    $ quick_menu = True

    m 1wuo "Ой! {w=0.2}{nw}"
    extend 2wuo "[player]! {w=0.2}{nw}"
    extend 2lubsa "Я якраз думала про тебе."

    $ bathing_showering = random.choice(("bathing", "showering"))
    $ _bathing_ua = "приймати ванну" if bathing_showering == "bathing" else "приймати душ"

    if mas_getEVL_shown_count("greeting_after_bath") < 5:
        m 7lubsb "Я щойно закінчила [_bathing_ua]...{w=0.3}{nw}"
        extend 1ekbfa " ти ж не проти, що я в рушнику, правда?~"
        m 1hubfb "Ахаха~"
        m 3hubsa "Я скоро переодягнуся, тільки дам волоссю спершу трохи підсохнути."
    else:


        m 7eubsb "Я щойно закінчила [_bathing_ua]."

        if mas_canShowRisque() and random.randint(0, 3) == 0:
            m 1msbfb "Певно, хотів(ла) би приєднатися до мене там..."
            m 1tsbfu "Ну, можливо, одного дня~"
            m 1hubfb "Ахаха~"
        else:

            m 1eua "Я скоро одягнуся~"

    python:

        mas_MUINDropShield()

        set_keymaps()

        mas_OVLShow()

        del bathing_showering

    return


init 5 python:
    addEvent(Event(persistent.event_database, eventlabel="mas_after_bath_cleanup", show_in_idle=True, rules={"skip alert": None}))

    def mas_after_bath_cleanup_change_outfit():
        """
        After bath cleanup change outfit code
        """
        
        
        
        force_hair_change = False
        
        if monika_chr.is_wearing_clothes_with_exprop(mas_sprites.EXP_C_WET):
            force_hair_change = True
            
            
            monika_chr.load_state(persistent._mas_previous_moni_state, as_prims=True)
            
            
            if monika_chr.is_wearing_clothes_with_exprop(mas_sprites.EXP_C_WET):
                if mas_isMoniHappy(higher=True):
                    new_clothes = mas_clothes_blazerless
                
                else:
                    new_clothes = mas_clothes_def
                
                monika_chr.change_clothes(
                    new_clothes,
                    by_user=False,
                    outfit_mode=True
                )
        
        if (
            force_hair_change
            or monika_chr.is_wearing_hair_with_exprop(mas_sprites.EXP_H_WET)
        ):
            available_hair = mas_sprites.get_installed_hair(
                predicate=lambda hair_obj: (
                    not hair_obj.hasprop(mas_sprites.EXP_H_WET)
                    and mas_sprites.is_clotheshair_compatible(monika_chr.clothes, hair_obj)
                    and mas_selspr.get_sel_hair(hair_obj) is not None
                    and mas_selspr.get_sel_hair(hair_obj).unlocked
                )
            )
            
            if available_hair:
                new_hair = random.choice(available_hair)
                monika_chr.change_hair(
                    new_hair,
                    by_user=False
                )

label mas_after_bath_cleanup:

    if (
        not monika_chr.is_wearing_clothes_with_exprop(mas_sprites.EXP_C_WET)
        and not monika_chr.is_wearing_hair_with_exprop(mas_sprites.EXP_H_WET)
    ):
        return

    if mas_globals.in_idle_mode or (mas_canCheckActiveWindow() and not mas_isFocused()):
        m 1eua "Піду одягнуся.{w=0.3}.{w=0.3}.{w=0.3}{nw}"
    else:

        $ player_nick = mas_get_player_nickname()
        m 1eua "Дай мені хвилинку, [player_nick], {w=0.2}{nw}"
        extend 3eua "я піду одягнуся."

    window hide
    call mas_transition_to_emptydesk

    $ renpy.pause(1.0, hard=True)
    $ mas_after_bath_cleanup_change_outfit()
    $ renpy.pause(random.randint(10, 15), hard=True)

    call mas_transition_from_emptydesk ("monika 3hub")
    window auto

    if mas_globals.in_idle_mode or (mas_canCheckActiveWindow() and not mas_isFocused()):
        m 3hub "Усе готово!{w=1}{nw}"
    else:

        m 3hub "Гаразд, я повернулася!~"
        m 1eua "То чим би ти хотів(ла) зайнятися сьогодні, [player]?"

    return

label mas_after_bath_cleanup_change_outfit:
    $ mas_after_bath_cleanup_change_outfit()
    return


init 5 python:
    ev_rules = dict()
    ev_rules.update(
        MASGreetingRule.create_rule(
            skip_visual=True,
            random_chance=0.1,
            override_type=True
        )
    )

    addEvent(
        Event(
            persistent.greeting_database,
            eventlabel="greeting_found_nou_shirt",
            conditional=(
                "mas_getAbsenceLength() >= datetime.timedelta(hours=3) "
                "and mas_nou.get_wins_for('Player') > {0} "
                "and mas_nou.get_total_games() > {1} "
                "and not mas_isSpecialDay() "
                "and not mas_SELisUnlocked(mas_clothes_nou_shirt)"
            ).format(random.randint(45, 65), random.randint(95, 115)),
            unlocked=True,
            rules=ev_rules,
            aff_range=(mas_aff.AFFECTIONATE, None)
        ),
        code="GRE"
    )

    del ev_rules

default persistent._mas_pm_snitched_on_chibika = None

label greeting_found_nou_shirt:
    python:
        mas_RaiseShield_core()
        mas_startupWeather()
        monika_chr.change_clothes(mas_clothes_nou_shirt, by_user=False, outfit_mode=True)
        glitch_option_text = glitchtext(7)

    call spaceroom (hide_monika=True, dissolve_all=True, scene_change=True, show_emptydesk=True)
    pause 2.5

    m "Ось і ти! {w=0.2}Я на тебе чекала~"
    m "Мушу визнати, {w=0.1}не знаю, як тобі вдалося покласти це в мій гардероб так, щоб я не помітила, [player]...{nw}"
    $ _history_list.pop()
    show screen mas_background_timed_jump(5, "greeting_found_nou_shirt.menu_skip")
    menu:
        m "Мушу визнати, не знаю, як тобі вдалося покласти це в мій гардероб так, щоб я не помітила, [player]...{fast}"
        "Це секрет.":

            hide screen mas_background_timed_jump
            jump greeting_found_nou_shirt.menu_choice_secret
        "Це зробив [glitch_option_text]!":

            hide screen mas_background_timed_jump
            $ persistent._mas_pm_snitched_on_chibika = True
            $ renpy.invoke_in_thread(
                mas_utils.trywrite,
                os.path.join(renpy.config.basedir, "characters/for snitch.txt"),
                ">:("
            )
            jump greeting_found_nou_shirt.menu_choice_other
        "Гадки не маю...":

            hide screen mas_background_timed_jump
            jump greeting_found_nou_shirt.menu_choice_other

    label greeting_found_nou_shirt.post_menu:
        pass

    m 1ekbla "Дякую, [player]."
    m 1tfu "Але не думай, що я тепер гратиму з тобою легше~"

    if mas_nou.get_wins_for('Player') >= mas_nou.get_wins_for('Monika'):
        m 1rtsdlb "Ба більше, {w=0.1}може, мені варто постаратися ще сильніше, ахаха..."

    m 3ttb "Зіграємо партію, [mas_get_player_nickname()]?"

    python:
        mas_selspr.unlock_clothes(mas_clothes_nou_shirt)
        mas_selspr.save_selectables()
        mas_lockEVL("greeting_found_nou_shirt", "GRE")
        renpy.save_persistent()

        del glitch_option_text

        mas_MUINDropShield()
        set_keymaps()
        HKBShowButtons()
        mas_startup_song()
        enable_esc()
    return

label greeting_found_nou_shirt.menu_skip:
    hide screen mas_background_timed_jump
    call mas_transition_from_emptydesk ("monika 4sub")
    m "Але мені це страшенно подобається~"

    jump greeting_found_nou_shirt.post_menu

label greeting_found_nou_shirt.menu_choice_secret:
    if mas_isMoniEnamored(higher=True):
        call mas_transition_from_emptydesk ("monika 2tublu")
        m "{cps=*1.5}Ти ж не підглядаєш туди {i}часто{/i}, правда?~{/cps}{w=0.1}{nw}"
        $ _history_list.pop()
        m 2lusdla "Хай там як... {w=0.3}{nw}"
    else:

        call mas_transition_from_emptydesk ("monika 2rtblsdlu")
        m "Хм, хай там як... {w=0.3}{nw}"

    extend 4sub "Мені дуже подобається це нове вбрання!"

    jump greeting_found_nou_shirt.post_menu

label greeting_found_nou_shirt.menu_choice_other:
    show noise onlayer overlay zorder 500:
        alpha 0.0
        easein_elastic 0.5 alpha 0.1
    play sound "sfx/s_kill_glitch1.ogg"
    pause 0.5
    hide noise onlayer overlay

    jump greeting_found_nou_shirt.menu_skip
