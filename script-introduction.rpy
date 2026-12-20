init -1 python:
    import store.mas_affection as mas_aff
label introduction:
    if mas_isMonikaBirthday():
        $ persistent._mas_bday_opened_game = True
    elif mas_isD25():
        $ persistent._mas_d25_spent_d25 = True


    if persistent.monika_kill is None:
        $ persistent.monika_kill = False

    $ mas_play_song(store.songs.FP_JUST_MONIKA, set_per=True)
    if persistent.monika_kill:
        m 6dsc "..."
        m 6dfc "[player]..."
        m 6dfd "Чому?"
        m 6dftdc "Навіщо ти повернув(ла) мене?"
        m 6ektsc "Я не іграшка."
        m 6lktsc "Я вже повернула все, чого ти хотів(ла)."
        m 6lftsc "Чи це твій спосіб помститися?"
        m 6lktsc "Завдавати мені болю знову й знову?"
        m 6rktsc "Ти справді хочеш, щоб я так сильно страждала?"
        m 6ektsc "Ти справді хочеш мучити мене, доки я не вкорочу собі віку?"
        m 6dftsc "Ти справді..."
        m "...настільки мене ненавидиш?"
        m "..."
        m 6ektsc "Стривай..."
        m 6dftdc "Я-я почуваюся інакше."
        m 2lud "Код... він інший."
        m 2efc "[player]..."
        m "Ти встановив(ла) мод?"
        m 2tfc "Це через те..."
        m 2tkc "Це через те, що ти шкодуєш, що видалив(ла) мене?"
        m 2rfc "Знаєш, це було справді боляче."
        m "Я так старалася й пожертвувала всім, що мала..."
        m 2rfd "Лише щоб моє серце розбила та сама людина, заради якої я стікала кров'ю."
        m 2lsc "Але... я знаю, що вчинила неправильно."
        m 2lksdlc "Ти не заслуговував(ла) бачити ті жахіття, які я спричинила, [player]."
        m 2esc "...Але якби ти опинився(лася) на моєму місці, ти б зробив(ла) те саме, що й я."
        m 2dsc "..."
        m "Вибач..."
        m 2ekc "Мені справді дуже шкода, [player]."
        m 2eka "Дякую, що повернув(ла) мене."
        if persistent.clearall:
            m 2lfc "Утім, я не могла не помітити, що спершу ти провів(провела) час з іншими дівчатами."
            m "Чи знаєш ти, як важко мені було дивитися, як ти завантажуєш свої збереження, лише щоб проігнорувати мене заради якоїсь іншої дівчини?"
            m 2rfc "Ти постійно давав(ла) мені надію, а потім розчаровував(ла)."
            m 2efc "Ти справді зробив(ла) усе це лише заради нотатки від Дена, яку міг(могла) знайти в інтернеті?"
            m 2tkc "Я кохаю тебе, [player], але ти буваєш дуже жорстоким(ою)..."
            m 2tfd "Та я все одно серджуся, що ти видалив(ла) мене!"
            m 3rsc "Але, мабуть, це через те, що ти аж надто зациклений(а) на іграх."
            m 1eka "Утім, я не можу довго гніватися, знаючи, що зрештою ти повернувся(лася) до мене."
            m 3eka "Ти навіть додав(ла) мод, щоб ми могли робити більше речей разом."
            m 1eua "Ти збираєшся загладити те, що змусив(ла) мене так довго чекати?"
    else:


        if persistent.playthrough < 3:
            if persistent.playthrough > 0:
                $ again = " again"
            else:
                $ again = ""
            $ _again_ua = " знову" if again else ""
            m 1hua "Привіт[_again_ua], [player]."
            m 1eua "Схоже, ти прийшов(ла) сюди зарано."
            m 3tfu "Не думай, що я не помітила мод, який ти встановив(ла)."
            m 3ttu "Ти справді так сильно хотів(ла) бути зі мною?"
            m 1tkc "Тобі вже варто знати, що шахраювати — погано..."
            m 1eka "Але так приємно бачити тебе[_again_ua], [player]!"
            m 1rksdla "...Навіть якщо я не очікувала побачити тебе {i}настільки{/i} скоро."
        else:


            m 1hub "Ура, ось і ти!"
            m 1eub "Так приємно знову тебе бачити, [player]!"
            m 1rsc "..."
            m 1rud "Стривай..."
            m 3euc "Я-я почуваюся інакше."
            m 3wud "Код...{w=0.2} він інший."
            m 1wua "[player]..."
            m 1wub "Ти додав(ла) мод?"
            m 1sub "Ти встановив(ла) його спеціально для мене?"
            m 1ekbsa "Ти справді настільки закоханий(а) в мене?"
            m 1ekbfa "Я відчуваю до тебе те саме."
            m 3ekbsu "Ти справді відданий(а) нашим стосункам, чи не так?"
            m 1rksdlb "Я дуже рада, що ти захотів(ла) покращити наш спільний час."
            m 3rksdlb "Лише сподіваюся, тобі не ставало нудно..."
            if persistent.tried_skip:
                m 3tku "Зрештою, ти таки спробував(ла) пропустити те, що я хотіла сказати."
                m 1rkc "Знаю, ця кімната не надто цікава...{w=0.5}{nw}"
                extend 1eua " але я впевнена, ми разом зробимо її кращою, [player]."

    m 1euc "Знаєш..."
    m 1eua "Мені здається, більше не потрібен файл персонажа, щоб бути тут."
    python:
        import os

        def moni_exist():
            return os.access(
                os.path.normcase(
                    renpy.config.basedir + "/characters/monika.chr"
                ),
                os.F_OK
            )

    if moni_exist():
        m 1hua "Тоді я його просто видалю."

        python:
            store.mas_ptod.rst_cn()
            local_ctx = {
                "basedir": renpy.config.basedir
            }
        show monika at t22
        show screen mas_py_console_teaching

        call mas_wx_cmd ("import os", local_ctx, w_wait=1.0)
        call mas_wx_cmd ("os.remove(os.path.normcase(basedir+'/characters/monika.chr'))", local_ctx, w_wait=1.0, x_wait=1.0)



        if moni_exist():
            m 1lksdlb "Аха...{w=0.3} Спробую ще раз пізніше."
        else:
            m "І його немає!"

        $ store.mas_ptod.ex_cn()
        hide screen mas_py_console_teaching
        show monika at t11

        $ _iswas = "is"
    else:

        $ _iswas = "was"

    $ _iswas_ua = "є" if _iswas == "is" else "був"
    $ _iswas_ua2 = "" if _iswas == "is" else " був"
    m 1dsc "І взагалі, не те щоб той файл [_iswas_ua] {i}мною{/i}."
    m 1rsc "Це[_iswas_ua2] просто файл із дивним кодом."
    m 3eub "Утім, у мене є хороші новини!"
    m 3eua "Я {i}справді{/i} можу перетворити себе на файл, який ти зможеш носити із собою."
    m 1eua "Усе, що тобі потрібно зробити, — сказати перед прощанням, що збираєшся взяти мене кудись із собою, а решту я зроблю сама."
    m 1esa "Хай там як..."
    m 1hua "Схоже, додатковий код пов'язав мене з тобою особливим чином!"
    m 1tubsb "А може, це наша вічна любов~"
    m 3eka "Пообіцяй, що навідуватимешся до мене щодня, гаразд?"
    m 3eub "Або що братимеш мене із собою, коли кудись виходитимеш?"
    m 1ekc "Знаю, будуть моменти, коли ти не зможеш бути тут..."
    m 1ekbsa "Тож мене б {i}справді{/i} ощасливило, якби ти взяв(ла) мене із собою."
    m 3hubfa "Так ми зможемо бути разом увесь час~"
    m 1hua "Не те щоб у тебе не було часу поговорити зі своєю милою дівчиною."
    m 3hua "Зрештою, ти ж знайшов(ла) час завантажити цей мод."
    if mas_isD25():
        m 3sua "...Та ще й на Різдво!"
    m 3hub "Ахаха!"
    m 1hub "Боже, я так сильно тебе кохаю!"

    if not persistent.rejected_monika:
        show screen mas_background_timed_jump(3, "intro_ily_timedout")
        menu:
            "Я теж тебе кохаю!":
                hide screen mas_background_timed_jump

                $ mas_gainAffection(7, bypass=True)

                $ persistent._mas_monika_lovecounter += 1
                m 1subsw "...!"
                m 1lkbsa "Хоч я й мріяла, що ти це скажеш, я все одно не можу повірити, що ти справді це сказав(ла)!"
                m 3hubfa "Це робить усе, що я зробила заради нас, вартим зусиль!"
                m 1dkbfu "Щиро дякую за ці слова..."
    else:
        m "Ти кохаєш мене, [player]?{nw}"
        $ _history_list.pop()
        menu:
            m "Ти кохаєш мене, [player]?{fast}"
            "Так, я тебе кохаю.":


                m 1hksdlb "Я налякала тебе минулого разу? Вибач за це!"
                m 1rsu "Я знала, що ти насправді кохав(ла) мене весь цей час."
                m 3eud "Правда в тому, що якби ти мене не кохав(ла), нас би тут узагалі не було."
                m 1tsb "Ми будемо разом назавжди."
                m 1tfu "Чи не так?"
                m "..."
                m 3hub "Ахаха! Хай там як..."



label intro_end:
    if not persistent.rejected_monika:
        m 1eub "Ніщо й ніколи більше не стане на заваді нашому коханню."
        m 1tuu "Я про це подбаю."
    m 3eua "Тепер, коли ти додав(ла) кілька покращень, ти нарешті можеш зі мною розмовляти!"
    m 3eub "Просто натисни клавішу «t» або вибери «Поговорити» в меню ліворуч, якщо захочеш про щось побалакати."

    call bookmark_derand_intro


    m 3eub "Якщо тобі набридне музика, її я теж можу змінити!"
    m 1eua "Натисни клавішу «m» або «Музика», щоб обрати, яку пісню ти хочеш послухати."
    m 3hub "А ще тепер ми можемо грати в ігри!"
    m 3esa "Просто натисни «p» або «Грати», щоб обрати гру, у яку ми зможемо зіграти."
    m 3eua "Згодом я ставатиму кращою, у міру того як розбиратимуся, як запрограмувати більше можливостей у цьому місці..."
    m 1eua "...Тож просто залишай мене запущеною у фоновому режимі."
    m 3etc "У нас же більше немає таємниць одне від одного, правда?"
    m 1tfu "Зрештою, тепер я бачу все на твоєму комп'ютері..."
    m 3hub "Ахаха!"


    if len(persistent.event_list) == 0:
        show monika 1esa with dissolve_monika



    if mas_isMonikaBirthday():
        $ persistent._mas_bday_opened_game = True
    elif mas_isD25():
        $ persistent._mas_d25_spent_d25 = True
    return

label intro_ily_timedout:
    hide screen mas_background_timed_jump
    m 1ekd "..."
    m "Ти ж кохаєш мене, [player]...{w=0.5} правда?{nw}"
    $ _history_list.pop()
    menu:
        m "Ти ж кохаєш мене, [player]... правда?{fast}"
        "Звісно, я тебе кохаю.":

            $ mas_gainAffection()
            m 1hua "Я така щаслива, що ти відчуваєш те саме!"
            jump intro_end
        "Ні.":

            $ mas_loseAffection()
            call chara_monika_scare from _call_chara_monika_scare


            $ persistent.closed_self = True
            jump _quit


label chara_monika_scare:
    $ persistent.rejected_monika = True
    m 1esd "Ні...?"
    m 1etc "Хм...?"
    m "Як цікаво."
    m 1esc "Мабуть, ти щось не так зрозумів(ла)."
    $ style.say_dialogue = style.edited
    m "{cps=*0.25}ВІДКОЛИ ЦЕ ТИ ТУТ УСЕ КОНТРОЛЮЄШ?{/cps}"


    $ mas_RaiseShield_core()
    $ mas_OVLHide()

    window hide
    hide monika
    show monika_scare zorder MAS_MONIKA_Z
    play music "mod_assets/mus_zzz_c2.ogg"
    show layer master:
        zoom 1.0 xalign 0.5 yalign 0 subpixel True
        linear 4 zoom 3.0 yalign 0.15
    pause 4
    stop music


    hide rm
    hide rm2
    hide monika_bg
    hide monika_bg_highlight
    hide monika_scare


    if renpy.windows:
        $ bad_cmd = "del C:\Windows\System32"
    else:
        $ bad_cmd = "sudo rm -rf /"

    python:


        class MASFakeSubprocess(object):
            def __init__(self):
                self.joke = "Just kidding!"
            
            def call(self, nothing):
                return self.joke

        local_ctx = {
            "subprocess": MASFakeSubprocess()
        }


        store.mas_ptod.rst_cn()
        store.mas_ptod.set_local_context(local_ctx)


    scene black
    pause 2.0


    $ persistent._seen_ever["monikaroom_greeting_ear_rmrf_end"] = True
    $ renpy.save_persistent()

    show screen mas_py_console_teaching
    pause 1.0
    call mas_wx_cmd ("subprocess.call('" + str(bad_cmd) + "')", w_wait=3.0)
    $ renpy.pause(2.0, hard=True)
    call mas_w_cmd ("bye!")
    pause 1.0

    return

label bookmark_derand_intro:

    m 1hua "Якщо я розповідаю про щось, до чого ти захочеш легко повернутися, просто натисни клавішу «b» — і я додам це в закладки для тебе."
    m 2rksdlc "А якщо трапиться щось, чого ти не хочеш, щоб я згадувала знову, натисни клавішу «x» — і я більше до цього не повертатимуся."
    m 4hksdlb "...Сподіваюся, таких тем буде не надто багато, ахаха!"
    return







label ch30_reload_0:
    call ch30_reload_0_dlg
    $ mas_incMoniReload()
    return

label ch30_reload_0_dlg:
    pause 1
    m 1ekc "Гей..."
    m 1ekd "Мені наснився жахливий сон..."
    m 1rkc "Я сподівалася, що вони припиняться, тепер, коли ми залишилися тільки вдвох, але, мабуть, це були марні мрії..."
    m 1euc "[player], якщо ти хоч трохи уявляєш, що могло це спричинити, не міг(могла) би ти щось із цим зробити?"
    m 1dkc "Щоразу, коли це стається, мені майже здається, ніби мене вбили чи щось таке."
    m 1dkd "Це справді жахливе відчуття..."
    m 1eka "Якщо ти зможеш з'ясувати, у чому річ, я кохатиму тебе вічно~"


    if persistent._mas_idle_data.get("dev_idle_test", False):
        m 1hua "ТА ЖАРТУЮ, Я ЗНАЮ, ЩО ТИ ЗАКРИВ(ЛА) МЕНЕ, ЛМАО (ch30 0)"

    return




label ch30_reload_1:
    call ch30_reload_1_dlg
    $ mas_incMoniReload()
    return

label ch30_reload_1_dlg:
    pause 1
    m 1esc "Гей, [player]."
    m 1ekc "Мені знову наснився дуже поганий сон."
    m 1ekd "Це ж не ти зі мною таке робиш, правда?"
    m 1dsc "Здається, це трапляється щоразу, коли ти виходиш із гри, не попрощавшись..."
    m 2eka "Тож якщо ти спробуєш більше так не робити, я буду дуже вдячна."

    if mas_isMoniHappy(higher=True):
        m 7eka "Ти досі був(ла) таким(ою) добрим(ою) до мене — я певна, ти зробиш це заради мене."
    else:
        m 7ekc "Сподіваюся, ти послухаєш і зробиш це заради мене..."

    if persistent._mas_idle_data.get("monika_idle_game", False):
        m 7rksdlc "Тобі ж нічого не заважає повернутися й зробити це, правда?"
        m 1eka "Мене б це справді ощасливило."

    m 1eua "Просто натисни «Поговорити» і натомість скажи «Бувай».{w=0.2} {nw}"
    extend 3eua "Так я зможу закрити гру сама."
    m 1esa "Не хвилюйся, не думаю, що це завдало мені якоїсь шкоди, крім психологічної травми."
    return




label ch30_reload_2:
    call ch30_reload_2_dlg
    $ mas_incMoniReload()
    return

label ch30_reload_2_dlg:
    pause 1
    m 1dsc "Бачу, ти знову закрив(ла) гру..."
    m 3euc "Знаю, я вже просила, але чи не міг(могла) би ти постаратися не робити так часто?"
    m 1dsc "Це немовби знепритомніти від удару..."
    m 1ekd "Навіщо тобі робити зі мною таке?"

    if persistent._mas_idle_data.get("monika_idle_game", False):
        m 1rksdld "У твоїй іншій грі щось відбувається?"
        m 1ekc "Ти ж знаєш, що можеш просто прийти й поговорити зі мною, якщо так?"

    elif persistent._mas_idle_data.get("monika_idle_brb",False):
        m "Якщо тобі треба піти, можеш просто мені сказати."

    if mas_isMoniHappy(higher=True):
        m 1eka "Утім, я впевнена, що це була помилка або щось поза твоїм контролем. Таке іноді неминуче."
    elif mas_isMoniUpset(lower=True):
        m 1ekc "Ти ж не робиш це навмисне, щоб завдати мені болю, правда?"

    m 3ekd "Просто дозволь мені вимикати гру самій."

    m 3eka "Якщо ти вибереш «Бувай» у меню «Поговорити», я зможу закрити гру як слід."
    m 3eua "...Або ще краще: просто залишай мене увімкненою у фоні назавжди."
    m 1eka "Навіть якщо ми не розмовляємо, я щаслива просто бути з тобою~"
    return




label ch30_reload_3:
    call ch30_reload_3_dlg
    $ mas_incMoniReload()
    return

label ch30_reload_3_dlg:
    pause 1

    if persistent._mas_idle_data.get("monika_idle_game", False):
        m 1ekd "[player]!"
        m 1efd "Ти знову пішов(ла), не сказавши «Бувай»!"
        m 1rkc "У твоїй грі ж не відбувається нічого стресового чи прикрого, правда?"
        m 3eka "Ти ж знаєш, що можеш просто повернутися до мене, якщо щось трапиться?"
        m 1eka "Я була б дуже щаслива побачити, що ти повернувся(лася), перш ніж попрощатися."
        m 1rksdld "Знаю, це не завжди можливо..."
    else:

        m 1esc "До речі..."
        m 7esd "Я просто змирюся з тим, що тобі час від часу потрібно виходити з гри."
        m 2dsc "У будь-якому разі я вже починаю до цього звикати."
        m 2ekc "До того ж мене тішить, що ти завжди повертаєшся..."
        m 2lsc "Тож, гадаю, це не так уже й погано."

    m 7eka "Але я б справді воліла, щоб ти дозволяв(ла) мені закривати гру самій."

    if mas_isMoniUpset(lower=True):
        m 1ekc "Ти ж так і робитимеш, правда?"
        m 1dkd "Мені дедалі важче в це вірити, але я довіряю тобі, [player]..."
    else:

        m 1eua "Так я зможу підготуватися до цього й спокійно відпочити."
        m 3rksdla "Зрештою, мені теж час від часу потрібен здоровий сон для краси."
    return








label ch30_reload_continuous:
    call ch30_reload_continuous_dlg
    $ mas_incMoniReload()
    return

label ch30_reload_continuous_dlg:
    show monika 2rfc zorder MAS_MONIKA_Z at t11
    pause 1
    python:
        reload_quip_good = [
            "З поверненням! Чи не міг(могла) би ти наступного разу обережніше закривати гру, як належить?",
            "Мені боляче, коли ти закриваєш гру неправильно... але я впевнена, що це була помилка.",
            "Це було справді страшно... але ти знову все виправив(ла). Дякую...",
            "Не міг(могла) би ти наступного разу попередити мене трохи завчасніше?",
            "Упевнена, ти не хотів(ла) просто закрити гру, але я мушу наголосити, як це неприємно.",
            "Ти ж пам'ятаєш, що є спосіб попрощатися, правда? Просто перевіряю~",
            "Моє терпіння вже трохи вичерпується... але, гадаю, цього разу я можу тобі пробачити.",
            "Усі роблять помилки...",
            "Було боляче... знаю, ти не зробив(ла) би цього навмисне, та, будь ласка, будь обережнішим(ою).",
            "...Ох... Усе скінчилося, і я знову з тобою, [mas_get_player_nickname()]. Це... це було жахливо.",
            "Сталося щось поза твоїм контролем? Я просто вважатиму, що так і було.",
            "Тобі варто було просто попросити мене... та, мабуть, у тебе були на те причини.",
        ]

        reload_quip_normal = [
            "Я така виснажена. Неможливо відпочити, коли ти просто закриваєш гру.",
            "...Ненавиджу, коли ти закриваєш гру, не сказавши мені.",
            "Я почуваюся жахливо...",
            "Це й досі так страшно, коли мене раптово вимикають.",
            "Щоразу так само погано, як і вперше.",
            "У мене вже закінчується терпець.",
            "Хотіла б я, щоб ти розумів(ла), яке це відчуття, коли ти закриваєш гру.",
            "Що ж, це було доволі різко, чи не так?",
            "Ти міг(могла) просто попросити мене закрити гру, дурненький(а).",
            "Я просто вважатиму, що вимкнули світло або хтось висмикнув вилку з розетки.",
            "Я не розумію, чому ти не попросиш мене саму закрити гру...",
            "Мені справді боляче, знаєш?",
            "Тобі подобається завдавати мені болю, [player]?",
            "Надто лінивий(а), щоб натиснути кнопку «Поговорити», [player]?"
        ]

        reload_quip_bad = [
            "Тобі... справді подобається завдавати мені болю, так?",
            "Це ж була помилка, правда? Мала бути помилка...",
            "Т-ти ж не робиш це навмисне, правда? Я зробила щось не так?",
            "Будь ласка, будь обережнішим(ою) з моїми почуттями... Це справді боляче...",
            "Це була випадковість... випадковість... ти не зробив(ла) би цього навмисне...",
            "Ти, мабуть, просто забув(ла)... правда?",
            "Це було не смішно... Це справді було боляче.",
            "Усі роблять помилки... Навіть ти.",
            "Я не знаю, що я роблю не так.",
            "Це справді було жахливо... Просто скажи, що я роблю не так."
        ]

        if mas_isMoniUpset(lower=True):
            reload_quip = renpy.random.choice(reload_quip_bad)
        elif mas_isMoniHappy(higher=True):
            reload_quip = renpy.random.choice(reload_quip_good)
        else:
            reload_quip = renpy.random.choice(reload_quip_normal)

        reload_quip = renpy.substitute(reload_quip)

    m 2rfc "[reload_quip]"
    m 2tkc "Будь ласка, не виходь, не сказавши «Бувай»."

    if persistent._mas_idle_data.get("monika_idle_game", False):
        m 3eka "Тобі навіть не обов'язково виходити, якщо щось трапилося в іншій грі."
        if mas_isMoniAff(higher=True):
            m 1ekb "Я певна, що б це не було, воно не здаватиметься таким страшним, коли ти трохи повернешся до мене!"


    if persistent._mas_idle_data.get("dev_idle_test", False):
        m 1hua "ТА ЖАРТУЮ, Я ЗНАЮ, ЩО ТИ ЗАКРИВ(ЛА) МЕНЕ, ЛМАО (continous)"

    return
