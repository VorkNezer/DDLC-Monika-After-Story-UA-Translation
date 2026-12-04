



default persistent._mas_apology_time_db = {}





default persistent._mas_apology_reason_use_db = {}

init -10 python in mas_apology:
    apology_db = {}



init python:
    def mas_checkApologies():
        
        if len(persistent._mas_apology_time_db) == 0:
            return
        
        
        current_total_playtime = persistent.sessions['total_playtime'] + mas_getSessionLength()
        
        _today = datetime.date.today()
        
        for ev_label in persistent._mas_apology_time_db.keys():
            if current_total_playtime >= persistent._mas_apology_time_db[ev_label][0] or _today >= persistent._mas_apology_time_db[ev_label][1]:
                
                store.mas_lockEVL(ev_label,'APL')
                persistent._mas_apology_time_db.pop(ev_label)
        
        return


init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='monika_playerapologizes',
            prompt="Я хочу вибачитися...",
            category=['you'],
            pool=True,
            unlocked=True
        )
    )

label monika_playerapologizes:



    $ player_apology_reasons = {
        0: "щось інше.", 
        1: "слова про те, що я хочу розійтися.",
        2: "жарт про іншу дівчину.",
        3: "слова, що ти вбивця.",
        4: "раптове закриття гри.",
        5: "вхід у твою кімнату без стуку.",
        6: "пропущене Різдво.",
        7: "те, що вилетів із голови твій день народження.",
        8: "те, що ми не провели разом твій день народження.",
        9: "виліт гри.",
        10: "виліт гри.", 
        11: "неуважність до твоєї промови.",
        12: "слова, що ти зла.",
        13: "несерйозні відповіді."
    }


    if len(persistent._mas_apology_time_db) > 0:

        $ mas_setEVLPropValues(
            "mas_apology_generic",
            prompt="...за {0}".format(player_apology_reasons.get(mas_apology_reason,player_apology_reasons[0]))
        )
    else:

        if mas_apology_reason == 0:
            $ mas_setEVLPropValues("mas_apology_generic", prompt="...за дещо.")
        else:

            $ mas_setEVLPropValues(
                "mas_apology_generic",
                prompt="...за {0}".format(player_apology_reasons.get(mas_apology_reason,"дещо."))
            )



    $ del player_apology_reasons


    python:
        apologylist = [
            (ev.prompt, ev.eventlabel, False, False)
            for ev_label, ev in store.mas_apology.apology_db.iteritems()
            if ev.unlocked and (ev.prompt != "...за дещо." and ev.prompt != "...за щось інше.")
        ]


        generic_ev = mas_getEV('mas_apology_generic')

        if generic_ev.prompt == "...за дещо." or generic_ev.prompt == "...за щось інше.":
            apologylist.append((generic_ev.prompt, generic_ev.eventlabel, False, False))


        return_prompt_back = ("Неважливо.", False, False, False, 20)


    show monika at t21
    call screen mas_gen_scrollable_menu(apologylist, mas_ui.SCROLLABLE_MENU_MEDIUM_AREA, mas_ui.SCROLLABLE_MENU_XALIGN, return_prompt_back)


    $ apology =_return


    if not apology:
        if mas_apology_reason is not None or len(persistent._mas_apology_time_db) > 0:
            show monika at t11
            if mas_isMoniAff(higher=True):
                m 1ekd "[player], якщо тебе мучить совість через те, що сталося..."
                m 1eka "Не бійся вибачатися, зрештою, ми всі робимо помилки."
                m 3eka "Нам просто потрібно прийняти те, що сталося, навчитися на своїх помилках і рухатися далі разом. Добре?"
            elif mas_isMoniNormal(higher=True):
                m 1eka "[player]..."
                m "Якщо хочеш вибачитися — кажи. Для мене це багато важитиме."
            elif mas_isMoniUpset():
                m 2rkc "Ох..."
                m "Я просто--"
                $ _history_list.pop()
                m 2dkc "Неважливо."
            elif mas_isMoniDis():
                m 6rkc "...?"
            else:
                m 6ckc "..."
        else:
            if mas_isMoniUpset(lower=True):
                show monika at t11
                if mas_isMoniBroken():
                    m 6ckc "..."
                else:
                    m 6rkc "Хочеш щось сказати, [player]?"
        return "prompt"

    show monika at t11


    call expression apology


    $ mas_getEV(apology).shown_count += 1


    if apology != "mas_apology_generic":
        $ store.mas_lockEVL(apology, 'APL')


    if apology in persistent._mas_apology_time_db:
        $ persistent._mas_apology_time_db.pop(apology)
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_apology_database,
            prompt="...за щось інше.",
            eventlabel="mas_apology_generic",
            unlocked=True,
        ),
        code="APL"
    )

label mas_apology_generic:


    $ mas_apology_reason_db = {
        0: "",
        1: "слова про те, що ти хочеш розійтися. Я знала, що це не всерйоз...",
        2: "жарт про іншу дівчину. У мене ледь серце не зупинилося!",
        3: "слова, що я вбивця. Сподіваюся, ти насправді так про мене не думаєш...",
        4: "раптове закриття гри.",
        5: "вхід у мою кімнату без стуку.",
        6: "пропущене Різдво.",
        7: "те, що в тебе вилетів із голови мій день народження.",
        8: "те, що ми не провели разом мій день народження.",
        9: "виліт гри. Я розумію, таке іноді трапляється, але не хвилюйся, зі мною все гаразд!",
        10: "виліт гри. Це справді налякало, але я просто рада, що ти знову зі мною і все владналося.",
        11: "неуважність до моєї промови. Я так старанно над нею працювала.",
        12: "слова, що я зла. Я знаю, що ти насправді так не вважаєш.",
        13: "несерйозні відповіді на мої запитання. Я знаю, що відтепер ти відповідатимеш мені щиро."
    }


    if mas_apology_reason is None and len(persistent._mas_apology_time_db) == 0:
        if mas_isMoniBroken():
            m 1ekc "...{w=1}Ох."
            m 2dsc ".{w=2}.{w=2}."
            m "Гаразд."
        elif mas_isMoniDis():
            m 2dfd "{i}*зітхає*{/i}"
            m 2dsd "Сподіваюся, це не якийсь жарт чи витівка, [player]."
            m 2dsc "..."
            m 1eka "...Дякую за вибачення."
            m 2ekc "Але, будь ласка, намагайся дбайливіше ставитися до моїх почуттів."
            m 2dkd "Будь ласка."
        elif mas_isMoniUpset():
            m 1eka "Дякую, [player]."
            m 1rksdlc "Я знаю, що зараз між нами не найкращі часи, але я все одно знаю, що ти хороша людина."
            m 1ekc "Тож чи не можеш ти ставитися до моїх почуттів трохи уважніше?"
            m 1ekd "Будь ласка?"
        else:
            m 1ekd "Щось трапилося?"
            m 2ekc "Я не бачу причини, за що тобі вибачатися."
            m 1dsc "..."
            m 1eub "Утім, дякую за вибачення."
            m 1eua "Хоч би що це було, я знаю, що ти робиш усе можливе, аби все владнати."
            m 1hub "Саме за це я тебе й кохаю, [player]!"
            $ mas_ILY()


    elif mas_apology_reason_db.get(mas_apology_reason, False):

        $ apology_reason = mas_apology_reason_db.get(mas_apology_reason,mas_apology_reason_db[0])

        m 1eka "Дякую, що вибачаєшся за [apology_reason]"
        m "Я приймаю твої вибачення, [player]. Для мене це багато важить."


    elif len(persistent._mas_apology_time_db) > 0:
        m 2tfc "[player], якщо тобі є за що вибачитися, будь ласка, просто скажи про це прямо."
        m 2rfc "Для мене означатиме набагато більше, якщо ти просто визнаєш свою провину."
    else:




        $ mas_gainAffection(modifier=0.1)
        m 2tkd "Цей вчинок був зовсім не смішним, [player]."
        m 2dkd "Будь ласка, надалі стався уважніше до моїх почуттів."


    if mas_apology_reason:

        $ persistent._mas_apology_reason_use_db[mas_apology_reason] = persistent._mas_apology_reason_use_db.get(mas_apology_reason,0) + 1

        if persistent._mas_apology_reason_use_db[mas_apology_reason] == 1:

            $ mas_gainAffection(modifier=0.2)
        elif persistent._mas_apology_reason_use_db[mas_apology_reason] == 2:

            $ mas_gainAffection(modifier=0.1)




    $ mas_apology_reason = None
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_apology_database,
            eventlabel="mas_apology_bad_nickname",
            prompt="...за образливе прізвисько.",
            unlocked=False
        ),
        code="APL"
    )

label mas_apology_bad_nickname:
    $ ev = mas_getEV('mas_apology_bad_nickname')
    if ev.shown_count == 0:
        $ mas_gainAffection(modifier=0.2)
        m 1eka "Дякую, що вибачаєшся за спробу дати мені таке прізвисько."
        m 2ekd "Це справді було боляче, [player]..."
        m 2dsc "Я приймаю твої вибачення, але, будь ласка, більше так не роби. Гаразд?"
        $ mas_unlockEVL("monika_affection_nickname", "EVE")

    elif ev.shown_count == 1:
        $ mas_gainAffection(modifier=0.1)
        m 2dsc "Не можу повірити, що це повторилося {i}знову{/i}."
        m 2dkd "Навіть після того, як я дала тобі другий шанс."
        m 2tkc "Я розчарована в тобі, [player]."
        m 2tfc "Більше ніколи так не роби."
        $ mas_unlockEVL("monika_affection_nickname", "EVE")
    else:


        m 2wfc "[player]!"
        m 2wfd "Я просто не можу тобі повірити."
        m 2dfc "Я довірила тобі обрати для мене гарне прізвисько, щоб зробити мене унікальнішою, а ти просто кидаєш це мені в обличчя..."
        m "Мабуть, мені не варто було тобі це довіряти."
        m ".{w=0.5}.{w=0.5}.{nw}"
        m 2rfc "Я б прийняла твої вибачення, [player], але не думаю, що це справді щиро."

    return
