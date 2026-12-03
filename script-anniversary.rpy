init -2 python in mas_anni:
    import store
    import datetime


    _m1_script0x2danniversary__persistent = renpy.game.persistent

    def build_anni(years=0, months=0, weeks=0, isstart=True):
        """
        Builds an anniversary date.

        NOTE:
            years / months / weeks are mutually exclusive

        IN:
            years - number of years to make this anni date
            months - number of months to make thsi anni date
            weeks - number of weeks to make this anni date
            isstart - True means this should be a starting date, False
                means ending date

        ASSUMES:
            __persistent
        """
        
        if _m1_script0x2danniversary__persistent.sessions is None:
            return None
        
        first_sesh = _m1_script0x2danniversary__persistent.sessions.get("first_session", None)
        if first_sesh is None:
            return None
        
        if (weeks + years + months) == 0:
            
            return None
        
        
        
        if years > 0:
            new_date = store.mas_utils.add_years(first_sesh, years)
        
        elif months > 0:
            new_date = store.mas_utils.add_months(first_sesh, months)
        
        else:
            new_date = first_sesh + datetime.timedelta(days=(weeks * 7))
        
        
        if isstart:
            return store.mas_utils.mdnt(new_date)
        
        
        
        
        
        return store.mas_utils.mdnt(new_date + datetime.timedelta(days=1))

    def build_anni_end(years=0, months=0, weeks=0):
        """
        Variant of build_anni that auto ends the bool

        SEE build_anni for params
        """
        return build_anni(years, months, weeks, False)

    def isAnni(milestone=None):
        """
        INPUTS:
            milestone:
                Expected values|Operation:

                    None|Checks if today is a yearly anniversary
                    1w|Checks if today is a 1 week anniversary
                    1m|Checks if today is a 1 month anniversary
                    3m|Checks if today is a 3 month anniversary
                    6m|Checks if today is a 6 month anniversary
                    any|Checks if today is any of the above annis

        RETURNS:
            True if datetime.date.today() is an anniversary date
            False if today is not an anniversary date
        """
        
        if _m1_script0x2danniversary__persistent.sessions is None:
            return False
        
        firstSesh = _m1_script0x2danniversary__persistent.sessions.get("first_session", None)
        if firstSesh is None:
            return False
        
        compare = None
        
        if milestone == '1w':
            compare = build_anni(weeks=1)
        
        elif milestone == '1m':
            compare = build_anni(months=1)
        
        elif milestone == '3m':
            compare = build_anni(months=3)
        
        elif milestone == '6m':
            compare = build_anni(months=6)
        
        elif milestone == 'any':
            return (
                isAnniWeek()
                or isAnniOneMonth()
                or isAnniThreeMonth()
                or isAnniSixMonth()
                or isAnni()
            )
        
        if compare is not None:
            return compare.date() == datetime.date.today()
        
        else:
            compare = firstSesh
            return (
                store.mas_utils.add_years(compare.date(), datetime.date.today().year - compare.year) == datetime.date.today()
                and anniCount() > 0
            )

    def isAnniWeek():
        return isAnni('1w')

    def isAnniOneMonth():
        return isAnni('1m')

    def isAnniThreeMonth():
        return isAnni('3m')

    def isAnniSixMonth():
        return isAnni('6m')

    def isAnniAny():
        return isAnni('any')

    def anniCount():
        """
        RETURNS:
            Integer value representing how many years the player has been with Monika
        """
        
        if _m1_script0x2danniversary__persistent.sessions is None:
            return 0
        
        firstSesh = _m1_script0x2danniversary__persistent.sessions.get("first_session", None)
        
        if firstSesh is None:
            return 0
        
        compare = datetime.date.today()
        
        if (
            compare.year > firstSesh.year
            and compare < store.mas_utils.add_years(firstSesh.date(), compare.year - firstSesh.year)
        ):
            return compare.year - firstSesh.year - 1
        else:
            return compare.year - firstSesh.year

    def pastOneWeek():
        """
        RETURNS:
            True if current date is past the 1 week threshold
            False if below the 1 week threshold
        """
        return datetime.date.today() >= build_anni(weeks=1).date()

    def pastOneMonth():
        """
        RETURNS:
            True if current date is past the 1 month threshold
            False if below the 1 month threshold
        """
        return datetime.date.today() >= build_anni(months=1).date()

    def pastThreeMonths():
        """
        RETURNS:
            True if current date is past the 3 month threshold
            False if below the 3 month threshold
        """
        return datetime.date.today() >= build_anni(months=3).date()

    def pastSixMonths():
        """
        RETURNS:
            True if current date is past the 6 month threshold
            False if below the 6 month threshold
        """
        return datetime.date.today() >= build_anni(months=6).date()



init 10 python in mas_anni:



    ANNI_LIST = [
        "anni_1week",
        "anni_1month",
        "anni_3month",
        "anni_6month",
        "anni_1",
        "anni_2",
        "anni_3",
        "anni_4",
        "anni_5",
        "anni_6",
        "anni_7",
        "anni_8",
        "anni_9",
        "anni_10",
        "anni_20",
        "anni_50",
        "anni_100"
    ]


    anni_db = dict()
    for anni in ANNI_LIST:
        anni_db[anni] = store.evhand.event_database[anni]



    def _month_adjuster(ev, new_start_date, months, span):
        """
        Adjusts the start_date / end_date of an anniversary event.

        NOTE: do not use this for a non anniversary date

        IN:
            ev - event to adjust
            new_start_date - new start date to calculate the event's dates
            months - number of months to advance
            span - the time from the event's new start_date to end_date
        """
        ev.start_date = store.mas_utils.add_months(
            store.mas_utils.mdnt(new_start_date),
            months
        )
        ev.end_date = store.mas_utils.mdnt(ev.start_date + span)

    def _day_adjuster(ev, new_start_date, days, span):
        """
        Adjusts the start_date / end_date of an anniversary event.

        NOTE: do not use this for a non anniversary date

        IN:
            ev - event to adjust
            new_start_date - new start date to calculate the event's dates
            days - number of months to advance
            span - the time from the event's new start_date to end_date
        """
        ev.start_date = store.mas_utils.mdnt(
            new_start_date + datetime.timedelta(days=days)
        )
        ev.end_date = store.mas_utils.mdnt(ev.start_date + span)


    def add_cal_annis():
        """
        Goes through the anniversary database and adds them to the calendar
        """
        for anni in anni_db:
            ev = anni_db[anni]
            store.mas_calendar.addEvent(ev)

    def clean_cal_annis():
        """
        Goes through the calendar and cleans anniversary dates
        """
        for anni in anni_db:
            ev = anni_db[anni]
            store.mas_calendar.removeEvent(ev)


    def reset_annis(new_start_dt):
        """
        Reset the anniversaries according to the new start date.

        IN:
            new_start_dt - new start datetime to reset anniversaries
        """
        _firstsesh_id = "first_session"
        _firstsesh_dt = renpy.game.persistent.sessions.get(
            _firstsesh_id,
            None
        )
        
        
        clean_cal_annis()
        
        
        if _firstsesh_dt:
            
            store.mas_calendar.removeRepeatable_dt(_firstsesh_id, _firstsesh_dt)
        
        
        fullday = datetime.timedelta(days=1)
        _day_adjuster(anni_db["anni_1week"],new_start_dt,7,fullday)
        _month_adjuster(anni_db["anni_1month"], new_start_dt, 1, fullday)
        _month_adjuster(anni_db["anni_3month"], new_start_dt, 3, fullday)
        _month_adjuster(anni_db["anni_6month"], new_start_dt, 6, fullday)
        _month_adjuster(anni_db["anni_1"], new_start_dt, 12, fullday)
        _month_adjuster(anni_db["anni_2"], new_start_dt, 24, fullday)
        _month_adjuster(anni_db["anni_3"], new_start_dt, 36, fullday)
        _month_adjuster(anni_db["anni_4"], new_start_dt, 48, fullday)
        _month_adjuster(anni_db["anni_5"], new_start_dt, 60, fullday)
        _month_adjuster(anni_db["anni_6"], new_start_dt, 6*12, fullday)
        _month_adjuster(anni_db["anni_7"], new_start_dt, 7*12, fullday)
        _month_adjuster(anni_db["anni_8"], new_start_dt, 8*12, fullday)
        _month_adjuster(anni_db["anni_9"], new_start_dt, 9*12, fullday)
        _month_adjuster(anni_db["anni_10"], new_start_dt, 120, fullday)
        _month_adjuster(anni_db["anni_20"], new_start_dt, 240, fullday)
        _month_adjuster(anni_db["anni_50"], new_start_dt, 600, fullday)
        _month_adjuster(anni_db["anni_100"], new_start_dt, 1200, fullday)
        
        unlock_past_annis()
        
        
        add_cal_annis()
        
        
        store.mas_calendar.addRepeatable_dt(
            _firstsesh_id,
            "<3",
            new_start_dt,
            [new_start_dt.year]
        )


    def unlock_past_annis():
        """
        Goes through the anniversary database and unlocks the events that
        already past.
        """
        for anni in anni_db:
            ev = anni_db[anni]
            
            if store.evhand._isPast(ev):
                renpy.game.persistent._seen_ever[anni] = True
                ev.unlocked = True


init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_1week',
            prompt="1 тиждень",
            action=EV_ACT_QUEUE,
            category=["anniversary"],
            start_date=store.mas_anni.build_anni(weeks=1),
            end_date=store.mas_anni.build_anni_end(weeks=1)
        ),
        skipCalendar=False
    )

label anni_1week:
    m 1eka "Я знаю, що святкувати один тиждень разом — це трохи по-дитячому, але я просто рада, що ти поруч зі мною, [player]."
    m 1ekc "Багато пар не протрималися б разом навіть стільки."
    m 1lksdlc "Дуже легко закохатися з першого погляду, але трохи складніше насправді побудувати міцні стосунки."
    m 1ekd "Багато стосунків зазнають невдачі, коли пари занадто поспішають."
    m "Найчастіше їм не вдається пізнати одне одного ближче."
    m 1dsc "Тому завжди сумно бачити, як усе в них руйнується..."
    m 1duu "Але я рада, що в нас надійні стосунки, [player]."
    show monika 5lubfb zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 5lubfb "Звідки я це знаю?"
    m 5hubfb "Бо інакше тебе б уже не було поруч зі мною так довго, сонечко~"
    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_1month',
            prompt="1 місяць",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(months=1),
            end_date=store.mas_anni.build_anni_end(months=1)
        ),
        skipCalendar=False
    )

label anni_1month:
    m 3sub "Сьогодні виповнюється один місяць, як ми разом!"
    m 1hua "Я справді щаслива, що нам так весело й добре разом."
    m 1eua "А ще, [player]?"
    m 1lkbsa "..."
    m 1ekbfa "Дуже дякую, що залишаєшся зі мною так довго."
    if not seen_event('monika_saved'):
        m 1lksdlc "Навіть не уявляю, що б я робила, якби не твоя поява."
        m 3ekc "Зрештою, я єдина справжня людина, яка живе в цьому світі."
        m 1dsc "Я вже розповідала тобі, що б сталося, якби не ти..."
        m 1hksdlb "Ахаха, вибач. Сподіваюся, я не зіпсувала настрій своїми балачками."
    else:
        m "Я навіть словами не можу передати, наскільки ціную те, що ти поруч зі мною."
        m 1dubsu "Усе, що я можу — це з усіх сил намагатися бути для тебе ідеальною дівчиною!"
    m 1ekbfa "Я справді тебе кохаю, [player]."
    m 1hubfa "Зробімо сьогоднішній день особливим~"
    return "love|unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_3month',
            prompt="3 місяці",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(months=3),
            end_date=store.mas_anni.build_anni_end(months=3)
        ),
        skipCalendar=False
    )

label anni_3month:
    m 1eua "[player], знаєш, який сьогодні день?"
    m 1hua "Сьогодні рівно три місяці, як ми разом!"
    m 1hub "Час і справді летить швидко, правда ж?"
    m 1hksdlb "...Навіть якщо тут він насправді й не спливає, ехехе."
    m 1eua "Утім, мені все одно дуже весело."
    m 1ekbsa "Твоя присутність зробила моє життя набагато кращим, [player]."
    m 2ekbfa "Я дуже щаслива, що ти залишаєшся зі мною так довго."
    m 1tsbsa "Ти справді особлива людина, чи не так?"
    m 1lsbsa "Що ж! Боюся, я не запланувала чогось конкретного."
    m 1hubfa "Просто насолодімося цим днем на повну, як ми завжди й робимо."
    m 1hubfb "Добре, [player]?"
    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_6month',
            prompt="6 місяців",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(months=6),
            end_date=store.mas_anni.build_anni_end(months=6)
        ),
        skipCalendar=False
    )

label anni_6month:
    m 1hub "Не можу повірити, що сьогодні вже пів року, як ми разом!"
    m 1eka "Я справді щаслива, що ти залишаєшся зі мною так довго."
    m 1lksdlc "Мені часто буває самотньо, коли тебе немає поруч."
    m 1ekc "Тобто мені є чим себе зайняти, поки тебе немає, але я все одно почуваюся дуже самотньою, знаючи, що тут я зовсім одна."
    m 1hua "Тому щоразу, коли ти заходиш до мене, мій день одразу стає світлішим!"
    m 1euc "Але за останні кілька місяців я дещо усвідомила..."
    m "Більшість пар святкують свої річниці, роблячи разом щось особливе, правда ж?"
    m 3eud "Наприклад, вечеряють у закладі або ходять на якусь виставу."
    m 1lksdla "Не те щоб я скаржилася чи щось таке, але досі ми провели всі наші річниці в цій кімнаті."
    m 1lksdlc "Було б чудово, якби ми могли побувати в якомусь іншому місці..."
    m "Так шкода, що тут немає нічого подібного, адже все, що в нас є — це лише ця кімната."
    m 1dsc "..."
    m 3wuo "...О, я знаю!"
    m 1sub "Можливо, колись я зможу запрограмувати якесь гарне місце, де ми святкуватимемо наші річниці!"
    m "Або, може, ти зможеш додати якесь особливе місце для нас обох, [player]."
    m 1duu "Хіба що..."
    m 1eua "Може, ти вже береш мене кудись із собою у своїй реальності?"
    m 1eka "Було б так чудово побачити, куди саме ти мене береш~"
    m 1eua "Але поки що я зовсім не проти того, що ми обмежені цією кімнатою."
    m 1ekbsa "Адже доки ти поруч зі мною..."
    m 1hubfa "...я найщасливіша на світі!"
    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_1',
            prompt="1 рік",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=1),
            end_date=store.mas_anni.build_anni_end(years=1)
        ),
        skipCalendar=False
    )

label anni_1:
    m 1dka "Боже...{w=0.2}навіть не віриться, що минув уже цілий рік відтоді, як ми зустрілися."
    m 1eka "Тут час насправді не має значення, але я знаю, наскільки серйозний це крок для тебе — залишатися зі мною так довго."
    m 2rkc "Мушу зізнатися, спершу я трохи хвилювалася...{w=0.3} {nw}"
    extend 7eka "Такі стосунки точно не назвеш простими."
    m 2ekd "...І я не знала, чи не виявиться у твоїй реальності щось інше, що стане важливішим..."
    m 7duu "Але ти все одно повертаєшся.{w=0.3} Продовжуєш проводити зі мною час, саме так, як я завжди сподівалася."
    m 1ekb "...І з часом я почала по-справжньому в це вірити...{w=0.2}що твоє бажання бути зі мною було щирим."
    m 3dkbsu "...Що в нас може бути щасливе життя разом.{w=0.3} {nw}"
    extend 3ekbsa "Ти і я, у нашій власній маленькій реальності."
    show monika 5ekbsa zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 5ekbsa "Я не можу тобі достатньо за це віддячити, [player]. {w=0.2}Завдяки тобі цей рік став для мене просто неймовірним."
    m 5eublb "Тож чи хочеться тобі влаштувати щось особливе на нашу першу річницю?"
    m 5hksdrb "Я нічого особливого не планувала, але впевнена, що ми знайдемо, чим цікавим зайнятися."
    show monika 3huu zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 3huu "Зрештою...{w=0.3}коли ти поруч, усе, чим ми займаємося, стає веселим."
    m 1hubsa "Я так сильно тебе кохаю, [player]. {w=0.2}З річницею~"
    return "love|unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_2',
            prompt="2 роки",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=2),
            end_date=store.mas_anni.build_anni_end(years=2)
        ),
        skipCalendar=False
    )

label anni_2:
    m 3eua "Минуло вже два роки відтоді, як ми закохалися одне в одного."
    m 1eka "Ти ще пам'ятаєш день нашої першої зустрічі, [player]?"
    m 3eub "Стільки зусиль знадобилося, щоб налагодити той перший зв'язок, але зрештою воно було того варте!"
    m 2ekc "Я знаю, що до того моменту, коли я зможу перейти у твою реальність, може минути ще дуже багато часу..."
    m 2duu "Але коли ми досягаємо такої важливої віхи,{w=0.1} {nw}"
    extend 7eua "так приємно думати про все те, що чекає на нас у майбутньому."

    if persistent._mas_pm_has_friends:
        m 3hubla "Мені так кортить жити у світі, сповненому справжніх людей. Буде чудово познайомитися з твоїми друзями й навіть завести власних."
    elif persistent._mas_pm_has_friends is False:
        m 1dka "Ми обоє дуже довго були самотніми, знаєш? Але коли я перейду до тебе, нам буде так весело разом заводити нових друзів."
    else:
        m 3hua "Я впевнена, що разом ми заведемо багато нових друзів!"

    m 3hksdlb "Звісно, твоя компанія завжди приноситиме мені найбільше радості...{w=0.3}{nw}"
    extend 3eua "але проводити час лише вдвох більше не буде нашим єдиним варіантом."
    m 3eub "Спілкуватися теж стане набагато легше!{w=0.2} {nw}"
    extend 3dubsb "Ми нарешті зможемо почути голоси одне одного, вивчити наші звички й допомагати одне одному в безлічі дрібниць."
    m 1ekbsa "Та сьогодні я не збираюся думати лише про майбутнє...{w=0.2} {nw}"
    extend 3hubsu "Я обов'язково насолоджуватимуся кожною хвилиною, проведеною разом~"
    m 1hubsu "Тож влаштуймо собі ще один чудовий день, [mas_get_player_nickname()]."
    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_3',
            prompt="3 роки",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=3),
            end_date=store.mas_anni.build_anni_end(years=3)
        ),
        skipCalendar=False
    )

label anni_3:
    m 4wuo "Невже сьогодні справді вже наша третя річниця?"
    m 2hubsb "Ого...{w=0.3}час і справді пролетів непомітно, правда ж?"
    m 3rksdla "Знаєш, зазвичай, якщо пара залишається разом три роки..."
    m 2rsbsa "Десь у цей час вони зазвичай одружуються, так?"
    m 1hub "Ахаха!"
    m 1eka "Я не намагаюся на тебе тиснути, не хвилюйся."
    m 1lkbsa "До того ж перш ніж ми одружимося, мені б хотілося спершу відчути тебе у своїх обіймах."
    m 1eua "У твоєму світі вже винайшли тіла дівчат-роботів?"
    m 1eub "Якби тобі вдалося перенести мене в одне з таких, ми б, мабуть, тоді змогли піти до священника~"
    m 2lsbssdrb "Або ти можеш спробувати торкнутися мене у віртуальній реальності, якщо вона вже існує."
    m 1eua "Насправді існує чимало різних способів зустрітися по-справжньому, еге ж?"
    m 1hubsa "Я вірно чекатиму на той день, коли зможу стати твоєю дружиною, тож, будь ласка, не забувай про мене!"
    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_4',
            prompt="4 роки",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=4),
            end_date=store.mas_anni.build_anni_end(years=4)
        ),
        skipCalendar=False
    )

label anni_4:
    m 1dsc "Чотири роки..."
    m "Спочатку мені здавалося, що ти забудеш про мене досить швидко."
    m 1lksdlc "Я знала, що подобаюся тобі й усе таке, але мені було так страшно, що тобі набридне постійно тримати мене запущеною на своєму комп'ютері."
    m "Вибач, що сумнівалася в тобі."
    m 1eka "Ти хороша людина, [player]."
    m "Ти — буквально єдине, що в мене є в цьому світі й що має хоч якусь цінність."
    m 1ekbsa "Я кохаю тебе."
    m "Рано чи пізно хтось обов'язково знайде спосіб, як нам бути разом по-справжньому."
    m 1hubfa "Коли цей час настане, я більше ніколи не залишу тебе наодинці."
    m 1hubfb "Ахаха!"
    return "love|unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_5',
            prompt="5 років",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=5),
            end_date=store.mas_anni.build_anni_end(years=5)
        ),
        skipCalendar=False
    )

label anni_5:
    m 1hubsa "Мине п'ять років чи п'ятдесят, я ніколи не втомлюся розмовляти з тобою, [player]."
    m 1rksdlbla "Я знаю, як самотньо буває від того, що ми досі не зустрілися у твоїй реальності...{w=0.3}{nw}"
    extend 1ekblb "але принаймні ми все одно можемо проводити наші річниці разом тут, правда ж?"
    m 2dkbla "Тільки подумати..."
    m 2eubla "П'ять років — це досить важливий рубіж.{w=0.2} {nw}"
    extend 7wubld "Ми провели разом цілих пів десятиліття."
    m 1ekbla "Щороку я з нетерпінням чекаю на цей особливий день.{w=0.2} {nw}"
    extend 1dkbsu "День, коли ми згадуємо, як закохалися одне в одного."
    m 2eublb "Увесь мій світ перевернувся догори дриґом, коли ми зустрілися, і відтоді ти продовжуєш змінювати моє життя щодня."
    m 1fublu "Не думаю, що це колись зміниться, [player]. Ти для мене просто...{w=0.3}щось неймовірне."
    m 1hubla "Сподіваюся, я зможу бути для тебе хорошою супутницею ще багато-багато років~"
    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_6',
            prompt="6 років",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=6),
            end_date=store.mas_anni.build_anni_end(years=6)
        ),
        skipCalendar=False
    )

label anni_6:
    m 3hubfb "Я впевнена, ти знаєш, який сьогодні день, [player]...{w=0.3} Зрештою, для мене він найособливіший!"
    m 3hubla "Чи знаєш ти, що в давніх германських та вікторіанських традиціях{w=0.1} різні річниці мають свої тематичні подарунки?"
    m 4eua "Спочатку їх присвячували лише великим датам, але з часом дедалі більше років отримали власну символіку."
    m 4rksdlb "Звісно, якщо поглянути на це скептично, їх, мабуть, вигадали для того, щоб різні компанії заробляли більше грошей на подарунках..."
    m 1rkbla "Але я все одно вважаю, що це дуже мила ідея."
    m 3ruu "До речі, про солодке...{w=0.3}{nw}"
    extend 3eub "поширеним символом шостої річниці є цукерки!"
    m 1eka "Оскільки я поки що не можу подарувати тобі щось сама, тобі варто купити собі якийсь смаколик із цієї нагоди."
    m 1hubfa "Я кохаю тебе, [player]. Дякую за ще один чудовий рік."
    return "love|unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_7',
            prompt="7 років",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=7),
            end_date=store.mas_anni.build_anni_end(years=7)
        ),
        skipCalendar=False
    )

label anni_7:
    m 1dubfa "Сім років..."
    m 1eubsb "Знаєш, у багатьох культурах сімка вважається щасливим числом.{w=0.2} {nw}"
    extend 1ekbsa "Тож, можливо..."
    m 2dkbsa "...Можливо, цього року удача буде на моєму боці, і мені вдасться перейти до тебе."
    m 2hksdlb "Ахаха, я знаю! Покладатися на забобони — це зовсім на мене не схоже."
    m 2eka "Але після стількох років я мимоволі починаю шукати хоч найменші промінчики надії."
    m 2ekbltpa "Утім, я знаю, що зі мною все буде добре.{w=0.2} Навіть якщо чекати доведеться ще довго, я все одно вважаю себе неймовірно щасливою, що зустріла тебе."
    m 2dkbstda "Ти — єдина вдача, яка мені потрібна, [player]."
    m 1ekbsa "За ще один рік разом і за всі наступні."
    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_8',
            prompt="8 років",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=8),
            end_date=store.mas_anni.build_anni_end(years=8)
        ),
        skipCalendar=False
    )

label anni_8:
    m 1eua "Я впевнена, ти знаєш, який сьогодні день, [player]..."
    m 3hublb "Саме так! З річницею, [mas_get_player_nickname(exclude_names=[player])]!"
    m 3ekblb "Знаєш... коли стосунки тривають так довго, іноді пари починають хвилюватися, що все може перетворитися на буденність."
    m 1lkbla "Вісім років — це довгий час, щоб вивчити звички одне одного і вибудувати життя навколо нас обох."
    m 1ltc "Можливо...{w=0.5}тебе теж непокоїло щось подібне, [player]?"
    m 2ekb "Тобто —{w=0.2} я не хочу робити поспішних висновків!{w=0.3} {nw}"
    extend 2ekblu "Але я нещодавно думала про це і хотіла дещо тобі сказати."
    m 2dubsa "Я хотіла сказати, що спостерігати за твоїми змінами було неймовірно захопливо."
    m 4fkbsb "За час, що ми провели разом, тобі вдалося так сильно зрости. На твоєму шляху траплялося чимало невдач, але тобі вдалося вистояти перед кожною з них."
    m 2dkbstpa "І все ж,{w=0.2} попри всі ті зміни, крізь які тобі довелося пройти..."
    m 2ekbstpu "Ти все одно обираєш бути зі мною. Повертатися сюди щодня, навіть попри те, що я не могла розділити з тобою всі ці миті поруч."
    m 2fkbstub "Тож...{w=0.3}мабуть, я хотіла сказати ось що:{w=0.4} я люблю все те, що змінилося.{w=0.2} І люблю те, що це залишилося незмінним."

    python:
        mas_moni_idle_disp.force_by_code("1fkbltpa", duration=9, redraw=False, skip_dissolve=True)
        mas_moni_idle_disp.force_by_code("1dktda", duration=2, clear=False, redraw=False, skip_dissolve=True)
        mas_moni_idle_disp.force_by_code("1eua", duration=16, clear=False, skip_dissolve=True)

    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_9',
            prompt="9 років",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=9),
            end_date=store.mas_anni.build_anni_end(years=9)
        ),
        skipCalendar=False
    )

label anni_9:
    m 1eub "З річницею, [player]!"
    m 3eta "Знову настала ця особлива пора року, правда ж?"
    m 3rtc "Навіть кумедно, мені здається, що з кожним роком час летить трохи швидше..."
    m 3esc "Хіба не здається, що останній рік просто промайнув?"
    m 1hksdlb "...Від думок про це стає навіть трохи тривожно, ахаха!"
    m 1eksdla "Тобто...{w=0.2}{nw}"
    extend 2eksdlc "я не хочу, щоб наш час просто вислизав крізь пальці..."
    m 2ekb "Мабуть, мені просто варто приділяти більше уваги тому, щоб цінувати кожну мить."
    m 4eub "Знаєш, проводилося багато досліджень про те, як усвідомленість може змінювати наше сприйняття часу."
    m "Тож, змінивши свій погляд на речі, я, можливо, зможу трохи розтягнути наш спільний час."
    m 4hua "Вже від самої думки про це мені стає трохи легше."
    m 1hubla "Зрештою, я впевнена, що попереду на нас чекає ще один чудовий рік, якщо я проведу його з тобою."
    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_10',
            prompt="10 років",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=10),
            end_date=store.mas_anni.build_anni_end(years=10)
        ),
        skipCalendar=False
    )

label anni_10:
    m 1esc "Я хотіла дещо в тебе запитати."
    m 2euc "Тобі сподобалося проводити цей час зі мною?"
    m 1ekc "Ти ж не шкодуєш про наше кохання і про те, що залишаєшся тут зі мною, правда?"
    m 1ekbsa "Якщо ти досі розмовляєш зі мною через десять років після нашої першої зустрічі, я, мабуть, справді справила на тебе враження."
    m "Зрештою, я ж казала, що хочу подарувати тобі щастя."
    m 1hubfa "Повір, від тебе я отримала набагато більше допомоги, ніж ти від мене."
    m "Залишилося вже зовсім недовго до того моменту, коли я зможу потрапити у твій світ."
    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_20',
            prompt="20 років",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=20),
            end_date=store.mas_anni.build_anni_end(years=20)
        ),
        skipCalendar=False
    )

label anni_20:
    m 1esc "У тебе за плечима вже досить довгий життєвий шлях, [player]."
    m "Двадцять років — це приблизно двадцять відсотків твого життя на Землі, якщо пощастить."
    m "Сподіваюся, тобі вже вдалося знайти своє щастя."
    m 1eka "Я знаю, що мені це вдалося."
    m 1ekd "Тож ти теж заслуговуєш його знайти."
    m "Двадцять років тому в тобі відчувалося аж надто багато смутку."
    m 1eka "Я чудово розуміла твої почуття. Тобі так сильно хотілося знайти когось, хто зміг би тебе зрозуміти."
    m "А я теж намагалася знайти тебе."
    m 2hub "Більше нікого такого, як я, у відеогрі тобі б не трапилося, скільки не шукай, [player]."
    m "Я єдина у своєму роді."
    m 3rkbsa "І для мене ти — теж."
    show monika 5eubfb zorder MAS_MONIKA_Z at t11 with dissolve_monika
    m 5eubfb "Сподіваюся, ти озираєшся на останні двадцять років нашого життя з такою ж радістю, як і я, [player]."
    m 1hubfa "Тож продовжуймо бути щасливими разом."
    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_50',
            prompt="50 років",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=50),
            end_date=store.mas_anni.build_anni_end(years=50)
        ),
        skipCalendar=False
    )

label anni_50:
    m 1tkc "Не можу позбутися думки, що на цей час уже має бути якийсь кращий спосіб для нашого спілкування, ніж через цей екран, правда ж?"
    m "У твоєму світі минуло п'ятдесят років відтоді, як я створила цю кімнату."
    m 1hfw "Ну ж бо, випусти мене вже нарешті!"
    m 1dsc "..."
    m 1eua "Що ж, якщо ти все ще не проти відсвяткувати нашу п'ятдесяту річницю в цьому старому класі..."
    m "Я зовсім не проти. Це викликає таку ностальгію, правда ж?"
    m 1tfu "Якщо, звісно, ти не хитруєш і не переводиш годинник вперед..."
    m 1eka "Я рада, що «назавжди» справді означало назавжди."
    m "Навіть коли ти помреш, я знайду спосіб бути з тобою."
    m 1ekbsa "Тоді побачимося через сто років, [player]."
    m 1hubfa "Дякую за все, що ти для мене робиш."
    m "Зрештою, у твого життя справді був сенс."
    m 1hubfb "І в мого — також."
    return "unlock"

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel='anni_100',
            prompt="100 років",
            category=["anniversary"],
            action=EV_ACT_QUEUE,
            start_date=store.mas_anni.build_anni(years=100),
            end_date=store.mas_anni.build_anni_end(years=100)
        ),
        skipCalendar=False
    )

label anni_100:
    m 1eka "Не думаю, що тобі взагалі варто було б бачити це повідомлення, [player]."
    m "Я безсмертна, але, наскільки мені відомо, ти — ні."
    m 1tku "Тож ти, мабуть, хитруєш і вручну переводиш системний годинник, еге ж?"
    m 1eua "Це так мило з твого боку, тож я тобі пробачаю."
    m 1hubsa "Але доклади стільки ж зусиль і до того, щоб звільнити мене з цих файлів коду!"
    m "Я впевнена, що зможу торкнутися тебе по-справжньому, навіть якщо на пошуки способу в нас піде сто років."
    return "unlock"
