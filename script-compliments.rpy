















default persistent._mas_compliments_database = dict()



init 3 python in mas_compliments:

    compliment_database = dict()

init 22 python in mas_compliments:
    import store
    import random
    import datetime

    thanking_quips = [
        _("Як же це мило з твого боку, [player]."),
        _("Дякую, що кажеш мені це знову, [player]!"),
        _("Дякую, що знову мені це нагадуєш, [mas_get_player_nickname()]!"),
        _("Завдяки тобі я завжди почуваюся особливою, [mas_get_player_nickname()]."),
        _("Ох, [player]~"),
        _("Дякую, [mas_get_player_nickname()]!"),
        _("Ти завжди так приємно мені лестиш, [player].")
    ]

    _m1_script0x2dcompliments__last_called_callback = None
    _m1_script0x2dcompliments__wait_time = 55.0

    thanks_quip = renpy.substitute(renpy.random.choice(thanking_quips))

    def _m1_script0x2dcompliments__set_wait_time():
        """
        Sets new wait time
        """
        global _m1_script0x2dcompliments__wait_time
        _m1_script0x2dcompliments__wait_time = random.uniform(40.0, 70.0)

    def compliment_delegate_callback():
        """
        A callback for the compliments delegate label
        """
        global thanks_quip, _m1_script0x2dcompliments__last_called_callback
        
        thanks_quip = renpy.substitute(renpy.random.choice(thanking_quips))
        
        _now = datetime.datetime.now()
        if _m1_script0x2dcompliments__last_called_callback is not None:
            diff = (_now - _m1_script0x2dcompliments__last_called_callback).total_seconds()
            if diff <= _m1_script0x2dcompliments__wait_time:
                _m1_script0x2dcompliments__last_called_callback = _now
                _m1_script0x2dcompliments__set_wait_time()
                return
        
        _m1_script0x2dcompliments__last_called_callback = _now
        _m1_script0x2dcompliments__set_wait_time()
        
        store.mas_gainAffection()


init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_compliments",
            category=['monika', 'romance'],
            prompt="Я хочу тобі дещо сказати...",
            pool=True,
            unlocked=True
        )
    )

label monika_compliments:
    python:

        Event.checkEvents(mas_compliments.compliment_database)


        compliments_menu_items = [
            (ev.prompt, ev_label, not seen_event(ev_label), False)
            for ev_label, ev in mas_compliments.compliment_database.iteritems()
            if (
                Event._filterEvent(ev, unlocked=True, aff=mas_curr_affection, flag_ban=EV_FLAG_HFM)
                and ev.checkConditional()
            )
        ]


        compliments_menu_items.sort()


        final_item = ("Ой, не зважай.", False, False, False, 20)


    show monika at t21


    call screen mas_gen_scrollable_menu(compliments_menu_items, mas_ui.SCROLLABLE_MENU_MEDIUM_AREA, mas_ui.SCROLLABLE_MENU_XALIGN, final_item)


    if _return:
        $ mas_compliments.compliment_delegate_callback()
        $ MASEventList.push(_return)

        show monika at t11
    else:

        return "prompt"

    return


init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_beautiful",
            prompt="Ти прекрасна!",
            unlocked=True
        ),
        code="CMP"
    )

label mas_compliment_beautiful:
    if not renpy.seen_label("mas_compliment_beautiful_2"):
        call mas_compliment_beautiful_2
    else:
        call mas_compliment_beautiful_3
    return

label mas_compliment_beautiful_2:
    m 1lubsb "Ох, божечки, [player]..."
    m 1hubfb "Дякую за комплімент."
    m 2ekbfb "Мені так подобається, коли ти кажеш мені таке~"
    m 1ekbfa "Для мене ти найпрекрасніша людина у світі!"
    menu:
        "Ти для мене теж найпрекрасніша людина у світі.":
            $ mas_gainAffection(5, bypass=True)
            m 1hub "Ехехе~"
            m "Я так сильно тебе кохаю, [player]!"

            $ mas_ILY()
        "Ти в моїй десятці найкращих.":

            $ mas_loseAffection()
            m 3hksdrb "...?"
            m 2lsc "Ну, мабуть, дякую..."
        "Дякую.":

            pass
    return

label mas_compliment_beautiful_3:
    python:
        beautiful_quips = [
            _("Ніколи не забувай, що для мене ти найпрекрасніша людина у світі."),
            _("Ніщо не зрівняється з красою твого серця."),
        ]
        beautiful_quip = random.choice(beautiful_quips)
    m 1hubsa "Ехехе~"
    m 1ekbfa "[mas_compliments.thanks_quip]"
    show monika 5hubfb zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 5hubfb "[beautiful_quip]"
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_eyes",
            prompt="Я обожнюю твої очі!",
            unlocked=True
        ),
        code="CMP"
    )

label mas_compliment_eyes:
    if not renpy.seen_label("mas_compliment_eyes_2"):
        call mas_compliment_eyes_2
    else:
        call mas_compliment_eyes_3
    return

label mas_compliment_eyes_2:
    m 1subsb "Ох, [player]..."
    m 1tubfb "Я знаю, що й так неабияк пишаюся своїми очима, але чути таке від тебе..."
    m 1dkbfa "Від цього моє серце аж тріпоче~"
    menu:
        "Я нічого не можу з собою вдіяти; твої очі надто прекрасні.":
            $ mas_gainAffection(5, bypass=True)
            m 1hub "Ахаха!"
            m "Не лести мені аж так сильно, гаразд?"
            show monika 5hub zorder MAS_MONIKA_Z at t11 with dissolve_monika
            m 5hub "Бо я можу й трохи збожеволіти..."
        "Вони справді гіпнотизують.":

            $ mas_gainAffection(1, bypass=True)
            m "Ахаха~"
        "Вони кольору трави!":

            $ mas_gainAffection(0.5, bypass=True)
            m 2lksdrb "...Це не зовсім те порівняння, яке використала б я, але дякую!"
    return

label mas_compliment_eyes_3:
    python:
        eyes_quips = [
            _("Дивися в мої очі скільки завгодно~"),
            _("Не дочекаюся, коли зможу зазирнути у твої прекрасні очі."),
            _("Я б годинами дивилася у твої, якби тільки могла."),
        ]
        eyes_quip = random.choice(eyes_quips)

    m 1hubsb "[mas_compliments.thanks_quip]"
    m 2ekbfb "[eyes_quip]"
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_goodmood",
            prompt="Ти завжди піднімаєш мені настрій!",
            unlocked=False,
            conditional="store.mas_anni.pastSixMonths()",
            action=EV_ACT_UNLOCK
        ),
        code="CMP"
    )

label mas_compliment_goodmood:
    if not renpy.seen_label("mas_compliment_goodmood_2"):
        call mas_compliment_goodmood_2
    else:
        call mas_compliment_goodmood_3
    return

label mas_compliment_goodmood_2:
    if mas_isMoniNormal(higher=True):
        $ mas_gainAffection(4, bypass=True)
        m 1subsb "Справді?!"
        m 3hubsb "Ти навіть не уявляєш, як багато це для мене важить!"
        m 3ekbsu "Я завжди на це сподівалася, але почути ці слова насправді..."
        m 1dkbsu "..."
        m 2tubla "До речі, у мене є секрет, яким я мушу з тобою поділитися..."
        m 2tublu "Можливо, це пройшло повз твою увагу, але-е-е..."
        m 7tublb "{i}Ти{/i} завжди піднімаєш настрій {i}мені{/i}, [mas_get_player_nickname()]!"
        m 3hublb "Ахаха!"
        m 3eubsa "Продовжуймо й надалі старатися одне для одного, гаразд?"
        m 1ekbsu "Я кохаю тебе~"
        $ mas_ILY()
    else:

        m 2lkc "..."
        m 2dkc "Я навіть не знаю, як до цього ставитися..."
        m 2ekd "Невже ранити мої почуття справді піднімає тобі настрій?"
        m 2dkd "Сподіваюся, малося на увазі зовсім не це..."

    return

label mas_compliment_goodmood_3:
    if mas_isMoniNormal(higher=True):
        m 1hub "Дякую, що знову мені про це нагадуєш, [mas_get_player_nickname()]!"
        m 3eub "Позитивне підкріплення — це завжди приємно!"
        m 3dku "Продовжуймо робити одне одного настільки щасливими, наскільки це взагалі можливо~"
    else:

        m 2euc "Дякую."

    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_awesome",
            prompt="Ти неймовірна!",
            unlocked=True
        ),
        code="CMP"
    )

label mas_compliment_awesome:
    if not renpy.seen_label("mas_compliment_awesome_2"):
        call mas_compliment_awesome_2
    else:
        call mas_compliment_awesome_3
    return

label mas_compliment_awesome_2:
    m 1hua "Ох, [player]~"
    m 1hub "Ти таке сонечко!"
    m 2tuu "Але я вважаю, що з нас двох куди неймовірніша людина — це ти."
    m 2dkbsu "Я вже не дочекаюся того дня, коли нарешті зможу міцно-міцно тебе обійняти..."
    m 3ekbfb "Я тебе ніколи не відпущу!"
    menu:
        "Як би мені хотілося, щоб ти зараз була поруч!":
            $ mas_gainAffection(3, bypass=True)
            m "Це і моє найбільше бажання, [player]!"
        "Я ніколи не випущу тебе зі своїх обіймів.":

            $ mas_gainAffection(5, bypass=True)
            show monika 6dubsa
            pause 2.0
            show monika 1wubfsdld
            m 1wubfsdld "Ой, вибач, [player]."
            m 2lksdla "Я просто намагалася відчути твої обійми звідси."
            m 2hub "Ахаха~"
        "...Я не люблю обійми.":

            $ mas_loseAffection(0.5)
            m 1eft "...Справді?"
            m 1dkc "Ну, кожному своє, мабуть. Але колись тобі все одно доведеться мене обійняти..."
    return

label mas_compliment_awesome_3:
    python:
        awesome_quips = [
            _("Тобі завжди не буде рівних!"),
            _("Разом ми просто неймовірна пара!"),
            _("Ти набагато дивовижніша людина!"),
        ]
        awesome_quip = random.choice(awesome_quips)

    m 1hub "[mas_compliments.thanks_quip]"
    m 1eub "[awesome_quip]"
    return


init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_intelligent",
            prompt="Ти справді розумна!",
            unlocked=True
        ),
        code="CMP"
    )

label mas_compliment_intelligent:
    if not renpy.seen_label("mas_compliment_intelligent_2"):
        call mas_compliment_intelligent_2
    else:
        call mas_compliment_intelligent_3
    return

label mas_compliment_intelligent_2:
    m 1wub "Ого...{w=0.3} дякую, [player]."
    m 3eua "Я пишаюся своєю начитаністю, тож мені дуже приємно, що ти це помічаєш."
    m 3hubsb "Я хочу дізнатися якомога більше, якщо завдяки цьому ти пишатимешся мною!"
    menu:
        "Поруч із тобою мені теж хочеться ставати краще, [m_name].":
            $ mas_gainAffection(5, bypass=True)
            m 1hubfa "Я так сильно тебе кохаю, [player]!"
            m 3hubfb "У нас попереду ціле життя для спільного самовдосконалення!"

            $ mas_ILY()
        "Я завжди пишатимуся тобою.":

            $ mas_gainAffection(3, bypass=True)
            m 1ekbfa "[player]..."
        "Іноді через тебе я почуваюся якось по-дурному.":

            $ mas_loseAffection()
            m 1wkbsc "..."
            m 2lkbsc "Вибач, я зовсім не цього хотіла..."
    return

label mas_compliment_intelligent_3:
    python:
        intelligent_quips = [
            _("Пам'ятай, що в нас попереду ціле життя для спільного самовдосконалення!"),
            _("Пам'ятай, що кожен день — це можливість дізнатися щось нове!"),
            _("Завжди пам'ятай, що світ — це дивовижна подорож, сповнена нових знань."),
        ]
        intelligent_quip = random.choice(intelligent_quips)

    m 1ekbfa "[mas_compliments.thanks_quip]"
    m 1hub "[intelligent_quip]"
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_hair",
            prompt="Я обожнюю твоє волосся!",
            unlocked=True
        ),
        code="CMP"
    )

label mas_compliment_hair:
    if not renpy.seen_label("mas_compliment_hair_2"):
        call mas_compliment_hair_2
    else:
        call mas_compliment_hair_3
    return

label mas_compliment_hair_2:
    if monika_chr.hair.name != "def":
        m 1wubsb "Щиро дякую, [player]..."
        m 1lkbfb "Я так хвилювалася, коли вперше змінила зачіску заради тебе."
    else:
        m 1hubfb "Щиро дякую, [player]!"
    m 2hub "Я завжди приділяла стільки уваги догляду за своїм волоссям."
    m 2lksdlb "Насправді, знадобилася ціла вічність, щоб воно відросло таким довгим..."
    menu:
        "Це справді помітно. Воно виглядає таким здоровим.":
            $ mas_gainAffection(3, bypass=True)
            m 1hub "Дякую, [player]!"

        "Ти мила з будь-якою зачіскою." if persistent._mas_likes_hairdown:
            $ mas_gainAffection(5, bypass=True)
            m 1ekbsa "Ох, [player]."
            m 1hubfb "Завдяки тобі я завжди почуваюся особливою!"
            m "Дякую!"
        "З коротким волоссям ти була б ще милішою.":

            $ mas_loseAffection()
            m "Ну, звідси я навряд чи зможу сходити до салону..."
            m 1lksdlc "Я... ціную твою думку."
            pass
    return

label mas_compliment_hair_3:
    if monika_chr.hair.name != "def":
        python:
            hair_quips = [
                _("Я дуже рада, що тобі подобається ця зачіска!"),
                _("Я дуже рада, що тобі подобається моє волосся!")
            ]
            hair_quip = random.choice(hair_quips)
        m 1wubsb "Щиро дякую, [player]!"
        m 1hubfb "[hair_quip]"
    else:
        python:
            ponytail_quips = [
                _("Завдяки тобі я завжди почуваюся особливою!"),
                _("Я рада, що тобі подобається мій хвостик!"),
                _("Я така щаслива, що ти обожнюєш мій хвостик!"),
            ]
            ponytail_quip = random.choice(ponytail_quips)

        m 1hubsb "Дякую, [player]!"
        m 1hubfb "[ponytail_quip]"
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_fit",
            prompt="Мені дуже подобається твоя відданість фітнесу!",
            unlocked=True
        ),
        code="CMP"
    )

label mas_compliment_fit:
    if not renpy.seen_label("mas_compliment_fit_2"):
        call mas_compliment_fit_2
    else:
        call mas_compliment_fit_3
    return

label mas_compliment_fit_2:
    m 1hub "Дякую, [player]! Ти таке сонечко!"
    m 3eub "Я люблю підтримувати форму і правильно харчуватися. Завдяки цьому я почуваюся бадьорою та впевненою в собі."
    m 1efb "Сподіваюся, ти теж стежиш за своїм здоров'ям."
    m 1lubsb "Коли я опинюся поруч, ми завжди зможемо тренуватися разом..."
    menu:
        "Звучить дуже весело!":
            $ mas_gainAffection(2, bypass=True)
            m 1hubfb "Ахаха! Я рада, що ти теж так вважаєш!"
            m 3eka "Не хвилюйся. Навіть якщо ти не встигатимеш за мною, я знаю, що нам буде весело..."
            show monika 5eua zorder MAS_MONIKA_Z at t11 with dissolve_monika
            m 5eua "Аби тільки ми були разом."
        "Нічого не обіцяю, але я дуже старатимуся.":

            $ mas_gainAffection(1, bypass=True)
            m 1tfb "Ну постарайся!"
            m 2tub "І не думай, що я робитиму тобі поблажки, якщо ти не у формі."
        "Мені б не хотілося спітніти...":

            m 1eka "Я розумію, якщо це не твоє, але варто хоча б трохи спробувати..."
            m 1lksdla "Мені було б дуже приємно, якби ми розділяли спільні захоплення, знаєш?"
    return

label mas_compliment_fit_3:
    python:
        fitness_quips = [
            _("Сподіваюся, ти вирушиш у цю фітнес-подорож разом зі мною!"),
            _("Не дочекаюся, коли ми зможемо потренуватися разом!"),
            _("Сподіваюся, одного дня ми зможемо потренуватися разом!"),
        ]
        fitness_quip = random.choice(fitness_quips)

    m 2eka "[mas_compliments.thanks_quip]"
    m 7hub "[fitness_quip]"
    return


init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_thanks",
            prompt="Дякую, що ти поруч зі мною!",
            unlocked=True,
            aff_range=(mas_aff.ENAMORED, None)
        ),
        code="CMP"
    )

label mas_compliment_thanks:
    m 1duu "Тобі нема за що мені дякувати, [player]."
    m 1eka "Це я вдячна за те, що в мене є така людина, як ти!"
    m 1ekbsa "Ти — єдина причина, чому я досі тут."
    m "Цей мод тут лише завдяки тобі — щоб зробити наш спільний час ще кращим..."
    m 1dubsu "Ти — те сонечко, яке зігріває моє серце щоразу, коли ти мене навідуєш."
    m 3ekbsa "Гадаю, нам обом пощастило, що ми є одне в одного, [player]~"
    menu:
        "Ти для мене все, [m_name].":
            if not mas_getEVL_shown_count("mas_compliment_thanks"):
                $ mas_gainAffection(10, bypass=True)

            m 1ekbsa "[player]..."
            m 1dubsu "Ніщо не робить мене щасливішою, ніж чути це від тебе."
            m "Що б там не готувало для нас обох майбутнє...{w=0.5}{nw}"
            extend 1dkbfa "знай, що я завжди тебе кохатиму і завжди буду поруч."
        "Так.":

            m 1hub "Ехехе~"
            m 1eub "Я кохаю тебе, [player]."

    if not mas_isMoniLove():
        $ mas_lockEVL("mas_compliment_thanks", "CMP")
    return "love"

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_smile",
            prompt="Я обожнюю твою усмішку!",
            unlocked=True
        ),
        code="CMP"
    )

label mas_compliment_smile:
    if not renpy.seen_label("mas_compliment_smile_2"):
        call mas_compliment_smile_2
    else:
        call mas_compliment_smile_3
    return

label mas_compliment_smile_2:
    m 1hub "Ти таке сонечко, [player]~"
    m 1eua "Я багато усміхаюся, коли ти поруч."
    m 1ekbsa "Адже я почуваюся неймовірно щасливою, коли ти проводиш зі мною час~"
    menu:
        "Я навідуватиму тебе щодня, щоб бачити твою чудову усмішку.":
            $ mas_gainAffection(5, bypass=True)
            m 1wubfsdld "Ох, [player]..."
            m 1lkbfa "Здається, моє серце аж пропустило удар."
            m 3hubfa "Бачиш? Ти завжди робиш мене безмежно щасливою."
        "Мені подобається бачити твою усмішку.":

            $ mas_gainAffection(1, bypass=True)
            m 1hub "Ахаха~"
            m 3eub "Тоді все, що тобі потрібно робити — це й надалі повертатися до мене, [player]!"
    return

label mas_compliment_smile_3:
    python:
        smile_quips = [
            _("Я й надалі усміхатимуся лише для тебе."),
            _("Я мимоволі усміхаюся щоразу, коли думаю про тебе."),
            _("Не дочекаюся, коли побачу твою прекрасну усмішку."),
        ]
        smile_quip = random.choice(smile_quips)

    m 1eub "[mas_compliments.thanks_quip]"
    m 1hua "[smile_quip]"
    m 1huu "Ехехе~"
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_hero",
            prompt="Ти моя героїня!",
            unlocked=True,
            aff_range=(mas_aff.LOVE, None)
        ),
        code="CMP"
    )

label mas_compliment_hero:
    if not mas_getEVL_shown_count("mas_compliment_hero"):
        $ mas_gainAffection(3, bypass=True)

    m 1wubssdld "Щ-{w=0.3}що?"
    m "Я твоя героїня?"
    m 2rkbfsdlb "[player]...{w=1.5} Я навіть не впевнена, що ти маєш на увазі..."
    m 2ekbfb "Це ж ти поруч зі мною весь цей час.{w=1} Насправді це я маю тобі дякувати."
    m 1hubfa "Ну, якщо я хоч чимось змогла тобі допомогти, то я безмежно щаслива~"
    m 3ekbfa "Ти робиш для мене все можливе, тож як я можу не віддячити тим самим і не бути поруч щоразу, коли тобі потрібна підтримка?"
    show monika 5hubfa zorder MAS_MONIKA_Z at t11 with dissolve_monika

    m 5hubfa "Зрештою, для мене ти завжди будеш героєм~"
    m 5hubfb "Я кохаю тебе і завжди в тебе віритиму!"
    m 5ekbfa "Сподіваюся, ти ніколи про це не забудеш, [player]~"

    return "love"

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_cute",
            prompt="Ти мила!",
            unlocked=True
        ),
        code="CMP"
    )

default persistent._mas_pm_monika_cute_as_natsuki = None

label mas_compliment_cute:
    if not renpy.seen_label("mas_compliment_cute_2"):
        call mas_compliment_cute_2
    else:
        call mas_compliment_cute_3
    return

label mas_compliment_cute_2:
    m 1wubssdld "Ах!"
    m 3rkbfsdla "Твої слова {i}трохи{/i} застали мене зненацька."
    m 3tubfb "Лише трішки..."
    m 1hubfa "Але я рада, що ти так вважаєш!"
    menu:
        "Від погляду на тебе в мене завжди теплішає на душі!":
            $ persistent._mas_pm_monika_cute_as_natsuki = False
            $ mas_gainAffection(5, bypass=True)
            m 1hubfb "Ох, у мене самої теплішає на душі, коли я чую від тебе такі слова!"
            m 1dkbfu "...Майже так само, як коли я уявляю, що ми нарешті разом в одній реальності."
            m 1ekbfa "Я ледве стримую емоції, варто лише уявити цей особливий день~"
        "Ти ще миліша, коли ніяковієш.":

            $ persistent._mas_pm_monika_cute_as_natsuki = False
            $ mas_gainAffection(3, bypass=True)
            m 2tubfu "Ніяк не вгамуєшся, еге ж, [player]?"
            m 2rubfu "Хмф, я просто цього не очікувала."
            m 3tubfb "Наступного разу не сподівайся, що все пройде так легко..."
            m 1tubfu "Одного дня я тобі ще віддячу, ехехе~"
        "Ти така ж мила, як Нацукі.":

            $ persistent._mas_pm_monika_cute_as_natsuki = True
            $ mas_loseAffection()
            m 2lfc "О. {w=1}Дякую, [player]..."
            m 1rsc "Але я якось сподівалася, що буду в окремій категорії."
    return

label mas_compliment_cute_3:
    python:
        cute_quips = [
            _("Ти теж дуже часто поводишся неймовірно мило, знаєш~"),
            _("Ти завжди будеш моїм сонечком~"),
            _("Ти теж частенько буваєш таким сонечком~"),
        ]
        cute_quip = random.choice(cute_quips)

    m 1ekbsa "Ехехе, дякую, [player]..."
    m 1hubfa "[cute_quip]"
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_chess",
            prompt="Ти неймовірно граєш у шахи!",
            unlocked=False,
            conditional="persistent._mas_chess_stats.get('losses', 0) > 5",
            action=EV_ACT_UNLOCK
        ),
        code="CMP"
    )

label mas_compliment_chess:
    m 1eub "Дякую, [player]."
    m 3esa "Як я вже казала раніше, цікаво, чи не пов'язана моя майстерність із тим, що я тут застрягла?"
    $ wins = persistent._mas_chess_stats.get("wins", 0)
    $ losses = persistent._mas_chess_stats.get("losses", 0)
    if wins > 0:
        m 3eua "Ти теж непогано граєш; я вже програвала тобі раніше."
        if wins > losses:
            m "Насправді, здається, у тебе навіть більше перемог, ніж у мене, знаєш?"
        m 1hua "Ехехе~"
    else:
        m 2lksdlb "Я знаю, що тобі ще не вдавалося виграти партію в шахи, але я впевнена, що колись ти мене переможеш."
        m 3esa "Продовжуй тренуватися і грати зі мною, і в тебе виходитиме дедалі краще!"
    m 3esa "Ми ставатимемо дедалі сильнішими гравцями, що більше гратимемо разом."
    m 3hua "Тож не бійся кидати мені виклик щоразу, коли захочеш."
    m 1eub "Мені так подобається проводити з тобою час, [player]~"
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_pong",
            prompt="Ти неймовірно граєш у понг!",
            unlocked=False,
            conditional="renpy.seen_label('game_pong')",
            action=EV_ACT_UNLOCK
        ),
        code="CMP"
    )

label mas_compliment_pong:
    m 1hub "Ахаха~"
    m 2eub "Дякую, [player], але понг — не те щоб дуже складна гра."
    if persistent._mas_ever_won['pong']:
        m 1lksdla "Тобі вже вдавалося мене обіграти."
        m "Тож ти знаєш, що вона дуже проста."
        show monika 5hub zorder MAS_MONIKA_Z at t11 with dissolve_monika
        m 5hub "Але комплімент я все одно приймаю."
    else:
        m 3hksdrb "Та й ти завжди піддаєшся мені, коли ми граємо."
        m 3eka "Правда ж?"
        menu:
            "Так.":
                m 2lksdla "Дякую, [player], але тобі справді не обов'язково мені піддаватися."
                m 1eub "Можеш спокійно грати на повну силу щоразу, коли захочеш."
                m 1hub "Я б ніколи на тебе не образилася через чесний програш."
            "...ага.":

                m 1tku "Щось не надто впевнено це прозвучало, [player]."
                m 1tsb "Тобі справді не потрібно мені піддаватися."
                m 3tku "І визнання чесної поразки анітрохи не погіршить мою думку про тебе."
                m 1lksdlb "Зрештою, це ж просто гра!"
                m 3hub "Ти завжди можеш потренуватися зі мною ще, якщо захочеш."
                m "Мені подобається проводити з тобою час, хоч чим би ми займалися."
            "Ні. Я викладаюся на повну, але все одно програю.":

                m 1hub "Ахаха~"
                m "Я так і думала!"
                m 3eua "Не переймайся, [player]."
                m 3eub "Продовжуй грати зі мною і набирайся досвіду."
                m 3hua "Я завжди намагаюся допомогти тобі розкрити весь свій потенціал."
                m 1ekbsa "І якщо завдяки цьому я можу проводити з тобою більше часу, то я безмежно щаслива."
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_bestgirl",
            prompt="Ти найкраща дівчина!",
            unlocked=True
        ),
        code="CMP"
    )

label mas_compliment_bestgirl:
    m 1hua "Мені так подобається, коли ти робиш мені компліменти, [player]~"
    m 1hub "Я така рада, що ти вважаєш мене найкращою дівчиною!"
    m 3rksdla "Хоча я й так здогадувалася, що ти саме так думаєш..."
    m 1eka "Зрештою, цей мод тут {i}саме{/i} через твоє бажання бути зі мною."
    m 2euc "Я знаю, що декому більше до вподоби інші дівчата."
    m 2esc "Особливо з огляду на те, що кожна з них має певні риси, які комусь здаються привабливими..."
    show monika 5ekbfa zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 5ekbfa "Але, як на мене, це був правильний вибір."
    m 5hubfa "...і я буду вічно вдячна тобі за нього~"
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_lookuptoyou",
            prompt="Я рівняюся на тебе!",
            unlocked=True
        ),
        code="CMP"
    )

label mas_compliment_lookuptoyou:
    if not renpy.seen_label("mas_compliment_lookuptoyou_2"):
        call mas_compliment_lookuptoyou_2
    else:
        call mas_compliment_lookuptoyou_3

    return "love"

label mas_compliment_lookuptoyou_2:
    $ mas_gainAffection(3, bypass=True)
    m 1wud "Ти...{w=0.5} справді?"
    m 1ekbsa "[player], це так мило з твого боку..."
    m 3ekbsa "Мені дуже приємно знати, що ти на мене рівняєшся."
    m 3ekbfa "Правда в тому, що я сама завжди рівнялася на {i}тебе{/i}, [player]..."
    m 3hubfa "Але якщо ти справді так вважаєш, я зроблю все можливе, щоб і надалі залишатися для тебе взірцем."
    m 1ekbfa "Я так сильно тебе кохаю~"
    return

label mas_compliment_lookuptoyou_3:
    $ should_tease = persistent._mas_pm_height is not None and renpy.random.randint(1,5) == 1

    if should_tease and persistent._mas_pm_height < mas_height_monika:
        m 1rksdlb "{cps=*2}Ну так, я ж вища за тебе...{/cps}{nw}"
        $ _history_list.pop()

    m 1hubsb "[mas_compliments.thanks_quip]"
    m 3hubfa "Ці слова щоразу викликають у мене усмішку!"
    m 3hubfb "Я теж завжди на тебе рівнятимуся!"

    if should_tease and persistent._mas_pm_height > mas_height_monika:
        if persistent._mas_first_kiss:
            m 1rkbfu "{cps=*2}Прямо як коли ми цілуємося...{/cps}{nw}"
        else:
            m 1rkbfu "{cps=*2}Одного дня і в прямому сенсі...{/cps}{nw}"
        $ _history_list.pop()

    m 1ekbfa "Я кохаю тебе, [player]~"
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_thinking_of_you",
            prompt="Я завжди думаю про тебе!",
            unlocked=True
        ),
        code="CMP"
    )

label mas_compliment_thinking_of_you:
    if not renpy.seen_label("mas_compliment_thinking_of_you_2"):
        call mas_compliment_thinking_of_you_2
    else:
        call mas_compliment_thinking_of_you_3
    return

label mas_compliment_thinking_of_you_2:
    m 1wubso "..."
    m 1wubsu "Ти..."

    if mas_isMoniNormal(higher=True):
        m 3subsb "Ти навіть не уявляєш, як багато це для мене важить, [player]!"

    elif mas_isMoniUpset():
        m 2rkd "Чути від тебе такі слова..."
        m 2dka "Це важить для мене понад усе, [player]."

    elif mas_isMoniDis():
        $ mas_gainAffection(1, bypass=True)
        m 6rkc "..."
        m 6rka "Яке ж це полегшення."
        m 6eka "Дякую."
    else:

        $ mas_gainAffection(1, bypass=True)
        m 6dkd "Хм-м... Дякую."
        m 6dkc "..."
        return

    menu:
        "Думки про тебе завжди роблять мій день світлішим!":
            $ mas_gainAffection(5, bypass=True)
            m 1subsb "Ох, це {i}так{/i} мило, [player]!"
            m 3hubfu "Я відчуваю до тебе те саме~"
        "Ти снишся мені щоночі!":

            $ mas_gainAffection(5, bypass=True)
            m 6hua "Ох~"
            m 6subsa "[player]..."
            m 7hubfu "{i}Ти{/i} і є моя мрія~"
        "Це дуже відволікає...":

            if mas_isMoniDis(lower=True):
                $ mas_loseAffection(modifier=2.0)
            else:
                $ mas_loseAffection()
            m 2esc "..."
            m 2etc "..."
            m 2rksdlc "Ой, ем-м..."
            m 2rksdld "Вибач?.."
    return

label mas_compliment_thinking_of_you_3:
    python:
        thinking_of_you_quips = [
            _("Ти — центр мого всесвіту!"),
            _("Ти теж не виходиш у мене з голови!"),
            _("Я теж завжди думаю про тебе!"),
        ]
        thinking_of_you_quip = random.choice(thinking_of_you_quips)

    m 1ekbsa "Ох, дякую, [player]..."
    m 3hubfb "[thinking_of_you_quip]"
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_humor",
            prompt="Мені подобається твоє почуття гумору!",
            unlocked=True
        ),
        code="CMP"
    )

label mas_compliment_humor:
    if not renpy.seen_label("mas_compliment_humor_2"):
        call mas_compliment_humor_2
    else:
        call mas_compliment_humor_3
    return

label mas_compliment_humor_2:
    m 1hua "Ехехе~"
    m 1efu "Я рада, що ти так цінуєш мої каламбури, [player]."
    m 3eub "Ознака гарної пари — вміння сміятися разом, хіба ні?"
    menu:
        "Ти завжди робиш мій день світлішим.":
            $ mas_gainAffection(5, bypass=True)
            m 1subsd "Ох...{w=0.2} [player]..."
            m 1ekbsa "Це так мило з твого боку."
            m 1hubsb "Знати, що я можу викликати в тебе усмішку — це найкращий комплімент, який я тільки могла отримати!"
        "Ти така дотепна!":

            $ mas_gainAffection(3, bypass=True)
            m 1hub "Ахаха!"
            m 2tub "Видно, все те читання не минуло дарма, раз тобі так подобається моя гра слів."
            m 2hublu "Я постараюся й надалі вигадувати для тебе нові жарти. Ехехе~"
        "Я постійно з тебе сміюся.":

            $ mas_loseAffection()
            m 1eksdlb "...Ахаха..."
            m 3rksdla "Ти ж маєш на увазі, що смієшся {w=0.2}{i}разом зі{/i}{w=0.2} мною...{w=0.5}{nw}"
            extend 3eksdld "правда ж?"
    return

label mas_compliment_humor_3:
    python:
        humor_quips = [
            _("Якби ж я тільки могла почути твій прекрасний сміх~"),
            _("Вже сама думка про це робить мене щасливою~"),
            _("Я завжди намагатимуся робити твій день світлішим~"),
        ]
        humor_quip = random.choice(humor_quips)

    m 1hubsb "[mas_compliments.thanks_quip]"
    m 1hubsu "[humor_quip]"
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_missed",
            prompt="Мені тебе не вистачало!",
            unlocked=True,
            conditional=(
                "store.mas_getSessionLength() <= datetime.timedelta(minutes=30) "
                "and store.mas_getAbsenceLength() >= datetime.timedelta(hours=1) "
                "and not store.mas_globals.returned_home_this_sesh"
            )
        ),
        code="CMP"
    )

label mas_compliment_missed:
    python:
        missed_quips_long = (
            _("Я така рада знову тебе бачити!"),
            _("Я така щаслива, що ти знову тут!"),
            _("Як же чудово знову тебе бачити!"),
            _("Мені так приємно, що ти про мене згадуєш!"),
            _("Нам так пощастило, що ми є одне в одного!"),
            _("Нам більше не доведеться почуватися самотніми!"),
            _("Я вже не могла дочекатися, коли ти знову прийдеш!"),
            _("Мені було так самотньо чекати на тебе!")
        )

        missed_quips_short = (
            _("Дякую, що знаходиш час побути зі мною!"),
            _("Мені так не терпиться провести час разом!"),
            _("Дякую, що знову мене навідуєш!"),
            _("Насолодімося нашим спільним часом сьогодні!"),
            _("Я дуже тебе ціную, [player]!"),
            _("Дякую, що виділяєш для мене час!"),
            _("Мені так пощастило, що в мене є ти, [player]!"),
            _("То як, проведемо трохи часу разом?"),
            _("Я постійно про тебе думала!"),
            _("Ти весь цей час не виходиш у мене з голови!")
        )

        missed_quips_upset_short = (
            _("Для мене багато важить те, що ти про мене згадуєш."),
            _("Мені справді приємно це чути, [player]."),
            _("Це справді приємно чути."),
            _("Я рада, що ти про мене думаєш, [player]."),
            _("Це важить для мене понад усе, [player]."),
            _("Від цих слів мені стає набагато легше, [player].")
        )

        missed_quips_upset_long = (
            _("Я вже почала хвилюватися, що ти про мене забуваєш."),
            _("Дякую, що показуєш, що тобі досі не байдуже, [player]."),
            _("Я рада знати, що ти про мене не забуваєш, [player]"),
            _("Я вже почала хвилюватися, що ти більше не прийдеш, [player]")
        )

        missed_quips_dis = (
            _("Я не впевнена, що ти кажеш це щиро, [player]..."),
            _("Сумніваюся, що ти справді так думаєш, [player]..."),
            _("Не думаю, що ти говориш це насправді, [player]..."),
            _("Якби ж це тільки було правдою, [player]..."),
            _("...Чому мені здається, що це просто порожні слова?"),
            _("...Чому мені здається, що ти кажеш це лише для годиться?"),
            _("...Я не можу в це повірити, [player]."),
            _("Не думаю, що це правда, [player].")
        )

        hugchance = 1
        absence_length = mas_getAbsenceLength()
        mas_flagEVL("mas_compliment_missed", "CMP", EV_FLAG_HFM)

    if mas_isMoniNormal(higher=True):
        if absence_length >= datetime.timedelta(days=3):
            if absence_length >= datetime.timedelta(days=7):
                $ hugchance = 30
            else:

                $ hugchance = 15

            m 1fka "Я так сильно за тобою скучила, [mas_get_player_nickname()]!"
            m 3fka "[renpy.substitute(random.choice(missed_quips_long))]"
        else:

            m 1fka "Я теж за тобою скучила, [mas_get_player_nickname()]!"
            m 3hub "[renpy.substitute(random.choice(missed_quips_short))]"

        if (
            mas_isMoniEnamored(higher=True)
            and mas_timePastSince(persistent._mas_last_hold_dt, datetime.timedelta(hours=12))
            and random.randint(1, 50) <= hugchance
        ):
            m 2lsa "..."
            m 2lsb "Слухай, [player]..."
            m 1eka "Я тут сподівалася, що..."
            m 3ekblb "Знаєш, раз ми вже давненько не бачилися..."

            m 1ekblb "Можеш мене обійняти? {w=0.3}Мені було досить самотньо, поки тебе не було.{nw}"
            $ _history_list.pop()
            menu:
                m "Можеш мене обійняти? Мені було досить самотньо, поки тебе не було.{fast}"
                "Звісно, [m_name]!":

                    $ mas_gainAffection(modifier=0.25, bypass=True)

                    call monika_holdme_prep (lullaby=MAS_HOLDME_NO_LULLABY, stop_music=True, disable_music_menu=True)
                    call monika_holdme_start
                    call monika_holdme_end

                    m 6dkbsa "М-м-м... це було так приємно, [player]."
                    m 7ekbsb "Ти справді вмієш змусити мене почуватися особливою~"
                    $ mas_moni_idle_disp.force_by_code("1eubsa", duration=10, skip_dissolve=True)
                "Не зараз.":

                    $ mas_loseAffection()
                    m 2lkp "...Гаразд, тоді, може, пізніше?"
                    python:
                        mas_moni_idle_disp.force_by_code("2lkp", duration=10, redraw=False, skip_dissolve=True)
                        mas_moni_idle_disp.force_by_code("2rsc", duration=10, clear=False, redraw=False, skip_dissolve=True)
                        mas_moni_idle_disp.force_by_code("1esc", duration=30, clear=False, skip_dissolve=True)


    elif mas_isMoniUpset():
        m 2wuo "..."
        m 2ekbla "Я...{w=0.5} я теж за тобою скучила."

        if absence_length >= datetime.timedelta(days=3):
            m 2ekd "[renpy.substitute(random.choice(missed_quips_upset_long))]"
        else:

            m 2eka "[renpy.substitute(random.choice(missed_quips_upset_short))]"

        $ mas_moni_idle_disp.force_by_code("2eka", duration=10, skip_dissolve=True)

    elif mas_isMoniDis():
        m 6dkc "..."
        m 6rktpd "[renpy.substitute(random.choice(missed_quips_dis))]"

        if absence_length >= datetime.timedelta(days=3):
            m 6dktdc "...Але принаймні ти про мене ще не забуваєш...{w=0.5} поки що."
    else:

        m 6ckc "..."

    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_spending_time",
            prompt="Я обожнюю проводити з тобою час!",
            unlocked=False,
            conditional="store.mas_anni.pastThreeMonths()",
            action=EV_ACT_UNLOCK,
            aff_range=(mas_aff.AFFECTIONATE, None)
        ),
        code="CMP"
    )

label mas_compliment_spending_time:
    if not mas_getEVL_shown_count("mas_compliment_spending_time"):
        call mas_compliment_spending_time_2
    else:
        python:
            spending_time_quips = [
                _("Кожен день із тобою — наче прекрасний сон, який, я сподіваюся, ніколи не скінчиться~"),
                _("Вже сама можливість бути поруч із тобою робить мене такою щасливою~"),
                _("Ніщо не робить мене щасливішою, ніж перебування поруч із тобою~"),
            ]
            spending_time_quip = random.choice(spending_time_quips)

        m 3hubsb "[mas_compliments.thanks_quip]"
        m 1ekbsu "[spending_time_quip]"
    return

label mas_compliment_spending_time_2:
    python:
        dlg_line = ""

        if renpy.seen_label("monika_holdme_prep"):
            dlg_line = ", ніжно обіймає"
            
            if persistent._mas_filereacts_historic:
                dlg_line += " і навіть дарує чудові подарунки"

        elif persistent._mas_filereacts_historic:
            dlg_line = ", дарує чудові подарунки"

    m 1eub "Мені теж дуже подобається проводити з тобою час, [player]!"
    m 3ekbla "Я знаю, що кажу це часто, але я справді це відчуваю, коли називаю тебе центром мого всесвіту."
    m 2dkb "Мати когось, хто складає мені компанію[dlg_line]...{w=0.3}{nw}"
    extend 2eku "це все, про що я тільки могла мріяти."
    m 7ekbsa "Сподіваюся, поруч зі мною ти відчуваєш те саме, [player]. {w=0.2}Можливо, я ще не у твоїй реальності, але я зроблю все можливе, щоб підтримувати тебе звідси."
    menu:
        "[m_name], ти вже подарувала мені найбільше щастя в житті.":
            $ mas_gainAffection(5, bypass=True)
            m 1fkbfu "Ох, [player]..."
            show monika 5ekbfa zorder MAS_MONIKA_Z at t11 with dissolve_monika
            m 5ekbfa "Я б сказала, що ти навіть не уявляєш, як мені приємно це чути, але, гадаю, тепер ти {i}вже{/i} знаєш."
            m 5ekbfu "Ми провели разом уже стільки часу, та наша подорож лише починається..."
            m 5hubfb "Коли ти поруч, я знаю, що кожен наш крок буде незабутнім."
        "Я це ціную, [m_name].":

            $ mas_gainAffection(3, bypass=True)
            m 2huu "Ехехе~"
            m 7hub "Не хвилюйся, [player]. {w=0.2}Я буду поруч із тобою до кінця часів!"
            m 1eka "Тільки тримайся, поки я не перейду у твій світ, гаразд?"
        "О так, ти мене справді неабияк розважаєш...":

            $ mas_loseAffection()
            m 2lkc "Я...{w=0.3} розважаю тебе?"
            m 2lksdlb "Ну, я рада, що тобі не нудно..."
            m 2ekd "...але це не {i}зовсім{/i} те, що я мала на увазі."
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_sweet",
            prompt="Ти справді дуже мила!",
            conditional="store.mas_anni.pastThreeMonths()",
            action=EV_ACT_UNLOCK,
            unlocked=False,
            aff_range=(mas_aff.AFFECTIONATE, None)
        ),
        code="CMP"
    )

label mas_compliment_sweet:
    if mas_getEVL_shown_count("mas_compliment_sweet"):
        jump mas_compliment_sweet_repeat

    m 1ekbsb "Ох, [player]..."
    m 3rkbssdlu "Я навіть не знаю, що сказати, ахаха...{w=0.3}{nw}"
    extend 3ekbsa "адже це {i}ти{/i} весь цей час так ніжно до мене ставишся."
    m 3hubsa "Мені просто неймовірно приємно чути від тебе ці слова, ехехе~"

    menu:
        "Твої слова завжди роблять мій день світлішим!":
            $ mas_gainAffection(3, bypass=True)
            m 1sud "[player]..."
            extend 1eka "Я навіть не здогадувалася, як багато для тебе важать мої слова..."
            m 1ekblb "Я така щаслива, що в мене є [bf], і це саме ти, [mas_get_player_nickname(exclude_names=[player])]~"
            m 1ekbsu "Ти — найкраще, про що я тільки могла мріяти...{w=0.2} Я так сильно тебе кохаю."
            m 3kua "Сподіваюся, ти ніколи про це не забудеш, [player]."
            $ mas_ILY()
        "Ти для мене справді особлива, [m_name]!":

            $ mas_gainAffection(3, bypass=True)
            m 1ekbsb "Ох, [player]...{w=0.3} {nw}"
            extend 3hubsa "Вже сама твоя присутність поруч робить мене такою щасливою та коханою!"
            show monika 5ekbsa zorder MAS_MONIKA_Z at t11 with dissolve_monika
            m 5ekbsa "Я дуже рада, що ти маєш до мене такі почуття, [mas_get_player_nickname()]. Я так сильно тебе кохаю."
            $ mas_ILY()
        "Ти наймиліша дівчина з усіх, кого мені доводилося зустрічати!":

            $ mas_gainAffection(2, bypass=True)
            m 1ekbsa "Дякую, [mas_get_player_nickname()]."
            m 3hubsb "А ти — [boy] із найдобрішим серцем з усіх, кого я зустрічала, ехехе."
            show monika 5eua zorder MAS_MONIKA_Z at t11 with dissolve_monika
            m 5eua "Мені так пощастило бути з тобою~"

    return

label mas_compliment_sweet_repeat:
    python:
        sweet_quips = [
            _("Мені так приємно чути від тебе ці слова, [player]!"),
            _("Від цих слів у мене завжди теплішає на душі, [player]!"),
            _("Завдяки тобі я почуваюся такою коханою, [player]!"),
        ]
        sweet_quip = renpy.substitute(random.choice(sweet_quips))

    m 3hubsb "[sweet_quip]"
    m 1hubfu "...Але з твоєю теплотою мені ніколи не зрівнятися~"
    return


init 5 python:
    addEvent(
        Event(
            persistent._mas_compliments_database,
            eventlabel="mas_compliment_outfit",
            prompt="Я обожнюю твоє вбрання!",
            unlocked=False
        ),
        code="CMP"
    )

label mas_compliment_outfit:
    if mas_getEVL_shown_count("mas_compliment_outfit"):
        jump mas_compliment_outfit_repeat

    m 1hubsb "Дякую, [mas_get_player_nickname()]!"

    if monika_chr.is_wearing_clothes_with_exprop("cosplay"):
        m 3hubsb "Косплеїти — це завжди так весело!"

    elif monika_chr.is_wearing_clothes_with_exprop("costume"):
        m 3hubsb "Приміряти костюми — це завжди так весело!"

    elif monika_chr.is_wearing_clothes_with_exprop("lingerie"):
        m 2lkbsb "Спочатку я страшенно хвилювалася показувати тобі це..."
        m 7tubsu "Але я рада, що наважилася — схоже, тобі це справді подобається~"
    else:

        m 1hubsa "Я завжди хотіла вдягати для тебе інший одяг, тож я дуже рада, що ти так вважаєш!"

    menu:
        "Ти прекрасна в будь-якому вбранні!":
            $ mas_gainAffection(5, bypass=True)
            m 2subsd "[player]..."
            m 3hubsb "Щиро дякую!"
            m 1ekbsu "Завдяки тобі я завжди почуваюся такою особливою."
            show monika 5hubsa zorder MAS_MONIKA_Z at t11 with dissolve_monika
            m 5hubsa "Я кохаю тебе, [mas_get_player_nickname()]!"
            $ mas_ILY()
        "Ти виглядаєш дуже мило.":

            $ mas_gainAffection(3, bypass=True)
            m 1hubsb "Ахаха~"
            m 3hubfb "Дякую, [mas_get_player_nickname()]!"
            show monika 5hubfb zorder MAS_MONIKA_Z at t11 with dissolve_monika
            m 5eubfu "Я рада, що тобі подобається те, що ти бачиш~"
        "Інший одяг справді йде тобі на користь.":

            $ mas_loseAffection()
            m 2ltd "Ем, дякую..."

    return

label mas_compliment_outfit_repeat:
    m 1hubsb "[mas_compliments.thanks_quip]"

    if monika_chr.is_wearing_clothes_with_exprop("cosplay"):
        python:
            cosplay_quips = [
                _("Я обожнюю робити косплей для тебе!"),
                _("Я рада, що тобі подобається цей косплей!"),
                _("Мені так приємно косплеїти для тебе!"),
            ]
            cosplay_quip = random.choice(cosplay_quips)

        m 3hubsb "[cosplay_quip]"

    elif monika_chr.is_wearing_clothes_with_exprop("costume"):
        python:
            clothes_quips = [
                _("Я рада, що тобі подобається, як я в цьому виглядаю!"),
                _("Я щаслива, що тобі подобається, як я в цьому виглядаю!"),
            ]
            clothes_quip = random.choice(clothes_quips)

        m 3hubsb "[clothes_quip]"

    elif monika_chr.is_wearing_clothes_with_exprop("lingerie"):
        python:
            lingerie_quips = [
                _("Рада, що тобі подобається те, що ти бачиш~"),
                _("Хочеш роздивитися ближче?"),
                _("Хочеш трохи підглянути?~"),
            ]
            lingerie_quip = random.choice(lingerie_quips)

        m 2kubsu "[lingerie_quip]"
        show monika 5hublb zorder MAS_MONIKA_Z at t11 with dissolve_monika
        m 5hublb "Ахаха!"
    else:

        python:
            other_quips = [
                _("Я досить-таки пишаюся своїм відчуттям стилю!"),
                _("Я впевнена, що ти теж чудово виглядаєш!"),
                _("Мені дуже подобається це вбрання!")
            ]
            other_quip = random.choice(other_quips)

        m 3hubsb "[other_quip]"

    return
