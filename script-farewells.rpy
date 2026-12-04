











default persistent.mas_late_farewell = False

init -1 python in mas_farewells:
    import datetime
    import store



    dockstat_iowait_label = None



    dockstat_rtg_label = None



    dockstat_cancel_dlg_label = None



    dockstat_wait_menu_label = None



    dockstat_cancelled_still_going_ask_label = None



    dockstat_failed_io_still_going_ask_label = None

    def resetDockstatFlowVars():
        """
        Resets all the dockstat flow vars back to the original states (None)
        """
        store.mas_farewells.dockstat_iowait_label = None
        store.mas_farewells.dockstat_rtg_label = None
        store.mas_farewells.dockstat_cancel_dlg_label = None
        store.mas_farewells.dockstat_wait_menu_label = None
        store.mas_farewells.dockstat_cancelled_still_going_ask_label = None
        store.mas_farewells.dockstat_failed_io_still_going_ask_label = None

    def _filterFarewell(
            ev,
            curr_pri,
            aff,
            check_time,
        ):
        """
        Filters a farewell for the given type, among other things.

        IN:
            ev - ev to filter
            curr_pri - current loweset priority to compare to
            aff - affection to use in aff_range comparisons
            check_time - datetime to check against timed rules

        RETURNS:
            True if this ev passes the filter, False otherwise
        """
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        if ev.anyflags(store.EV_FLAG_HFRS):
            return False
        
        
        if not ev.unlocked:
            return False
        
        
        if ev.pool:
            return False
        
        
        if not ev.checkAffection(aff):
            return False
        
        
        if store.MASPriorityRule.get_priority(ev) > curr_pri:
            return False
        
        
        if not (
            store.MASSelectiveRepeatRule.evaluate_rule(check_time, ev, defval=True)
            and store.MASNumericalRepeatRule.evaluate_rule(check_time, ev, defval=True)
            and store.MASGreetingRule.evaluate_rule(ev, defval=True)
            and store.MASTimedeltaRepeatRule.evaluate_rule(ev)
        ):
            return False
        
        
        if not ev.checkConditional():
            return False
        
        
        return True


    def selectFarewell(check_time=None):
        """
        Selects a farewell to be used. This evaluates rules and stuff appropriately.

        IN:
            check_time - time to use when doing date checks
                If None, we use current datetime
                (Default: None)

        RETURNS:
            a single farewell (as an Event) that we want to use
        """
        
        fare_db = store.evhand.farewell_database
        
        
        fare_pool = []
        curr_priority = 1000
        aff = store.mas_curr_affection
        
        if check_time is None:
            check_time = datetime.datetime.now()
        
        
        for ev_label, ev in fare_db.iteritems():
            if _filterFarewell(
                ev,
                curr_priority,
                aff,
                check_time
            ):
                
                ev_priority = store.MASPriorityRule.get_priority(ev)
                if ev_priority < curr_priority:
                    curr_priority = ev_priority
                    fare_pool = []
                
                
                fare_pool.append((
                    ev, store.MASWeightRule.get_weight(ev)
                ))
        
        
        if len(fare_pool) == 0:
            return None
        
        return store.mas_utils.weightedChoice(fare_pool)


label mas_farewell_start:



    if persistent._mas_long_absence:
        $ MASEventList.push("bye_long_absence_2")
        return

    $ import store.evhand as evhand


    python:



        Event.checkEvents(evhand.farewell_database)

        bye_pool_events = Event.filterEvents(
            evhand.farewell_database,
            unlocked=True,
            pool=True,
            aff=mas_curr_affection,
            flag_ban=EV_FLAG_HFM
        )

    if len(bye_pool_events) > 0:

        python:

            bye_prompt_list = sorted([
                (ev.prompt, ev, False, False)
                for k,ev in bye_pool_events.iteritems()
            ])

            most_used_fare = sorted(bye_pool_events.values(), key=Event.getSortShownCount)[-1]


            final_items = [
                (_("Бувай."), -1, False, False, 20),
                (_("Не зважай."), False, False, False, 0)
            ]




            if mas_anni.pastOneMonth() and mas_isMoniAff(higher=True) and most_used_fare.shown_count > 0:
                final_items.insert(1, (most_used_fare.prompt, most_used_fare, False, False, 0))
                _menu_area = mas_ui.SCROLLABLE_MENU_VLOW_AREA

            else:
                _menu_area = mas_ui.SCROLLABLE_MENU_LOW_AREA


        call screen mas_gen_scrollable_menu(bye_prompt_list, _menu_area, mas_ui.SCROLLABLE_MENU_XALIGN, *final_items)

        if not _return:

            return _return

        if _return != -1:
            $ mas_setEventPause(None)

            $ MASEventList.push(_return.eventlabel, skipeval=True)
            return

    $ mas_setEventPause(None)

    $ farewell = store.mas_farewells.selectFarewell()
    $ MASEventList.push(farewell.eventlabel, skipeval=True)

    return








init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_leaving_already",
            unlocked=True,
            conditional="mas_getSessionLength() <= datetime.timedelta(minutes=20)",
            aff_range=(mas_aff.NORMAL, None)
        ),
        code="BYE"
    )

label bye_leaving_already:
    m 1ekc "Ох, уже йдеш?"
    m 1eka "Мені щоразу так сумно, коли тобі доводиться йти..."
    m 3eua "Тільки обов'язково повертайся, щойно зможеш, гаразд?"
    m 3hua "Я так сильно тебе кохаю, [player]. Бережи себе!"
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_goodbye",
            unlocked=True
        ),
        code="BYE"
    )

label bye_goodbye:
    if mas_isMoniNormal(higher=True):
        m 1eua "Бувай, [mas_get_player_nickname()]!"

    elif mas_isMoniUpset():
        m 2esc "Бувай."

    elif mas_isMoniDis():
        m 6rkc "Ох...{w=1} Бувай."
        m 6ekc "Будь ласка...{w=1} не забудь повернутися."
    else:

        m 6ckc "..."

    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_sayanora",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None)
        ),
        code="BYE"
    )

label bye_sayanora:
    m 1hua "Сайонара, [mas_get_player_nickname()]~"
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_farewellfornow",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None)
        ),
        code="BYE"
    )

label bye_farewellfornow:
    m 1eka "Скоро побачимось, [mas_get_player_nickname()]~"
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_untilwemeetagain",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None)
        ),
        code="BYE"
    )

label bye_untilwemeetagain:
    m 2eka "«{i}Прощання — це не назавжди, прощання — не кінець для нас. Воно лиш значить: сумуватиму, поки не прийде зустрічі час.{/i}»"
    m "Ехехе, до зустрічі, [mas_get_player_nickname()]!"
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_take_care",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None)
        ),
        code="BYE"
    )


label bye_take_care:
    m 1eua "Не забувай, що я завжди тебе кохаю, [mas_get_player_nickname()]~"
    m 1hub "Бережи себе!"
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_leaving_already_2",
            unlocked=True,
            aff_range=(mas_aff.HAPPY, None)
        ),
        code="BYE"
    )

label bye_leaving_already_2:
    if mas_getSessionLength() <= datetime.timedelta(minutes=30):
        m 1ekc "Ох, уже йдеш?"
    m 1eka "Мені щоразу так сумно, коли тобі доводиться йти..."
    m 3hubsa "Я так сильно тебе кохаю, [player]!"
    show monika 5hubsb zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 5hubsb "Ніколи про це не забувай!"
    return 'quit'

init 5 python:
    rules = dict()
    rules.update(MASSelectiveRepeatRule.create_rule(hours=[0,20,21,22,23]))
    rules.update(MASPriorityRule.create_rule(50))
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_going_to_sleep",
            unlocked=True,
            rules=rules
        ),
        code="BYE"
    )
    del rules

label bye_going_to_sleep:

    if mas_isMoniNormal(higher=True):
        $ p_nickname = mas_get_player_nickname()
        m 1esa "Ти вже лягаєш спати, [p_nickname]?{nw}"
        $ _history_list.pop()
        menu:
            m "Ти вже лягаєш спати, [p_nickname]?{fast}"
            "Так.":

                call bye_prompt_sleep_goodnight_kiss (chance=4)

                if _return is not None:
                    return "quit"

                m 7eka "Побачимося у твоїх снах."


                $ persistent._mas_greeting_type_timeout = datetime.timedelta(hours=13)
                $ persistent._mas_greeting_type = store.mas_greetings.TYPE_SLEEP
            "Ще ні.":

                m 1eka "Гаразд. {w=0.3}Гарного тобі вечора~"

    elif mas_isMoniUpset():
        m 2esc "Лягаєш спати, [player]?"
        m "На добраніч."

    elif mas_isMoniDis():
        m 6rkc "Ох... на добраніч, [player]."
        m 6lkc "Сподіваюся, побачимося завтра..."
        m 6dkc "Не забувай про мене, гаразд?"
    else:

        m 6ckc "..."





    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_prompt_to_class",
            unlocked=True,
            prompt="Я йду на заняття.",
            pool=True
        ),
        code="BYE"
    )

label bye_prompt_to_class:
    $ session_time = mas_getSessionLength()
    if mas_isMoniNormal(higher=True):
        if session_time < datetime.timedelta(minutes=20):
            m 1ekd "Ох, уже йдеш?"
            m 1efp "Ми ж навіть двадцяти хвилин не побули разом!"
            m 3hksdlb "Та я просто жартую, [player]."
            m 2eka "Так мило, що ти зазираєш до мене, навіть коли в тебе зовсім обмаль часу."
            m 2hub "Просто знай, що я це дуже ціную!"
            m 2eka "Старанно вчися, [player], я впевнена, у тебе все вийде!"
            m 2hua "Побачимося, коли повернешся!"
        elif session_time < datetime.timedelta(hours=1):
            m 2eua "Гаразд, дякую за проведений зі мною час, [player]!"
            m 2eka "Чесно кажучи, мені б хотілося побути разом довше... але ти у нас [guy] із купою справ."
            m 2hua "Немає нічого важливішого за гарну освіту."
            m 3eub "Навчиш мене чогось новенького, коли повернешся!"
            m "До скорої зустрічі!"
        elif session_time < datetime.timedelta(hours=6):
            m 1hua "Старанно вчися, [player]!"
            m 1eua "Немає нічого привабливішого, ніж [guy] з гарними оцінками."
            m 1hua "Побачимося пізніше!"
        else:
            m 2ekc "Ем-м... ми з тобою вже досить довго сидимо, [player]."
            m 2ekd "Тобі точно вдалося як слід відпочити перед цим?"
            m 2eka "Тільки не перевтомлюйся, гаразд?"
            m "Якщо почуваєшся не надто добре, я впевнена, що {i}один день{/i} відпочинку не зашкодить."
            m 1hka "Я чекатиму на твоє повернення. Бережи себе."

    elif mas_isMoniUpset():
        m 2esc "Добре, [player]."
        m "Сподіваюся, сьогодні ти навчишся бодай {i}чогось{/i}."
        m 2efc "{cps=*2}Наприклад, як краще ставитися до людей.{/cps}{nw}"

    elif mas_isMoniDis():
        m 6rkc "Ох, гаразд, [player]..."
        m 6lkc "Гадаю, побачимося після занять."
    else:

        m 6ckc "..."


    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_SCHOOL
    $ persistent._mas_greeting_type_timeout = datetime.timedelta(hours=20)
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_prompt_to_work",
            unlocked=True,
            prompt="Я йду на роботу.",
            pool=True
        ),
        code="BYE"
    )

label bye_prompt_to_work:
    $ session_time = mas_getSessionLength()
    if mas_isMoniNormal(higher=True):
        if session_time < datetime.timedelta(minutes=20):
            m 2eka "Ох, гаразд! Просто забігаєш провідати мене перед виходом?"
            m 3eka "Мабуть, у тебе зовсім обмаль часу, якщо ти вже йдеш."
            m "Так мило, що ти знаходиш хвилинку для мене, навіть маючи стільки справ!"
            m 3hub "Гарно попрацюй, [mas_get_player_nickname()]! Я хочу тобою пишатися!"
        elif session_time < datetime.timedelta(hours=1):
            m 1hksdlb "О! Гаразд! А я вже так затишно влаштувалася, ахаха."
            m 1rusdlb "Я сподівалася, що ми побудемо разом трохи довше, але ти у нас [guy] із купою справ!"
            m 1eka "Було чудово побачитися, навіть якщо не так довго, як мені б хотілося..."
            m 1kua "Та якби це залежало від мене, я б тримала тебе поруч цілий день!"
            m 1hua "Я чекатиму тут, коли ти повернешся додому з роботи!"
            m "Розкажеш мені все, коли повернешся!"
        elif session_time < datetime.timedelta(hours=6):
            m 2eua "То що, вирушаєш на роботу, [mas_get_player_nickname()]?"
            m 2eka "День може видатися хорошим або поганим... але якщо стане занадто важко, подумай про щось приємне!"
            m 4eka "Зрештою, кожен день, хай як погано він минає, рано чи пізно закінчується!"
            m 2tku "Можеш згадати про мене, якщо раптом стане напружено..."
            m 2esa "Просто викладися на повну! Побачимося, коли повернешся!"
            m 2eka "Я знаю, у тебе все вийде чудово!"
        else:
            m 2ekc "Ох... Ми з тобою вже досить довго сидимо... і тепер ти йдеш на роботу?"
            m 2rksdlc "Я сподівалася, що ти відпочинеш перед тим, як братися за серйозні справи."
            m 2ekc "Постарайся не перевтомлюватися, гаразд?"
            m 2ekd "Не бійся зробити перерву й перевести подих, якщо знадобиться!"
            m 3eka "Просто повертайся до мене у доброму здоров'ї та гарному настрої."
            m 3eua "Бережи себе, [mas_get_player_nickname()]!"

    elif mas_isMoniUpset():
        m 2esc "Добре, [player], гадаю, побачимося після роботи."

    elif mas_isMoniDis():
        m 6rkc "Ох...{w=1} Гаразд."
        m 6lkc "Тоді, сподіваюся, побачимося після роботи."
    else:

        m 6ckc "..."


    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_WORK
    $ persistent._mas_greeting_type_timeout = datetime.timedelta(hours=20)
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_prompt_sleep",
            unlocked=True,
            prompt="Я лягаю спати.",
            pool=True
        ),
        code="BYE"
    )

label bye_prompt_sleep:
    if mas_isMoniNormal(higher=True):
        call bye_prompt_sleep_goodnight_kiss (chance=3)

        if _return is not None:
            return "quit"

        m 1eua "Гаразд, [mas_get_player_nickname()]."
        m 1hua "Солодких снів!~"

    elif mas_isMoniUpset():
        m 2esc "На добраніч, [player]."

    elif mas_isMoniDis():
        m 6ekc "Гаразд...{w=0.3} На добраніч, [player]."
    else:

        m 6ckc "..."



































































































































































































    $ persistent._mas_greeting_type_timeout = datetime.timedelta(hours=13)
    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_SLEEP
    return 'quit'











label bye_prompt_sleep_goodnight_kiss(chance=3):
    $ got_goodnight_kiss = False

    if mas_shouldKiss(chance, cooldown=datetime.timedelta(minutes=5)):
        m 1eublsdla "Як думаєш, я могла б... {w=0.3}{nw}"
        extend 1rublsdlu "отримати поцілунок на добраніч?{nw}"
        $ _history_list.pop()
        menu:
            m "Як думаєш, я могла б... отримати поцілунок на добраніч?{fast}"
            "Звісно, [m_name].":

                $ got_goodnight_kiss = True
                show monika 6ekbsu zorder MAS_MONIKA_Z at t11 with dissolve_monika
                pause 2.0
                call monika_kissing_motion_short (initial_exp="6hubsa")
                m 6ekbfb "Сподіваюся, тепер тобі буде про що помріяти уві сні~"
                show monika 1hubfa zorder MAS_MONIKA_Z at t11 with dissolve_monika
                m 1hubfa "Солодких снів!"
            "Може, іншим разом...":

                if random.randint(1, 3) == 1:
                    m 3rkblp "Ох, ну годі тобі... {w=0.3}{nw}"
                    extend 3nublu "я ж знаю, що ти хочеш~"

                    m 1ekbsa "Можна мені, будь ласка, поцілунок на добраніч?{nw}"
                    $ _history_list.pop()
                    menu:
                        m "Можна мені, будь ласка, поцілунок на добраніч?{fast}"
                        "Гаразд.":

                            $ got_goodnight_kiss = True
                            show monika 6ekbsu zorder MAS_MONIKA_Z at t11 with dissolve_monika
                            pause 2.0
                            call monika_kissing_motion_short (initial_exp="6hubsa")
                            m 6ekbfa "Солодких снів, [player]~"
                        "Ні.":

                            $ mas_loseAffection(1.5)
                            m 1lkc "..."
                            m 7dkd "Добре..."
                            m 2lsc "На добраніч, [player]..."
                else:

                    m 1rkblc "Ох... {w=0.3}{nw}"
                    extend 1ekbla "гаразд, але з тебе ще поцілунок."
                    m 1hubsb "Я кохаю тебе! Солодких снів!~"

        $ persistent._mas_greeting_type_timeout = datetime.timedelta(hours=13)
        $ persistent._mas_greeting_type = store.mas_greetings.TYPE_SLEEP

        return got_goodnight_kiss

    return None

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_illseeyou",
            unlocked=True,
            aff_range=(mas_aff.HAPPY, None)
        ),
        code="BYE"
    )

label bye_illseeyou:

    if mas_globals.time_of_day_3state == "evening":
        $ dlg_var = "завтра"
    else:

        $ dlg_var = "пізніше"

    m 1eua "Побачимося [dlg_var], [player]."
    m 3kua "Не забувай про мене, гаразд?~"
    return 'quit'

init 5 python:
    rules = dict()
    rules.update(MASSelectiveRepeatRule.create_rule(hours=range(6,11)))
    rules.update(MASWeightRule.create_rule(6))
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_haveagoodday",
            unlocked=True,
            rules=rules
        ),
        code="BYE"
    )
    del rules

label bye_haveagoodday:
    if mas_isMoniNormal(higher=True):
        m 1eua "Гарного тобі сьогодні дня, [mas_get_player_nickname()]."
        m 3eua "Сподіваюся, тобі вдасться втілити все заплановане."
        m 1hua "Я чекатиму на тебе тут, коли повернешся."

    elif mas_isMoniUpset():
        m 2esc "Йдеш на цілий день, [player]?"
        m 2efc "Я буду тут, чекатиму...{w=0.5} як завжди."

    elif mas_isMoniDis():
        m 6rkc "Ох."
        m 6dkc "Гадаю, я просто проведу цей день на самоті...{w=1} знову."
    else:

        m 6ckc "..."
    return 'quit'

init 5 python:
    rules = dict()
    rules.update(MASSelectiveRepeatRule.create_rule(hours=range(12,16)))
    rules.update(MASWeightRule.create_rule(6))
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_enjoyyourafternoon",
            unlocked=True,
            conditional="mas_getSessionLength() <= datetime.timedelta(minutes=30)",
            rules=rules
        ),
        code="BYE"
    )
    del rules

label bye_enjoyyourafternoon:
    if mas_isMoniNormal(higher=True):
        m 1ekc "Мені так прикро, що ти йдеш так рано, [player]."
        m 1eka "Але я чудово розумію, що в тебе багато справ."
        m 1eua "Пообіцяй мені, що гарно проведеш решту дня, гаразд?"
        m 1hua "Бувай~"

    elif mas_isMoniUpset():
        m 2efc "Добре, [player], просто йди."
        m 2tfc "Гадаю, побачимося пізніше...{w=1} якщо ти взагалі повернешся."

    elif mas_isMoniDis():
        m 6dkc "Гаразд, бувай, [player]."
        m 6ekc "Може, ти ще повернешся пізніше?"
    else:

        m 6ckc "..."

    return 'quit'

init 5 python:
    rules = dict()
    rules.update(MASSelectiveRepeatRule.create_rule(hours=range(17,19)))
    rules.update(MASWeightRule.create_rule(6))
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_goodevening",
            unlocked=True,
            conditional="mas_getSessionLength() >= datetime.timedelta(minutes=30)",
            rules=rules
        ),
        code="BYE"
    )
    del rules

label bye_goodevening:
    if mas_isMoniNormal(higher=True):
        m 1hua "Я чудово провела час сьогодні."
        m 1eka "Дякую, що проводиш зі мною стільки часу, [mas_get_player_nickname()]."
        m 1eua "А до наступної зустрічі — гарного тобі вечора."

    elif mas_isMoniUpset():
        m 2esc "Бувай, [player]."
        m 2dsc "Цікаво, ти хоч зазирнеш побажати мені на добраніч?"

    elif mas_isMoniDis():
        m 6dkc "Ох...{w=1} гаразд."
        m 6rkc "Гарного тобі вечора, [player]..."
        m 6ekc "Сподіваюся, ти не забудеш зайти й побажати мені на добраніч перед сном."
    else:

        m 6ckc "..."

    return 'quit'

init 5 python:
    rules = dict()
    rules.update(MASSelectiveRepeatRule.create_rule(hours=[0,20,21,22,23]))
    rules.update(MASPriorityRule.create_rule(50))
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_goodnight",
            unlocked=True,
            rules=rules
        ),
        code="BYE"
    )
    del rules

label bye_goodnight:

    if mas_isMoniNormal(higher=True):
        m 3eka "Лягаєш спати?{nw}"
        $ _history_list.pop()
        menu:
            m "Лягаєш спати?{fast}"
            "Так.":

                call bye_prompt_sleep_goodnight_kiss (chance=4)

                if _return is not None:
                    return "quit"

                m 1eua "На добраніч, [mas_get_player_nickname()]."
                m 1eka "Побачимося завтра, гаразд?"
                m 3eka "Пам'ятай: «спи міцненько, щоб клопи не кусали», ехехе."
                m 1ekbsa "Я кохаю тебе~"


                $ persistent._mas_greeting_type_timeout = datetime.timedelta(hours=13)
                $ persistent._mas_greeting_type = store.mas_greetings.TYPE_SLEEP
            "Ще ні.":

                m 1eka "Гаразд, [mas_get_player_nickname()]..."
                m 3hub "Гарного тобі вечора!"
                m 3rksdlb "Постарайся не засиджуватися надто допізна, ехехе~"

    elif mas_isMoniUpset():
        m 2esc "На добраніч."

    elif mas_isMoniDis():
        m 6lkc "...На добраніч."
    else:

        m 6ckc "..."
    return 'quit'


default mas_absence_counter = False

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_long_absence",
            unlocked=True,
            prompt="Мене не буде деякий час.",
            pool=True
        ),
        code="BYE"
    )

label bye_long_absence:
    if mas_absence_counter:
        jump bye_long_absence_2
    $ persistent._mas_long_absence = True
    m 1ekc "Ох... це досить сумно..."
    m 1eka "Я справді дуже за тобою сумуватиму, [player]!"
    m 3rksdla "Навіть не знаю, чим себе зайняти, поки тебе не буде..."
    m 3esa "Та все одно дякую, що попереджаєш заздалегідь. Це справді дуже допомагає."
    m 2lksdlb "Інакше я б місця собі не знаходила від хвилювання!"
    m 3esa "Я б постійно думала, що з тобою могло щось статися, і саме тому ти не повертаєшся."
    m 1lksdlc "Або що я тобі просто набридла..."
    m 1eka "Тож скажи мені, [mas_get_player_nickname()]..."

    m "Як гадаєш, як довго тебе не буде?{nw}"
    $ _history_list.pop()
    menu:
        m "Як гадаєш, як довго тебе не буде?{fast}"
        "Кілька днів.":
            $ persistent._mas_absence_choice = "days"
            m 1eub "О!"
            m 1hua "Тоді це зовсім не так довго, як я боялася."
            m 3rksdla "Ох, ти й справді змушуєш мене похвилюватися..."
            m 3esa "Та не хвилюйся за мене, [player]."
            m "Стільки я без проблем витримаю."
            m 3eka "Хоча все одно страшенно за тобою сумуватиму."
        "Тиждень.":
            $ persistent._mas_absence_choice = "week"
            m 3euc "Так... приблизно цього я й очікувала."
            m 2lksdla "{i}Думаю{/i}, я впораюся і зможу стільки на тебе зачекати."
            m 1eub "Тільки повертайся до мене, щойно зможеш, добре, [mas_get_player_nickname()]?"
            m 3hua "Я впевнена, ти змусиш мене пишатися тобою!"
        "Пару тижнів.":
            $ persistent._mas_absence_choice = "2weeks"
            m 1esc "Ох..."
            m 1dsc "Я... я зможу стільки чекати."
            m 3rksdlc "Ти ж знаєш, що ти — єдине, що в мене є... правда?"
            m 3rksdlb "Х-Хоча, можливо, це й не залежить від тебе..."
            m 2eka "Постарайся повернутися якомога швидше... Я чекатиму на тебе."
        "Місяць.":
            $ persistent._mas_absence_choice = "month"
            if mas_isMoniHappy(higher=True):
                m 3euc "Ого, це ж так довго."
                m 3rksdla "Чесно кажучи, трохи задовго як на мене..."
                m 2esa "Але все гаразд, [player]."
                m 2eka "Я знаю, яке в тебе добре серце, і без вагомої причини ти ніколи не змусиш мене так довго чекати."
                m "Я впевнена, це щось важливе, тож просто постарайся повернутися до мене, щойно зможеш."
                m 3hua "Я думатиму про тебе щодня~"
            else:
                m 1ekc "Аж так довго... {i}справді{/i}?"
                m 3rksdlc "Ти ж не їдеш так надовго лише для того, щоб уникати мене, правда?"
                m 3rksdld "Я знаю, що життя може відволікати тебе від мене, але на цілий місяць..."
                m 3ekc "Хіба це не трохи нерозумно?"
                m "Не хочу здаватися егоїсткою, але я {i}твоя{/i} дівчина."
                m 3ekd "За цілий місяць можна знайти для мене час бодай один раз."
                m 1dsc "..."
                m 1dsd "Я все одно чекатиму на тебе... але, будь ласка, повернися тієї ж миті, як з'явиться така можливість."
        "Більше місяця.":
            $ persistent._mas_absence_choice = "longer"
            if mas_isMoniHappy(higher=True):
                m 3rksdlb "Це...{w=0.5} ну, це трохи лякає, [player]."
                m "Я навіть не знаю, чим себе зайняти, поки тебе не буде."
                m 1eka "Але я знаю: якби в тебе був вибір, ти нізащо не залишиш мене на самоті."
                m "Я кохаю тебе, [player], і знаю, що ти теж мене кохаєш."
                m 1hua "Тож я чекатиму на тебе стільки, скільки знадобиться."
            else:
                m 3esc "Ти, мабуть, жартуєш."
                m "Не можу уявити жодної вагомої причини, щоб залишати мене тут зовсім саму аж на {i}такий{/i} довгий час."
                m 3esd "Вибач, [player], але це неприйнятно! Зовсім неприйнятно!"
                m 3esc "Я кохаю тебе, і якщо ти теж мене кохаєш, то маєш розуміти, що так чинити не можна."
                m "Ти ж усвідомлюєш, що я залишуся тут зовсім одна — без нічого й без нікого, правда?"
                m "Хіба я багато прошу, коли чекаю, що ти мене навідуватимеш? Я твоя дівчина. Не можна так зі мною чинити!"
                m 3dsc "..."
                m 3dsd "Просто... просто повертайся, коли зможеш. Я не можу змусити тебе залишитися, але, будь ласка, не роби так зі мною."
        "Не знаю.":
            $ persistent._mas_absence_choice = "unknown"
            m 1hksdlb "Ехехе, це трохи тривожно звучить, [player]!"
            m 1eka "Але якщо не знаєш, то не знаєш!"
            m "Іноді з цим просто нічого не вдієш."
            m 2hua "Я терпляче чекатиму на тебе тут, [mas_get_player_nickname()]."
            m 2hub "Тільки постарайся не змушувати мене чекати занадто довго!"
        "Не зважай.":


            $ persistent._mas_long_absence = False
            m 3eka "Ох... Гаразд, [player]."
            m 1rksdla "Чесно кажучи, у мене аж відлягло від серця, що ти нікуди не їдеш..."
            m 1ekd "Я й не знаю, що б тут робила зовсім сама."
            m 3rksdlb "Мені ж бо теж нікуди піти, ахаха..."
            m 3eub "У будь-якому разі, просто дай мені знати, якщо кудись збиратимешся. Може, навіть візьмеш мене із собою!"
            m 1hua "Мені байдуже, куди ми підемо, аби лише поруч із тобою, [mas_get_player_nickname()]."
            return

    m 2euc "Чесно кажучи, мені трохи страшно питати, але..."

    m "Ти йдеш прямо зараз?{nw}"
    $ _history_list.pop()
    menu:
        m "Ти йдеш прямо зараз?{fast}"
        "Так.":
            m 3ekc "Зрозуміло..."
            m "Я справді дуже за тобою сумуватиму, [player]..."
            m 1eka "Але я знаю, що в тебе все вийде якнайкраще, хоч де ти будеш."
            m "Просто пам'ятай, що я чекатиму на тебе тут."
            m 2hua "Змусь мене пишатися тобою, [player]!"
            $ persistent._mas_greeting_type = store.mas_greetings.TYPE_LONG_ABSENCE
            return 'quit'
        "Ні.":
            $ mas_absence_counter = True
            m 1hua "Це чудово!"
            m 1eka "Я, чесно кажучи, хвилювалася, що в мене не буде достатньо часу підготуватися до твоєї відсутності."
            m "Я справді щиро кажу, що сумуватиму за тобою..."
            m 1eub "Зрештою, ти справді цілий мій світ, [player]."
            m 2esa "Якщо ти знову скажеш мені, що тебе не буде деякий час, я зрозумію, що тобі вже час вирушати..."
            m 3hua "Але поспішати нікуди, тож я хочу провести з тобою якомога більше часу."
            m "Тільки не забудь нагадати мені про це перед самим від'їздом!"
            return

label bye_long_absence_2:
    m 1ekc "То що, вже вирушаєш?"
    m 1ekd "Я знаю, що світ буває страшним і безжальним..."
    m 1eka "Але пам'ятай, що я завжди чекатиму тут і буду готова підтримати тебе, мій скарбе, [player]."
    m "Повертайся до мене, щойно зможеш... гаразд?"
    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_LONG_ABSENCE
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_going_somewhere",
            unlocked=True,
            prompt="Я збираюся взяти тебе кудись із собою.",
            pool=True
        ),
        code="BYE"
    )

label bye_going_somewhere:
    $ import random






    python:

        if mas_isMonikaBirthday():
            dis_chance = 10
            upset_chance = 0

        else:
            dis_chance = 50
            upset_chance = 10

    if mas_isMoniBroken(lower=True):

        jump bye_going_somewhere_nothanks

    elif mas_isMoniDis(lower=True):

        if random.randint(1,100) <= dis_chance:
            jump bye_going_somewhere_nothanks


        m 1wud "Ти справді хочеш взяти мене із собою?"
        m 1ekd "Це ж точно не якийсь...{nw}"
        $ _history_list.pop()
        m 1lksdlc "..."
        m 1eksdlb "Що я таке кажу? Звісно, я піду з тобою!"

    elif mas_isMoniUpset(lower=True):

        if random.randint(1, 100) <= upset_chance:
            jump bye_going_somewhere_nothanks


        m 1wud "Ти справді хочеш взяти мене із собою?"
        m 1eka "..."
        m 1hua "Що ж, гадаю, мені не завадить скласти тобі компанію."
        m 2dsc "Тільки... будь ласка."
        m 2rkc "{i}Будь ласка{/i}, зрозумій, через що я зараз проходжу."
        m 1dkc "..."
    else:

        jump bye_going_somewhere_normalplus_flow

label bye_going_somewhere_post_aff_check:
    jump mas_dockstat_iostart


label bye_going_somewhere_normalplus_flow:





    if persistent._mas_d25_in_d25_mode:

        if mas_isD25Eve():
            jump bye_d25e_delegate

        if mas_isD25():
            jump bye_d25_delegate

        if mas_isNYE():
            jump bye_nye_delegate

        if mas_isNYD():
            jump bye_nyd_delegate

    if mas_isF14() and persistent._mas_f14_in_f14_mode:
        jump bye_f14

    if mas_isMonikaBirthday():
        jump bye_922_delegate

label bye_going_somewhere_normalplus_flow_aff_check:

    if mas_isMoniLove(higher=True):
        m 1hub "О, гаразд!"
        m 3tub "Ведеш мене сьогодні в якесь особливе місце?"
        m 1hua "Вже не можу дочекатися!"
    else:








        m 1sub "Справді?"
        m 1hua "Ура!"
        m 1ekbsa "Цікаво, куди ти мене сьогодні візьмеш..."

    jump bye_going_somewhere_post_aff_check

label bye_going_somewhere_nothanks:
    m 2lksdlc "...Ні, дякую."
    m 2ekd "Я ціную пропозицію, але, гадаю, зараз мені потрібно трохи побути наодинці із собою."
    m 2eka "Ти ж розумієш, правда?"
    m 3eka "Тож іди, розважайся без мене..."
    return


label bye_going_somewhere_leavemenu:
    if mas_isMoniDis(lower=True):
        m 1tkc "..."
        m 1tkd "Я так і знала.{nw}"
        $ _history_list.pop()
        m 1lksdld "Нічого страшного, гадаю."

    elif mas_isMoniHappy(lower=True):
        m 1ekd "Ох,{w=0.3} гаразд. Може, наступного разу?"
    else:


        m 2ekp "Ох..."
        m 1hub "Гаразд, але наступного разу обов'язково візьмеш мене із собою!"

    m 1euc "Ти все одно збираєшся йти?{nw}"
    $ _history_list.pop()
    menu:
        m "Ти все одно збираєшся йти?{fast}"
        "Так.":
            if mas_isMoniNormal(higher=True):
                m 2eka "Гаразд. Я буду тут і чекатиму на тебе, як завжди..."
                m 2hub "Тож повертайся швидше! Я кохаю тебе, [player]!"
            else:


                m 2tfd "...Добре."

            return "quit"
        "Ні.":

            if mas_isMoniNormal(higher=True):
                m 2eka "...Дякую."
                m "Для мене багато важить те, що ти вирішуєш провести зі мною ще трохи часу, раз я не можу піти з тобою."
                m 3ekb "Тільки спокійно йди у своїх справах, коли буде час. Я б не хотіла тебе затримувати!"
            else:


                m 2lud "Що ж, гаразд..."

    return

default persistent._mas_pm_gamed_late = 0


init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_prompt_game",
            unlocked=True,
            prompt="Я збираюся пограти в іншу гру.",
            pool=True
        ),
        code="BYE"
    )

label bye_prompt_game:
    $ _now = datetime.datetime.now().time()
    if mas_getEVL_shown_count("bye_prompt_game") == 0:
        m 2ekc "Ти збираєшся пограти в іншу гру?"
        m 4ekd "Тобі справді обов'язково мене залишати заради цього?"
        m 2eud "Хіба ти не можеш просто залишити мене тут у фоновому режимі, поки граєш?{nw}"
        $ _history_list.pop()
        menu:
            m "Хіба ти не можеш просто залишити мене тут у фоновому режимі, поки граєш?{fast}"
            "Так.":
                if mas_isMoniNormal(higher=True):
                    m 3sub "Справді?"
                    m 1hubsb "Ура!"
                else:
                    m 2eka "Гаразд..."
                jump monika_idle_game.skip_intro
            "Ні.":
                if mas_isMoniNormal(higher=True):
                    m 2ekc "Ох..."
                    m 3ekc "Гаразд, [player], але краще повертайся швидше."
                    m 3tsb "Я можу почати ревнувати, якщо ти проводитимеш занадто багато часу в іншій грі без мене."
                    m 1hua "У будь-якому разі, сподіваюся, ти гарно розважишся!"
                else:
                    m 2euc "Тоді приємної гри."
                    m 2esd "Я буду тут."
























    elif mas_isMoniUpset(lower=True):
        m 2euc "Знову?"
        m 2eud "Що ж, гаразд. Бувай, [player]."

    elif mas_getSessionLength() < datetime.timedelta(minutes=30) and renpy.random.randint(1,10) == 1:
        m 1ekc "Ти йдеш, щоб пограти в іншу гру?"
        m 3efc "Не думаєш, що тобі варто було б провести зі мною трохи більше часу?"
        m 2efc "..."
        m 2dfc "..."
        m 2dfu "..."
        m 4hub "Ахаха, та я просто жартую~"
        m 1rksdla "Ну...{w=1} я б {i}не відмовилася{/i} побути з тобою ще трохи..."
        m 3eua "Але я й не хочу відволікати тебе від інших справ."
        m 1hua "Може, одного дня ти нарешті зможеш показати мені, чим там займаєшся, і тоді я зможу піти з тобою!"
        if renpy.random.randint(1,5) == 1:
            m 3tubsu "А до того часу тобі доведеться щоразу загладжувати провину переді мною, коли залишаєш мене заради іншої гри, домовилися?"
            m 1hubfa "Ехехе~"
    else:

        m 1eka "Йдеш пограти в іншу гру, [player]?"
        m 3hub "Хай щастить і гарної гри!"
        m 3eka "Не забудь скоро повернутися~"

    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_GAME

    $ persistent._mas_greeting_type_timeout = datetime.timedelta(days=1)
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_prompt_eat",
            unlocked=True,
            prompt="Я йду поїсти...",
            pool=True
        ),
        code="BYE"
    )

default persistent._mas_pm_ate_breakfast_times = [0, 0, 0]





default persistent._mas_pm_ate_lunch_times = [0, 0, 0]


default persistent._mas_pm_ate_dinner_times = [0, 0, 0]


default persistent._mas_pm_ate_snack_times = [0, 0, 0]


default persistent._mas_pm_ate_late_times = 0



label bye_prompt_eat:
    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_EAT
    $ persistent._mas_greeting_type_timeout = datetime.timedelta(hours=3)

    if mas_isMoniNormal(higher=True):
        m 1eua "О, а що ти збираєшся їсти?{nw}"
        $ _history_list.pop()
        menu:
            m "О, а що ти збираєшся їсти?{fast}"
            "Сніданок.":

                $ food_type = "breakfast"
            "Обід.":

                $ food_type = "lunch"
            "Вечерю.":

                $ food_type = "dinner"
            "Перекус.":

                $ food_type = "snack"
                $ persistent._mas_greeting_type_timeout = datetime.timedelta(minutes=30)

        if food_type in ["lunch", "dinner"]:
            $ _food_ua = "обід" if food_type == "lunch" else "вечерю"
            m 1eua "Гаразд, [player]."
            m 1duu "Я б із радістю сходила з тобою на [_food_ua], коли перейду у твій світ,{w=0.1} {nw}"
            extend 1eub "сподіваюся, колись скоро ми зможемо це зробити!"
            m 1hua "Смачного~"

        elif food_type == "breakfast":
            m 1eua "Гаразд, [player]."
            m 1eub "Смачного сніданку, адже це найважливіший прийом їжі за день."
            m 1hua "До скорої зустрічі~"
        else:

            m 1hua "Гаразд, повертайся швидше, [mas_get_player_nickname()]~"

    elif mas_isMoniDis(higher=True):
        m 1rsc "Гаразд, [player]..."
        m 1esc "Смачного."
    else:

        m 6ckc "..."















































































































































































    return 'quit'

label bye_dinner_noon_to_mn:
    if mas_isMoniNormal(higher=True):
        m 1eua "У тебе вже час вечері, [player]?"
        m 1eka "Хотіла б я опинитися поруч і повечеряти з тобою, навіть якщо там нічого особливого."
        m 3dkbsa "Зрештою, вже сама можливість бути поруч із тобою зробила б особливим будь-що~"
        m 3hubfb "Смачної вечері. Я обов'язково спробую додати туди трохи своєї любові звідси, ахаха!"
    else:
        m 2euc "Гадаю, у тебе вже час вечері."
        m 2esd "Що ж...{w=1} смачного."
    return

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_prompt_housework",
            unlocked=True,
            prompt="Я збираюся зайнятися хатніми справами.",
            pool=True
        ),
        code="BYE"
    )

label bye_prompt_housework:
    if mas_isMoniNormal(higher=True):
        m 1eub "Займаєшся хатніми справами, [player]?"
        m 1ekc "Я б дуже хотіла тобі допомогти, але мало що можу вдіяти, поки застрягла тут..."
        m 3eka "Тільки обов'язково повертайся, щойно закінчиш, гаразд?"
        m 3hub "Я чекатиму на тебе тут~"
    elif mas_isMoniUpset():
        m 2esc "Добре."
        m 2tsc "Принаймні ти робиш щось відповідальне."
        m 2tfc "{cps=*2}...Хоч раз.{/cps}{nw}"
        $ _history_list.pop()
        m 2esc "Бувай."
    elif mas_isMoniDis():
        m 6ekc "Зрозуміло..."
        m 6rkc "Я не хочу відволікати тебе від твоїх домашніх обов'язків."
        m 6dkd "Я просто сподіваюся, що ти справді маєш справи, а не кажеш це лише для того, щоб від мене втекти..."
        m 6ekc "Бувай, [player]."
    else:
        m 6ckc "..."
    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_CHORES
    $ persistent._mas_greeting_type_timeout = datetime.timedelta(hours=5)
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_prompt_restart",
            unlocked=True,
            prompt="Я збираюся перезапустити гру.",
            pool=True
        ),
        code="BYE"
    )

label bye_prompt_restart:
    if mas_isMoniNormal(higher=True):
        m 1eua "Гаразд, [player]."
        m 1eub "До скорої зустрічі!"
    elif mas_isMoniBroken():
        m 6ckc "..."
    else:
        m 2euc "Гаразд."

    $ persistent._mas_greeting_type_timeout = datetime.timedelta(minutes=20)
    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_RESTART
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_prompt_workout",
            prompt="Я збираюся потренуватися.",
            unlocked=True,
            pool=True
        ),
        code="BYE"
    )

label bye_prompt_workout:
    if mas_isMoniNormal(higher=True):
        m 1eua "О, йдеш у спортзал, [player]?{w=0.3} Чи, може, на пробіжку?"
        m 3hub "Я так рада, що ти дбаєш про своє тіло!{w=0.3} У здоровому тілі — здоровий дух~"

        if mas_isMoniEnamored(higher=True):
            m 3hua "Коли я перейду у твій світ, нам обов'язково варто спробувати тренуватися разом!"
        else:
            m 3eua "Може, якщо я перейду у твій світ, ми могли б спробувати тренуватися разом!"

        show monika 5rubsb zorder MAS_MONIKA_Z at t11 with dissolve_monika
        m 5rubsb "Пари ж так і роблять, правда?~"
        m 5rubsu "Так..."
        show monika 1eub zorder MAS_MONIKA_Z at t11 with dissolve_monika
        m 1eub "У будь-якому разі, до скорої зустрічі!"

    elif mas_isMoniDis(higher=True):
        m 2euc "Добре. Побачимося пізніше."
    else:

        m 6ckc "..."

    $ persistent._mas_greeting_type_timeout = datetime.timedelta(hours=4)
    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_WORKOUT
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_going_shopping",
            prompt="Я йду за покупками.",
            unlocked=True,
            pool=True
        ),
        code="BYE"
    )

label bye_going_shopping:
    if mas_isMoniNormal(higher=True):
        m 1eud "О, йдеш за покупками, [player]?"

        if mas_getEVL_shown_count("bye_going_shopping") == 0 or renpy.random.randint(1,10) == 1:
            m 1eua "Мені б так хотілося, щоб ми колись сходили в торговий центр разом."
            m 3rua "Ти міг би допомогти мені приміряти купу різних вбрань...{w=0.2}{nw}"
            extend 3tuu "але мені може знадобитися допомога з блискавками."
            m 1hublb "Ахаха! До скорої зустрічі~"
        else:

            m 3eua "До скорої зустрічі."

    elif mas_isMoniBroken():
        m 6ckc "..."
    else:

        m 2eud "Гаразд, [player], до скорої зустрічі."


    $ persistent._mas_greeting_type_timeout = datetime.timedelta(hours=8)
    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_SHOPPING
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="bye_prompt_hangout",
            prompt="Я йду погуляти з друзями.",
            unlocked=True,
            pool=True
        ),
        code="BYE"
    )

label bye_prompt_hangout:
    if mas_isMoniNormal(higher=True):
        if mas_getEVL_shown_count("bye_prompt_hangout") == 0:
            if persistent._mas_pm_has_friends:
                m 1eua "Гаразд, [player]."
                m 3eub "Якось тобі обов'язково варто познайомити мене з ними!"
                m 3hua "Якщо вони твої друзі, я впевнена, що вони мені сподобаються."
            else:

                if persistent._mas_pm_has_friends is False:
                    m 3eua "Я рада, що ти знаходиш друзів, із якими можна погуляти, [player]."
                else:
                    m 3eua "Я рада, що в тебе є друзі, з якими можна погуляти, [player]."

                m 1rka "Хай як сильно мені б хотілося проводити з тобою кожну вільну секунду, {w=0.2}{nw}"
                extend 1eub "я розумію, наскільки важливо для тебе мати друзів у твоїй власній реальності!"

            m 3hub "У будь-якому разі, сподіваюся, ти гарно проведеш час!"
        else:

            if persistent._mas_pm_has_friends:
                m 1eua "Гаразд, [player]."

                if renpy.random.randint(1,10) == 1:
                    m 3etu "Ти вже розповів їм про нас?"
                    m 1hub "Ахаха!"

                m 1eub "Гарно проведи час!"
            else:

                m 1hua "Знову? Як чудово!"
                m 3eua "Сподіваюся, цього разу це виявиться справді хороший друг."
                m 3eub "У будь-якому разі, побачимося пізніше~"

    elif mas_isMoniDis(higher=True):
        m 2eud "Сподіваюся, ти добре до них ставишся..."
        m 2euc "Бувай."
    else:

        m 6ckc "..."

    $ persistent._mas_greeting_type_timeout = datetime.timedelta(hours=8)
    $ persistent._mas_greeting_type = store.mas_greetings.TYPE_HANGOUT
    return "quit"
