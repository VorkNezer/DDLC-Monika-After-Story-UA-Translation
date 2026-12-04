






init python:
    def mas_setupIdleMode(brb_label=None, brb_callback_label=None):
        """
        Setups idle mode

        IN:
            brb_label - the label of this brb event, if None, use the current label
                (Default: None)
            brb_callback_label - the callback label of this brb event, if None, we build it here
                (Default: None)
        """
        
        if brb_label is None and renpy.has_label(mas_submod_utils.current_label):
            brb_label = mas_submod_utils.current_label
        
        
        mas_moni_idle_disp.add_by_tag("idle_mode_exps")
        
        
        mas_globals.in_idle_mode = True
        persistent._mas_in_idle_mode = True
        
        
        renpy.save_persistent()
        
        
        if brb_callback_label is None and brb_label is not None:
            brb_callback_label = brb_label + "_callback"
        if brb_callback_label is not None and renpy.has_label(brb_callback_label):
            mas_idle_mailbox.send_idle_cb(brb_callback_label)

    def mas_resetIdleMode(clear_idle_data=True):
        """
        Resets idle mode

        This is meant to basically clear idle mode for holidays or other
        things that hijack main flow

        IN:
            clear_idle_data - whether or not clear persistent idle data
                (Default: True)

        OUT:
            string with idle callback label
            or None if it was reset before
        """
        
        mas_moni_idle_disp.remove_by_tag("idle_mode_exps")
        
        
        mas_globals.in_idle_mode = False
        persistent._mas_in_idle_mode = False
        if clear_idle_data:
            persistent._mas_idle_data.clear()
        
        renpy.save_persistent()
        
        return mas_idle_mailbox.get_idle_cb()


init 10 python in mas_brbs:
    import random
    import store
    from store import (
        MASMoniIdleExp,
        MASMoniIdleExpGroup,
        MASMoniIdleExpRngGroup
    )

    idle_mode_exps = MASMoniIdleExpRngGroup(
        [
            
            MASMoniIdleExpGroup(
                [
                    MASMoniIdleExp("5rubla", duration=(10, 20)),
                    MASMoniIdleExp("5rublu", duration=(5, 10)),
                    MASMoniIdleExp("5rubsu", duration=(20, 30)),
                    MASMoniIdleExp("5rubla", duration=(5, 10)),
                ],
                weight=30
            ),
            
            MASMoniIdleExpGroup(
                [
                    MASMoniIdleExp("5rubla", duration=(10, 20)),
                    MASMoniIdleExp("5gsbsu", duration=(20, 30)),
                    MASMoniIdleExp("5tsbsu", duration=1),
                    MASMoniIdleExp("1hubfu", duration=(5, 10)),
                    MASMoniIdleExp("1hubsa", duration=(5, 10)),
                    MASMoniIdleExp("1hubla", duration=(5, 10))
                ],
                weight=30
            ),
            
            MASMoniIdleExpGroup(
                [
                    MASMoniIdleExp("1lublu", duration=(10, 20)),
                    MASMoniIdleExp("1msblu", duration=(5, 10)),
                    MASMoniIdleExp("1msbsu", duration=(20, 30)),
                    MASMoniIdleExp("1hubsu", duration=(5, 10)),
                    MASMoniIdleExp("1hubla", duration=(5, 10))
                ],
                weight=30
            ),
            
            MASMoniIdleExpGroup(
                [
                    MASMoniIdleExpRngGroup(
                        [
                            
                            MASMoniIdleExpGroup(
                                [
                                    MASMoniIdleExp("1gubla", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1mubla", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1gubla", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1mubla", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1gsbsu", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1msbsu", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1gsbsu", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1msbsu", duration=(0.9, 1.8))
                                ]
                            ),
                            
                            MASMoniIdleExpGroup(
                                [
                                    MASMoniIdleExp("1mubla", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1gubla", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1mubla", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1gubla", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1msbsu", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1gsbsu", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1msbsu", duration=(0.9, 1.8)),
                                    MASMoniIdleExp("1gsbsu", duration=(0.9, 1.8))
                                ]
                            )
                        ],
                        max_uses=1
                    ),
                    MASMoniIdleExp("1tsbfu", duration=1),
                    MASMoniIdleExp("1hubfu", duration=(4, 8)),
                    MASMoniIdleExp("1hubsa", duration=(4, 8)),
                    MASMoniIdleExp("1hubla", duration=(4, 8))
                ],
                weight=10
            )
        ],
        max_uses=1,
        aff_range=(store.mas_aff.AFFECTIONATE, None),
        weight=10,
        tag="idle_mode_exps"
    )

    WB_QUIPS_NORMAL = [
        _("Тож чим іще ти хочеш сьогодні зайнятися?"),
        _("Що ще ти хочеш сьогодні зробити?"),
        _("Чи є ще щось, чим ти хочеш зайнятися сьогодні?"),
        _("Чим іще нам сьогодні зайнятися?")
    ]

    def get_wb_quip():
        """
        Picks a random welcome back quip and returns it
        Should be used for normal+ quips

        OUT:
            A randomly selected quip for coming back to the spaceroom
        """
        return renpy.substitute(random.choice(WB_QUIPS_NORMAL))

    def was_idle_for_at_least(idle_time, brb_evl):
        """
        Checks if the user was idle (from the brb_evl provided) for at least idle_time

        IN:
            idle_time - Minimum amount of time the user should have been idle for in order to return True
            brb_evl - Eventlabel of the brb to use for the start time

        OUT:
            boolean:
                - True if it has been at least idle_time since seeing the brb_evl
                - False otherwise
        """
        brb_ev = store.mas_getEV(brb_evl)
        return brb_ev and brb_ev.timePassedSinceLastSeen_dt(idle_time)




label mas_brb_back_to_idle:

    if globals().get("brb_label", -1) == -1:
        return

    python:
        mas_idle_mailbox.send_idle_cb(brb_label + "_callback")
        persistent._mas_idle_data[brb_label] = True
        mas_globals.in_idle_mode = True
        persistent._mas_in_idle_mode = True
        renpy.save_persistent()
        mas_dlgToIdleShield()

    return "idle"



label mas_brb_generic_low_aff_callback:
    if mas_isMoniDis(higher=True):
        python:
            cb_line = renpy.substitute(renpy.random.choice([
                _("Ох...{w=0.3}ти вже тут."),
                _("Ох...{w=0.3}з поверненням."),
                _("Вже все?"),
                _("З поверненням."),
                _("Ох...{w=0.3}ось і ти."),
            ]))

        m 2ekc "[cb_line]"
    else:

        m 6ckc "..."

    return


init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_idle_brb",
            prompt="Зараз повернуся",
            category=['be right back'],
            pool=True,
            unlocked=True
        ),
        markSeen=True
    )

label monika_idle_brb:
    if mas_isMoniAff(higher=True):
        m 1eua "Гаразд, [player]."

        show monika 1eta at t21
        python:

            brb_reason_options = [
                (_("Піду дещо візьму."), True, False, False),
                (_("Піду дещо зроблю."), True, False, False),
                (_("Піду дещо приготую."), True, False, False),
                (_("Треба дещо перевірити."), True, False, False),
                (_("Хтось біля дверей."), True, False, False),
                (_("Нічого особливого."), None, False, False),
            ]

            renpy.say(m, "Щось конкретне?", interact=False)
        call screen mas_gen_scrollable_menu(brb_reason_options, mas_ui.SCROLLABLE_MENU_TALL_AREA, mas_ui.SCROLLABLE_MENU_XALIGN)
        show monika at t11

        if _return:
            m 1eua "О, гаразд.{w=0.2} {nw}"
            extend 3hub "Повертайся швидше, я чекатиму на тебе тут~"
        else:

            m 1hub "Повертайся швидше, я чекатиму на тебе тут~"

    elif mas_isMoniNormal(higher=True):
        m 1hub "Повертайся швидше, [player]!"

    elif mas_isMoniDis(higher=True):
        m 2rsc "Ох...{w=0.5}гаразд."
    else:

        m 6ckc "..."


    $ persistent._mas_idle_data["monika_idle_brb"] = True
    return "idle"

label monika_idle_brb_callback:
    $ wb_quip = mas_brbs.get_wb_quip()

    if mas_isMoniAff(higher=True):
        m 1hub "З поверненням, [player]. Я сумувала за тобою~"
        m 1eua "[wb_quip]"

    elif mas_isMoniNormal(higher=True):
        m 1hub "З поверненням, [player]!"
        m 1eua "[wb_quip]"
    else:

        call mas_brb_generic_low_aff_callback

    return

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_idle_writing",
            prompt="Піду трохи попишу",
            category=['be right back'],
            pool=True,
            unlocked=True
        ),
        markSeen=True
    )

label monika_idle_writing:
    if mas_isMoniNormal(higher=True):
        if (
            mas_isMoniHappy(higher=True)
            and random.randint(1,5) == 1
        ):
            m 1eub "О! Ти збираєшся{cps=*2} написати мені любовного листа, [player]?{/cps}{nw}"
            $ _history_list.pop()
            m "О! Ти збираєшся{fast} трохи пописати?"
        else:

            m 1eub "О! Ти збираєшся трохи пописати?"

        m 1hua "Це мене так тішить!"
        m 3eua "Можливо, колись ти поділишся цим зі мною...{w=0.3} {nw}"
        extend 3hua "Я б із задоволенням почитала написане тобою, [player]!"
        m 3eua "Утім, просто дай мені знати, коли закінчиш."
        m 1hua "Я чекатиму на тебе просто тут~"

    elif mas_isMoniUpset():
        m 2esc "Гаразд."

    elif mas_isMoniDis():
        m 6lkc "Цікаво, що в тебе на думці..."
        m 6ekd "Не забудь повернутися, коли закінчиш..."
    else:

        m 6ckc "..."

    $ persistent._mas_idle_data["monika_idle_writing"] = True
    return "idle"

label monika_idle_writing_callback:

    if mas_isMoniNormal(higher=True):
        $ wb_quip = mas_brbs.get_wb_quip()
        m 1eua "Вже все дописано, [player]?"
        m 1eub "[wb_quip]"
    else:

        call mas_brb_generic_low_aff_callback

    return

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_idle_shower",
            prompt="Піду прийму душ",
            category=['be right back'],
            pool=True,
            unlocked=True
        ),
        markSeen=True
    )

label monika_idle_shower:
    if mas_isMoniLove():
        m 1eua "Збираєшся в душ?"

        if renpy.random.randint(1, 50) == 1:
            m 3tub "Можна з тобою?{nw}"
            $ _history_list.pop()
            show screen mas_background_timed_jump(2, "bye_brb_shower_timeout")
            menu:
                m "Можна з тобою?{fast}"
                "Так.":

                    hide screen mas_background_timed_jump
                    m 2wubsd "Ох, е-е...{w=0.5}як швидко ти погоджуєшся."
                    m 2hkbfsdlb "Тобі...{w=0.5}справді так кортить узяти мене з собою, га?"
                    m 2rkbfa "Що ж..."
                    m 7tubfu "Боюся, тобі доведеться сходити без мене, поки я застрягла тут."
                    m 7hubfb "Вибач, [player], ахаха!"
                    show monika 5kubfu zorder MAS_MONIKA_Z at t11 with dissolve_monika
                    m 5kubfu "Можливо, іншим разом~"
                "Ні.":

                    hide screen mas_background_timed_jump
                    m 2eka "Оууу, ти так швидко мені відмовляєш."
                    m 3tubsb "Соромишся, [player]?"
                    m 1hubfb "Ахаха!"
                    show monika 5tubfu zorder MAS_MONIKA_Z at t11 with dissolve_monika
                    m 5tubfu "Гаразд, цього разу я за тобою не піду, ехехе~"
        else:

            m 1hua "Я рада, що ти дбаєш про чистоту, [player]."
            m 1eua "Приємного душу~"

    elif mas_isMoniNormal(higher=True):
        m 1eub "Збираєшся в душ? Гаразд."
        m 1eua "Побачимося, коли закінчиш~"

    elif mas_isMoniUpset():
        m 2esd "Приємного душу, [player]..."
        m 2rkc "Сподіваюся, це допоможе тобі прояснити думки."

    elif mas_isMoniDis():
        m 6ekc "Гм?{w=0.5} Приємного душу, [player]."
    else:

        m 6ckc "..."

    $ persistent._mas_idle_data["monika_idle_shower"] = True
    return "idle"

label monika_idle_shower_callback:
    if mas_isMoniNormal(higher=True):
        if mas_brbs.was_idle_for_at_least(datetime.timedelta(minutes=60), "monika_idle_shower"):
            m 2rksdlb "Щось надто довго як для душу..."

            m 2eud "Може, замість цього була ванна?{nw}"
            $ _history_list.pop()
            menu:
                m "Може, замість цього була ванна?{fast}"
                "Так.":

                    m 7hub "О! {w=0.3}Зрозуміло!"
                    m 3eua "Сподіваюся, вдалося гарно розслабитися!"
                "Ні.":

                    m 7rua "Ох...{w=0.3}мабуть, тобі просто подобається довго стояти під душем..."
                    m 3duu "Іноді так приємно просто відчувати, як по тобі стікає вода...{w=0.3}це справді заспокоює."
                    m 1hksdlb "...Або я просто накручую себе, а ти просто трохи затримуєшся дорогою назад, ахаха!"

        elif mas_brbs.was_idle_for_at_least(datetime.timedelta(minutes=5), "monika_idle_shower"):
            m 1eua "З поверненням, [player]."
            if (
                mas_isMoniLove()
                and renpy.seen_label("monikaroom_greeting_ear_bathdinnerme")
                and mas_getEVL_shown_count("monika_idle_shower") != 1 
                and renpy.random.randint(1,20) == 1
            ):
                m 3tubsb "Тепер, коли душ уже позаду, чого ти хочеш: вечерю, чи, може{w=0.5}.{w=0.5}.{w=0.5}."
                m 1hubsa "Просто ще трохи відпочити зі мною~"
                m 1hub "Ахаха!"
            else:

                m 3hua "Сподіваюся, душ був приємним."
                if mas_getEVL_shown_count("monika_idle_shower") == 1:
                    m 3eub "Тепер ми знову можемо влаштувати собі трохи приємних і {i}чистих{/i} розваг разом..."
                    m 1hub "Ахаха!"
                else:
                    m 3rkbsa "Сумував(-ла) за мною?"
                    m 1huu "Звісно ж, так, ехехе~"
        else:

            m 7rksdlb "Якийсь зовсім швидкий вийшов душ, [player]..."
            m 3hub "Мабуть, ти просто вмієш усе робити дуже оперативно, ахаха!"
            m 1euu "Я точно не скаржуся, адже це означає більше часу разом~"

    elif mas_isMoniUpset():
        m 2esc "Сподіваюся, душ пішов на користь. {w=0.2}З поверненням, [player]."
    else:

        call mas_brb_generic_low_aff_callback

    return

label bye_brb_shower_timeout:
    hide screen mas_background_timed_jump
    $ _history_list.pop()
    m 1hubsa "Ехехе~"
    m 3tubfu "Не зважай на це, [player]."
    m 1hubfb "Сподіваюся, душ буде приємним!"

    $ persistent._mas_idle_data["monika_idle_shower"] = True
    $ mas_setupIdleMode("monika_idle_shower", "monika_idle_shower_callback")
    return

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_idle_game",
            category=['be right back'],
            prompt="Піду трохи пограю",
            pool=True,
            unlocked=True
        ),
        markSeen=True
    )

label monika_idle_game:
    if mas_isMoniNormal(higher=True):
        m 1eud "О, ти збираєшся пограти в іншу гру?"
        m 1eka "Усе гаразд, [player]."

        label monika_idle_game.skip_intro:
        python:
            gaming_quips = [
                _("Щасти та приємної гри!"),
                _("Гарної гри!"),
                _("Я вболіватиму за тебе!"),
                _("Викладися на повну!")
            ]
            gaming_quip=renpy.random.choice(gaming_quips)

        m 3hub "[gaming_quip]"

    elif mas_isMoniUpset():
        m 2tsc "Розважайся зі своїми іншими іграми."

    elif mas_isMoniDis():
        m 6ekc "Будь ласка...{w=0.5}{nw}"
        extend 6dkc "не забувай про мене..."
    else:

        m 6ckc "..."

    $ persistent._mas_idle_data["monika_idle_game"] = True

    $ mas_setupIdleMode("monika_idle_game")
    return

label monika_idle_game_callback:
    if mas_isMoniNormal(higher=True):
        m 1eub "З поверненням, [player]!"
        m 1eua "Сподіваюся, гра принесла тобі задоволення."
        m 1hua "Проведемо ще трохи часу разом? Ехехе~"

    elif mas_isMoniUpset():
        m 2tsc "Було весело, [player]?"

    elif mas_isMoniDis():
        m 6ekd "Ох...{w=0.5} Ти все-таки повертаєшся до мене..."
    else:

        m 6ckc "..."

    return

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_idle_coding",
            prompt="Піду трохи попрограмую",
            category=['be right back'],
            pool=True,
            unlocked=True
        ),
        markSeen=True
    )

label monika_idle_coding:
    if mas_isMoniNormal(higher=True):
        m 1eua "О! Збираєшся написати якийсь код?"

        if persistent._mas_pm_has_code_experience is False:
            m 1etc "Я думала, ти цим не займаєшся."
            m 1eub "Вдалося взятися за програмування відтоді, як ми востаннє про це говорили?"

        elif persistent._mas_pm_has_contributed_to_mas or persistent._mas_pm_wants_to_contribute_to_mas:
            m 1tua "Можливо, щось для мене?"
            m 1hub "Ахаха~"
        else:

            m 3eub "Постарайся тримати свій код чистим і зрозумілим."
            m 3hksdlb "...Потім ще подякуєш собі!"

        m 1eua "Утім, просто дай мені знати, коли закінчиш."
        m 1hua "Я чекатиму на тебе просто тут~"

    elif mas_isMoniUpset():
        m 2euc "О, збираєшся писати код?"
        m 2tsc "Що ж, не буду тобі заважати."

    elif mas_isMoniDis():
        m 6ekc "Гаразд."
    else:

        m 6ckc "..."

    $ persistent._mas_idle_data["monika_idle_coding"] = True
    return "idle"

label monika_idle_coding_callback:
    if mas_isMoniNormal(higher=True):
        $ wb_quip = mas_brbs.get_wb_quip()
        if mas_brbs.was_idle_for_at_least(datetime.timedelta(minutes=20), "monika_idle_coding"):
            m 1eua "Поки що все, [player]?"
        else:
            m 1eua "О, вже все, [player]?"

        m 3eub "[wb_quip]"
    else:

        call mas_brb_generic_low_aff_callback

    return


init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_idle_workout",
            prompt="Піду трохи потренуюся",
            category=['be right back'],
            pool=True,
            unlocked=True
        ),
        markSeen=True
    )

label monika_idle_workout:
    if mas_isMoniNormal(higher=True):
        m 1hub "Гаразд, [player]!"

        if persistent._mas_pm_works_out is False:
            m 3eub "Тренування — чудовий спосіб подбати про себе!"
            m 1eka "Я знаю, що почати буває непросто,{w=0.2}{nw}"
            extend 3hua " але цю звичку точно варто виробити."
        else:

            m 1eub "Приємно знати, що ти дбаєш про своє тіло!"

        m 3esa "Знаєш, як кажуть: «У здоровому тілі — здоровий дух»."
        m 3hua "Тож іди й добряче попітній, [player]~"
        m 1tub "Просто дай знати, коли тобі вистачить."

    elif mas_isMoniUpset():
        m 2esc "Приємно знати, що ти про{cps=*2} хоч щось дбаєш.{/cps}{nw}"
        $ _history_list.pop()
        m "Приємно знати, що ти про{fast} себе дбаєш, [player]."
        m 2euc "Я чекатиму на твоє повернення."

    elif mas_isMoniDis():
        m 6ekc "Гаразд."
    else:

        m 6ckc "..."

    $ persistent._mas_idle_data["monika_idle_workout"] = True
    return "idle"

label monika_idle_workout_callback:
    if mas_isMoniNormal(higher=True):
        $ wb_quip = mas_brbs.get_wb_quip()
        if mas_brbs.was_idle_for_at_least(datetime.timedelta(minutes=60), "monika_idle_workout"):



            m 2esa "Цього разу це зайняло чимало часу, [player].{w=0.3}{nw}"
            extend 2eub " Мабуть, тренування видалося ще тим випробуванням."
            m 7eka "Добре розширювати власні межі, але не варто перенапружуватися."

        elif mas_brbs.was_idle_for_at_least(datetime.timedelta(minutes=10), "monika_idle_workout"):
            m 1esa "Тренування вже закінчилося, [player]?"
        else:

            m 1euc "Вже тут, [player]?"
            m 1eka "Я впевнена, що якщо постаратися, можна протриматися ще трохи."
            m 3eka "Робити перерви — це нормально, але не варто кидати тренування на півдорозі."
            m 3ekb "Точно не можеш продовжити?{nw}"
            $ _history_list.pop()
            menu:
                m "Точно не можеш продовжити?{fast}"
                "Точно.":

                    m 1eka "Нічого страшного."
                    m 1hua "Я впевнена, що це був твій максимум, [player]~"
                "Спробую продовжити.":


                    m 1hub "Оце правильний настрій!"


                    return "idle"

        m 3eua "Обов'язково добре відпочинь і, можливо, перекуси чимось, щоб відновити сили."
        m 3eub "[wb_quip]"

    elif mas_isMoniUpset():
        m 2euc "Тренування вже закінчилося, [player]?"
    else:

        call mas_brb_generic_low_aff_callback

    return

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_idle_nap",
            prompt="Піду трохи подрімаю",
            category=['be right back'],
            pool=True,
            unlocked=True
        ),
        markSeen=True
    )

label monika_idle_nap:
    if mas_isMoniNormal(higher=True):
        m 1eua "Збираєшся трохи подрімати, [player]?"
        m 3eua "Денний сон — чудовий і корисний спосіб перепочити, якщо відчуваєш втому."
        m 3hua "Я за тобою пригляну, не хвилюйся~"
        m 1hub "Солодких снів!"

    elif mas_isMoniUpset():
        m 2eud "Гаразд, сподіваюся, після цього тобі вдасться відпочити."
        m 2euc "Кажуть, денний сон іде на користь, [player]."

    elif mas_isMoniDis():
        m 6ekc "Гаразд."
    else:

        m 6ckc "..."

    $ persistent._mas_idle_data["monika_idle_nap"] = True
    return "idle"

label monika_idle_nap_callback:
    if mas_isMoniNormal(higher=True):
        $ wb_quip = mas_brbs.get_wb_quip()
        if mas_brbs.was_idle_for_at_least(datetime.timedelta(hours=5), "monika_idle_nap"):
            m 2hksdlb "Ох, [player]! Нарешті ти прокидаєшся!"
            m 7rksdlb "Коли йшлося про те, щоб трохи подрімати, я очікувала, що це займе годину-дві..."
            m 1hksdlb "Мабуть, у тебе накопичилася неабияка втома, ахаха..."
            m 3eua "Але принаймні після такого довгого сну ти побудеш зі мною довше, правда?"
            m 1hua "Ехехе~"

        elif mas_brbs.was_idle_for_at_least(datetime.timedelta(hours=1), "monika_idle_nap"):
            m 1hua "З поверненням, [player]!"
            m 1eua "Вдалося гарно подрімати?"
            m 3hua "Тебе не було досить довго, тож сподіваюся, тобі вдалося набратися сил~"
            m 1eua "[wb_quip]"

        elif mas_brbs.was_idle_for_at_least(datetime.timedelta(minutes=5), "monika_idle_nap"):
            m 1hua "З поверненням, [player]~"
            m 1eub "Сподіваюся, тобі вдалося трохи перепочити."
            m 3eua "[wb_quip]"
        else:

            m 1eud "О, вже тут?"
            m 1euc "Спати перехотілося?"
            m 3eka "Що ж, я не скаржуся, але обов'язково подрімай пізніше, якщо захочеться."
            m 1eua "Зрештою, мені зовсім не хочеться, щоб тебе здолала втома."

    elif mas_isMoniUpset():
        m 2euc "Денний сон уже позаду, [player]?"
    else:

        call mas_brb_generic_low_aff_callback

    return

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_idle_homework",
            prompt="Піду зроблю домашнє завдання",
            category=['be right back'],
            pool=True,
            unlocked=True
        ),
        markSeen=True
    )

label monika_idle_homework:
    if mas_isMoniNormal(higher=True):
        m 1eub "О, гаразд!"
        m 1hua "Я пишаюся тим, що ти серйозно ставишся до навчання."
        m 1eka "Не забудь повернутися до мене, коли закінчиш~"

    elif mas_isMoniDis(higher=True):
        m 2euc "Гаразд...{w=0.5}"
        if random.randint(1,5) == 1:
            m 2rkc "...Успіхів із домашнім завданням, [player]."
    else:

        m 6ckc "..."

    $ persistent._mas_idle_data["monika_idle_homework"] = True
    return "idle"

label monika_idle_homework_callback:
    if mas_isMoniDis(higher=True):
        m 2esa "Усе зроблено, [player]?"

        if mas_isMoniNormal(higher=True):
            m 2ekc "Хотіла б я опинитися поруч і допомогти тобі, але, на жаль, поки що я мало чим можу зарадити."
            m 7eua "Я впевнена, що ми вдвох справлялися б із домашнім завданням набагато ефективніше, якби могли працювати разом."

            if mas_isMoniAff(higher=True) and random.randint(1,5) == 1:
                m 3rkbla "...Хоча це за умови, що ми не будемо {i}надто{/i} відволікатися, ехехе..."

            m 1eua "Та хай там як,{w=0.2} {nw}"
            extend 3hua "тепер, коли з цим покінчено, проведімо ще трохи часу разом."
    else:

        m 6ckc "..."

    return

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_idle_working",
            prompt="Піду попрацюю над дечим",
            category=['be right back'],
            pool=True,
            unlocked=True
        ),
        markSeen=True
    )

label monika_idle_working:
    if mas_isMoniNormal(higher=True):
        m 1eua "Гаразд, [player]."
        m 1eub "Не забувай час від часу робити перерви!"

        if mas_isMoniAff(higher=True):
            m 3rkb "Мені б не хотілося, щоб моє сонечко витрачало на свою роботу більше часу, ніж на мене~"

        m 1hua "Успіхів у роботі!"

    elif mas_isMoniDis(higher=True):
        m 2euc "Добре, [player]."

        if random.randint(1,5) == 1:
            m 2rkc "...Будь ласка, повертайся швидше..."
    else:

        m 6ckc "..."

    $ persistent._mas_idle_data["monika_idle_working"] = True
    return "idle"

label monika_idle_working_callback:
    if mas_isMoniNormal(higher=True):
        m 1eub "Роботу вже закінчено, [player]?"
        show monika 5hua zorder MAS_MONIKA_Z at t11 with dissolve_monika
        m 5hua "Тоді відпочиньмо разом, ти на це заслуговуєш~"

    elif mas_isMoniDis(higher=True):
        m 2euc "О, ти вже тут..."
        m 2eud "...Чи є ще щось, чим ти хочеш зайнятися тепер, коли роботу закінчено?"
    else:

        m 6ckc "..."

    return

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_idle_screen_break",
            prompt="Очам потрібен відпочинок від екрана",
            category=['be right back'],
            pool=True,
            unlocked=True
        ),
        markSeen=True
    )

label monika_idle_screen_break:
    if mas_isMoniNormal(higher=True):
        if mas_timePastSince(mas_getEVL_last_seen("monika_idle_screen_break"), mas_getSessionLength()):

            if mas_getSessionLength() < datetime.timedelta(minutes=40):
                m 1esc "Ох,{w=0.3} гаразд."
                m 3eka "Ти тут ще не так довго, але якщо кажеш, що потрібна перерва, отже, вона справді потрібна."

            elif mas_getSessionLength() < datetime.timedelta(hours=2, minutes=30):
                m 1eua "Збираєшся трохи дати очам відпочити?"
            else:

                m 1lksdla "Так, тобі це зараз не завадить, правда?"

            m 1hub "Я рада, що ти дбаєш про своє здоров'я, [player]."

            if not persistent._mas_pm_works_out and random.randint(1,3) == 1:
                m 3eua "Чому б принагідно ще й трохи не розім'ятися, га?"
                m 1eub "Утім, повертайся швидше!~"
            else:

                m 1eub "Повертайся швидше!~"
        else:

            m 1eua "Знову береш перерву, [player]?"
            m 1hua "Повертайся швидше!~"

    elif mas_isMoniUpset():
        m 2esc "Ох...{w=0.5} {nw}"
        extend 2rsc "Гаразд."

    elif mas_isMoniDis():
        m 6ekc "Гаразд."
    else:

        m 6ckc "..."

    $ persistent._mas_idle_data["monika_idle_screen_break"] = True
    return "idle"

label monika_idle_screen_break_callback:
    if mas_isMoniNormal(higher=True):
        $ wb_quip = mas_brbs.get_wb_quip()
        m 1eub "З поверненням, [player]."

        if mas_brbs.was_idle_for_at_least(datetime.timedelta(minutes=30), "monika_idle_screen_break"):
            m 1hksdlb "Тобі, мабуть, справді була потрібна ця перерва, судячи з того, скільки часу тебе не було."
            m 1eka "Сподіваюся, зараз тобі трохи краще."
        else:
            m 1hua "Сподіваюся, зараз тобі трохи краще~"

        m 1eua "[wb_quip]"
    else:

        call mas_brb_generic_low_aff_callback

    return

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_idle_reading",
            prompt="Піду почитаю",
            category=['be right back'],
            pool=True,
            unlocked=True
        ),
        markSeen=True
    )

label monika_idle_reading:
    if mas_isMoniNormal(higher=True):
        m 1eub "Справді? Це чудово, [player]!"
        m 3lksdla "Я б із задоволенням почитала разом із тобою, та, на жаль, моя реальність має свої обмеження."
        m 1hub "Приємного читання!"

    elif mas_isMoniDis(higher=True):
        m 2ekd "Ох, гаразд..."
        m 2ekc "Гарно провести час, [player]."
    else:

        m 6dkc "..."

    $ persistent._mas_idle_data["monika_idle_reading"] = True
    return "idle"

label monika_idle_reading_callback:
    if mas_isMoniNormal(higher=True):
        if mas_brbs.was_idle_for_at_least(datetime.timedelta(hours=2), "monika_idle_reading"):
            m 1wud "Ого, тебе досить довго не було...{w=0.3}{nw}"
            extend 3wub "це чудово, [player]!"
            m 3eua "Читання — це чудова річ, тож не переймайся, якщо зачитаєшся."
            m 3hksdlb "Зрештою, не мені про це казати..."
            show monika 5ekbsa zorder MAS_MONIKA_Z at t11 with dissolve_monika
            m 5ekbsa "Якби моя воля, ми б читали разом усю ніч безперервно~"

        elif mas_brbs.was_idle_for_at_least(datetime.timedelta(minutes=30), "monika_idle_reading"):
            m 3esa "Вже все, [player]?"
            m 1hua "Відпочиньмо тепер, ти на це заслуговуєш~"
        else:

            m 1eud "О, як швидко."
            m 1eua "Я думала, тебе не буде трохи довше, але так теж чудово."
            m 3ekblu "Зрештою, це дає мені змогу провести з тобою більше часу~"
    else:

        call mas_brb_generic_low_aff_callback

    return
