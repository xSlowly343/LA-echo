"""Builds index.html: the guide to «Эхо погибели» (Vestiges of the End) on the Russian Lost Ark server.

Data first (stages, missions, mechanics, rewards), then the page. Run: python3 build.py
Stage and mission names follow the Russian client (lostark.ru/news/2699 and its screenshot of the event window).
Clips in assets/clips are the GIFs and clips from the Korean Inven guides by 미니무르, re-encoded as short
looping MP4s (the GIFs weigh 5-58 MB each); every mechanic links to the video guide for its stage.
"""
import html
from pathlib import Path

HERE = Path(__file__).parent
e = html.escape

VIDEOS = {
    "V6aGpKThAiY": "바보온돌, этап 1",
    "5z1UujuZ8CY": "바보온돌, этап 2",
    "cK0QfpGBDF8": "Memorizer, этапы 3–6",
}
INVEN = "https://www.inven.co.kr/board/lostark/4821/"


def ts(sec):
    return f"{sec // 60}:{sec % 60:02d}"


# ---------------------------------------------------------------- data
# mechanic: (mission, title, clip id or None, seconds into the stage's video or None, text)
BOSSES = [
    {
        "id": "sentinel", "row": "Прервать удар, копьё, пять Ударов погибели.", "n": 1, "stage": "Страж святилища", "who": "Великокрылый грифон", "opens": "18 ноября",
        "tint": "#9ec0e6", "art": ("bg-sentinel.jpg", 1280, 450), "shape": "wide", "pos": "50% 30%",
        "frieze": ("f-sentinel.jpg", 400, 450, "50% 30%"),
        "video": "V6aGpKThAiY", "inven": "110777",
        "lead": "Знакомый по Кайангелу грифон. Первые два испытания обычно закрываются сами по ходу боя, всё решает третье: пять видов «Удара погибели».",
        "item": None,
        "missions": {1: "Прервать удар грифона", 2: "Избежать Преследующего копья", 3: "Избежать Удара погибели"},
        "mechs": [
            (1, "50 полос: прервать удар", None, None,
             "На 50 полосах здоровья грифон взлетает, садится в центр арены и копит силу. Сбейте зарядку ошеломлением, пока она не закончилась: одного успеха хватает на испытание."),
            (2, "Копьё и заточение", None, None,
             "Периодические удары «Преследующего копья» не должны задеть никого из четверых. Когда грифон ревёт, он запирает одного игрока: освободите его сразу. Затем метка ложится на одного из трёх остальных, и грифон бросается на него."),
            (3, "Два взмаха и блок", "sentinel-0", None,
             "Два взмаха крыльями вперёд, первый только сбивает, затем удар. Блокируйте именно удар и смотрите туда, куда грифон бьёт. Окно короткое: на этом паттерне группы ошибаются чаще всего."),
            (3, "Фиолетовое или синее свечение", "sentinel-1", None,
             "Грифон приседает и светится. Фиолетовый свет: перестаньте бить, это контратака. Синий: сбивайте его ошеломлением. Если контратака всё же сработала, перекройте её остановкой времени, испытание не провалится."),
            (3, "Похищение с воздуха", "sentinel-2", None,
             "Грифон взлетает и ведёт за игроком синий круг, потом пикирует, чтобы схватить. Уйдите из круга. Приземляется он в точку захвата: стойте на ней, урона там нет."),
            (3, "Удар крылом по цели", "sentinel-3", None,
             "Грифон выбирает цель и бьёт крылом. Остальные трое уходят ему за спину. Цель понемногу ведёт босса, пока тот не зафиксирует направление, и в этот момент отходит вбок."),
        ],
    },
    {
        "id": "morphe", "row": "Зоны наоборот, связь группы, смертельный удар.", "n": 2, "stage": "Шёпот желания", "who": "Морфаз", "opens": "25 ноября",
        "tint": "#7c9fe8", "art": ("bg-morphe.jpg", 952, 426), "shape": "wide", "pos": "50% 25%",
        "frieze": ("f-morphe.jpg", 400, 425, "50% 25%"),
        "video": "5z1UujuZ8CY", "inven": "110793",
        "lead": "Сложнее грифона, но проще, чем кажется, если знать одно правило: у Морфаза все фиолетовые зоны наоборот, безопасно там, где у других боссов опасно.",
        "item": None,
        "missions": {1: "Сбить Морфаза под щитом", 2: "Не разорвать связь группы", 3: "Избежать Удара погибели"},
        "mechs": [
            (1, "Зоны наоборот", "morphe-0", None,
             "Главное правило боя. Фиолетовая заливка у Морфаза отмечает безопасное место, а не опасное. Привычка уходить из цвета здесь убивает."),
            (1, "50 полос: центр", "morphe-1", None,
             "На 50 полосах Морфаз уходит в центр. Встаньте в узкую безопасную зону и переждите взрыв, как на записи."),
            (1, "Сфера, вихрь и щит", "morphe-2", None,
             "Из центра выходит сфера: уведите её к краю, у босса остаётся очень болезненная зона. Подберите сферу и сделайте четыре шага по направлению вихря. Это даёт щит, с ним можно встать в зону и сбить Морфаза. Успешное ошеломление закрывает испытание."),
            (2, "Связь четверых", "morphe-3", None,
             "До нуля полос Морфаз дважды связывает всю группу. Разорванная связь уже не восстановится, так что после баффа держитесь вместе в зоне, пока не кончится шкала."),
            (3, "Удержание парирования", "morphe-4", None,
             "Первый «Удар погибели». Зажмите парирование, как только увидите вспышку или замах вниз: окно щедрое. После удара появляется контратака, бейте."),
            (3, "Смертельный удар", "morphe-5", None,
             "Убивает с одного попадания. Зона мелькает на долю секунды перед ударом: смотрите на неё и уходите в сторону."),
            (3, "Удар с высоты", "morphe-6", None,
             "Морфаз взлетает и падает на игроков. Самый простой из трёх: отойдите от места, куда он целится."),
        ],
    },
    {
        "id": "prokel", "row": "Заморозка, клинки клонов, блок после вспышки.", "n": 3, "stage": "Рыцарь кошмара", "who": "Прокеон", "opens": "2 декабря",
        "tint": "#8ab4d8", "art": ("bg-prokel.jpg", 640, 1120), "shape": "tall", "pos": "50% 20%",
        "frieze": ("f-prokel.jpg", 320, 560, "50% 20%"),
        "video": "cK0QfpGBDF8", "inven": "110815",
        "lead": "Самый трудный из шести. Каждое испытание по отдельности проходится легко, все три за один заход уже нет.",
        "item": "Камень остановки времени: снимает заморозку на 75 полосах.",
        "missions": {1: "Не попасть под удары на 75 и 25 полосах", 2: "Не набрать 4 стака за кругом", 3: "Избежать четырёх Ударов погибели"},
        "mechs": [
            (1, "75 полос: заморозка", "prokel-0", 29,
             "Прокеон поднимает руку, полную ледяной энергии. Примерно через 3,5 секунды жмите пробел или заранее включите остановку времени. Замёрзших он добивает, уходя в центр, всем остальным этот рывок ничего не делает: это окно для урона."),
            (1, "25 полос: клинки клонов", "prokel-1", 68,
             "Прокеон и клоны направляют мечи на игроков и бьют рывком. Удар основного тела накладывает страх, удар клона только оглушает. Остановка времени и пробуждение не спасают: страх всё равно ловится, все рывки нужно обойти."),
            (2, "50 полос: круг вокруг босса", "prokel-2", 101,
             "На 50 полосах Прокеон встаёт в центр, вокруг появляется круг. Кто выходит или кого выталкивает за край, получает стак сонного поглощения; на четвёртом стаке испытание провалено."),
            (3, "Удар на 270° вперёд", "prokel-3", 130,
             "Огромный сектор на три четверти круга перед боссом. Безопасна только спина: уходите ему за спину, как только видите фиолетовую вспышку."),
            (3, "Копья с клонами", "prokel-4", 147,
             "Прокеон и клоны целятся копьями в игроков. Убивают и копьё основного тела, и копья клонов, так что смещайтесь с линии каждого."),
            (3, "Две полосы и блок", "prokel-5", 157,
             "Две прямоугольные атаки, бросок копья в случайного игрока, затем взрыв по всему полю. Его нужно заблокировать через секунду после вспышки. Кого задел луч, тот лежит и заблокировать уже не может."),
            (3, "Рывок с разворотом", "prokel-6", 190,
             "Рывок с мечом по одной стороне, затем обратный проход по другой. Сторону выдаёт клинок: меч справа, значит, бьёт справа. На обратном пути удар всегда с противоположной стороны."),
        ],
    },
    {
        "id": "ashtarot", "row": "Совместные контратаки и глаз Медузы.", "n": 4, "stage": "Пленница грёз", "who": "Ашерат", "opens": "9 декабря",
        "tint": "#b9c8d8", "art": ("bg-ashtarot.jpg", 640, 1120), "shape": "tall", "pos": "50% 18%",
        "frieze": ("f-ashtarot.jpg", 320, 560, "50% 18%"),
        "video": "cK0QfpGBDF8", "inven": "110850",
        "lead": "Проще, чем выглядит: по сложности как Морфаз. Решают контратаки и взгляд на нужного игрока.",
        "item": None,
        "missions": {1: "Три успешные совместные контратаки", 2: "Не окаменеть от глаза Медузы", 3: "Избежать Ударов погибели и контратаковать"},
        "mechs": [
            (1, "Совместная контратака", "ashtarot-0", 251,
             "С каждым паттерном Ашерат копит дебафф «красный меч». На пятом стаке гарантированно идёт совместная контратака. Вариантов четыре: удержание с притяжением, клоны в четыре стороны, обруч с телепортом к игроку с агро, обруч клона, а затем основного тела. Нужно три успеха из любых."),
            (2, "Синий и красный глаз", "ashtarot-1", 323,
             "Примерно раз в минуту над случайным игроком появляется шар. Синий, волны сходятся внутрь: трое остальных смотрят на него. Красный, волны расходятся: все отворачиваются. Ошибка означает окаменение."),
            (3, "Внутрь, затем наружу", "ashtarot-2", 381,
             "Зона окрашена по внешнему краю, а центр чистый: стойте внутри. Сразу после этого копья бьют в центр, и нужно выйти."),
            (3, "Наружу, затем внутрь", "ashtarot-3", 384,
             "Если в зону уходит эффект, центр опасен: выйдите наружу, затем вернитесь, увернувшись от второй волны."),
            (3, "Бумеранг и контратака", "ashtarot-4", 408,
             "Вспышка, бумеранг идёт по внешнему кругу. Прижмитесь к боссу и сразу после удара контратакуйте. Агро часто меняется, держите босса в поле зрения."),
            (3, "Медуза, лужи и контратака", "ashtarot-5", 417,
             "Три цикла Медузы с лужами-темницами. Расходящийся глаз значит отвернуться, сходящийся значит смотреть. Лужи обходите, в конце контратака."),
        ],
    },
    {
        "id": "firehorn", "row": "Фаза со столбом и лужи метеоров.", "n": 5, "stage": "Пламя ярости", "who": "Firehorn", "opens": "16 декабря",
        "tint": "#e8743f", "art": ("bg-firehorn.jpg", 640, 1120), "shape": "tall", "pos": "50% 22%",
        "frieze": ("f-firehorn.jpg", 320, 560, "50% 22%"),
        "video": "cK0QfpGBDF8", "inven": "110877",
        "lead": "Когда-то лёгкий рейд, здесь его делает трудным третье испытание: пять Ударов погибели, часть из них очень быстрые.",
        "item": None,
        "missions": {1: "Сбить фазу со столбом на 60 полосах без урона", 2: "Не наступить в горящие лужи метеоров", 3: "Избежать пяти Ударов погибели"},
        "mechs": [
            (1, "60 полос: столб", "firehorn-0", 464,
             "Firehorn встаёт и хватает столб. Размахи медленные: отойдите, когда он замахивается, бейте, когда удар прошёл. Сбейте фазу, ни разу не получив урон."),
            (1, "Серии под блок", "firehorn-1", 510,
             "В фазе со столбом две атаки нужно заблокировать. Четыре вспышки подряд: можно уйти ему за спину, но он быстро разворачивается, надёжнее блок."),
            (2, "Метеоры и лужи", "firehorn-2", 543,
             "Примерно через минуту после начала Firehorn бьёт себя в грудь и сбивает всех с ног, затем падают метеоры. Горящие лужи остаются на полу: не наступайте в них до конца боя."),
            (3, "Захват рогом", "firehorn-3", 610,
             "Вспышка, бросок вперёд и захват. Схваченного освобождает контратака, но лучше не попадаться. После 60 полос паттерн ускоряется."),
            (3, "Таран", "firehorn-4", 655,
             "Firehorn выставляет руку и бросается вперёд. Просто не стойте перед ним, замах видно заранее."),
            (3, "Три прыжка", "firehorn-5", 662,
             "Три прыжка с лужами, затем удар по большой зоне. Безопасно внутри, там, где он приземлился. Отходите понемногу, не выбегая за край."),
            (3, "Двойной конус", "firehorn-6", 694,
             "Два удара конусом вперёд. Вплотную к боссу тоже не безопасно: держите дистанцию, но не перед мордой."),
            (3, "Вращение и шаг внутрь", "firehorn-7", 712,
             "Один оборот, затем вспышка. Увернувшись от оборота, сразу бегите к боссу: снаружи не безопасно."),
        ],
    },
    {
        "id": "lauriel", "row": "Бафф света на весь бой.", "n": 6, "stage": "Служитель вечности", "who": "Лауриэль", "opens": "23 декабря",
        "tint": "#e2bd6e", "art_o": ".36", "art": ("bg-lauriel.jpg", 1537, 410), "shape": "wide", "pos": "50% 20%",
        "frieze": ("f-lauriel.jpg", 320, 560, "50% 20%"),
        "video": "cK0QfpGBDF8", "inven": "110903",
        "lead": "Всё держится на баффе света: +20% к силе атаки на 60 секунд, минус 2 секунды за каждый пропущенный удар.",
        "item": None,
        "missions": {1: "Убить босса, ни разу не попав в зону копий", 2: "Ни на секунду не потерять бафф света", 3: "Избежать четырёх Ударов погибели"},
        "mechs": [
            (2, "Старт: два блока", "lauriel-0", 745,
             "Бой открывается двумя блоками подряд. Успех даёт лужу с баффом света: +20% к силе атаки на 60 секунд. Встаньте в неё все вместе."),
            (1, "Зеркало и копья", "lauriel-1", 780,
             "Примерно раз в минуту Лауриэль направляет зеркало на игрока с агро, остальные трое получают прямоугольник. Разведите прямоугольники так, чтобы копья никого не задели."),
            (2, "Продление баффа", "lauriel-2", 845,
             "Каждые 30–40 секунд Лауриэль даёт блок или контратаку. Блок: два подряд, хватит первого. Контратака: продлевает бафф так же."),
            (3, "Молот", "lauriel-3", 921,
             "Захват молотом и кольцевые лужи: под них попадать можно. В конце медленный блок. Сначала будет жёлтая вспышка, это ещё не он."),
            (3, "Коса", "lauriel-4", 963,
             "Коса гоняется за игроками и запирает пойманных. Двигайтесь не переставая. Затем Лауриэль стягивает всех к себе и бьёт."),
            (3, "Лук", "lauriel-5", 996,
             "Стрелы и прямоугольники на игроках: первые стрелы и зоны на испытание не влияют, но оглушают. Уворачиваться нужно от финального выстрела."),
            (3, "Лужи-темницы", "lauriel-6", 1015,
             "Лужи ползут за игроками и запирают. Сами они испытание не проваливают, но запертый не успеет к финалу. В конце блок."),
        ],
    },
]

STAGE_REWARDS = [  # (icon, name, normal, heroic)
    ("gold", "Золотой слиток", "10 000 золота", "20 000 золота"),
    ("runite", "Шкатулка с эпическим рунитом", "1", "1"),
    ("crystal-w", "Оружейный кристалл судьбы", "1000", "2000"),
    ("crystal-g", "Защитный кристалл судьбы", "3000", "6000"),
    ("stone", "Большой камень судьбы", "40", "80"),
    ("shards", "Средний мешочек с осколками судьбы", "25", "50"),
]
MILESTONES = [  # (stars, normal (icon, name, count) or None, heroic)
    (3, ("reset", "Сертификат на сброс рунита", "1"), ("reset", "Сертификат на сброс рунита", "1")),
    (6, ("runite", "Сундук с эпическим рунитом", "2"), ("runite", "Сундук с эпическим рунитом", "1")),
    (9, ("fixed", "Сундук с эпическим рунитом на выбор", "1"), ("fixed", "Сундук с эпическим рунитом на выбор", "1")),
    (12, ("chaos", "Сундук с сияющей Искрой Хаоса", "1"), ("chaos", "Сундук с сияющей Искрой Хаоса", "1")),
    (15, ("pouch", "Сумка с кошелем реликтовых гравировок", "1"), ("pouch", "Сумка с кошелем реликтовых гравировок", "1")),
    (16, None, ("bracelet", "Сундук с жетоном на замену эффекта браслета", "10")),
    (17, None, ("title", "Титул «Эхо погибели»", None)),
    (18, ("deck", "Шулерская колода «Великое противостояние» III", "1"), ("mvp", "Фон MVP «Эхо погибели»", None)),
]

ARROW = ('<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/>'
         '<path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>')
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'


def vid_btn(b, sec, label, cls="link"):
    t = f' data-t="{sec}"' if sec is not None else ""
    return (f'<button class="{cls}" type="button" data-video="{b["video"]}"{t} '
            f'data-title="{e(b["stage"])}: видеогайд">{label}</button>')


def boss_section(b, flip):
    bid = b["id"]
    groups, panels = [], []
    pick = next(i for i, x in enumerate(b["mechs"]) if x[2])
    for m in (1, 2, 3):
        items = [(i, x) for i, x in enumerate(b["mechs"]) if x[0] == m]
        if not items:
            continue
        pills = []
        for i, (mission, title, clip, sec, desc) in items:
            pid = f"{bid}-{i}"
            first = i == pick
            pills.append(
                f'<button class="guide__tab" type="button" role="tab" id="{pid}-t" aria-controls="{pid}" '
                f'aria-selected="{"true" if first else "false"}"{"" if first else " tabindex=\"-1\""}>{e(title)}</button>')
            if clip:
                media = (f'<video class="clip" muted loop playsinline preload="none" poster="assets/clips/{clip}.jpg" '
                         f'width="800" height="458" aria-label="{e(b["stage"])}: {e(title.lower())}, запись боя" '
                         f'data-source="inven" data-subject="{e(b["stage"])} {e(title)}">'
                         f'<source src="assets/clips/{clip}.mp4" type="video/mp4"></video>')
            else:
                media = (f'<button class="guide__poster" type="button" data-video="{b["video"]}" data-title="{e(b["stage"])}: видеогайд" '
                         f'aria-label="Смотреть видеогайд: {e(b["stage"])}">'
                         f'<img src="https://i.ytimg.com/vi/{b["video"]}/hqdefault.jpg" width="480" height="360" loading="lazy" decoding="async" '
                         f'alt="Кадр видеогайда по этапу «{e(b["stage"])}»" data-source="youtube" data-subject="{e(b["stage"])} video">'
                         f'<span class="guide__play">{PLAY}</span></button>')
            more = vid_btn(b, sec, f"Смотреть в видео с {ts(sec)}") if sec is not None else vid_btn(b, None, "Смотреть видеогайд")
            panels.append(
                f'<div class="guide__panel grid" role="tabpanel" id="{pid}" aria-labelledby="{pid}-t"{"" if first else " hidden"}>'
                f'<div class="guide__gif span-7">{media}</div>'
                f'<div class="guide__text span-5 start-8">'
                f'<p class="t-label guide__mission">Испытание {mission}. {e(b["missions"][mission])}</p>'
                f'<h3>{e(title)}</h3><p>{e(desc)}</p>{more}'
                f'</div></div>')
        groups.append(f'<div class="guide__grp"><p class="guide__group t-label">Испытание {m}</p><div class="guide__pills">{"".join(pills)}</div></div>')
    item = f'<p class="muted">Боевой предмет: {e(b["item"])}</p>' if b["item"] else ""
    art, aw, ah = b["art"]
    tablist = (f'<div class="guide__list" role="tablist" aria-label="Механики: {e(b["stage"])}">{"".join(groups)}</div>')
    return f'''
  <section class="section boss boss--{b["shape"]}{" boss--flip" if flip else ""}" id="{bid}" aria-labelledby="{bid}-h" data-num="{b["n"]:02d}"
    style="--boss: {b["tint"]}; --hm: 1; --art: url('assets/img/boss/{art}'); --pos: {b["pos"]}; --art-o: {b.get("art_o", ".5")}">
    <div class="wrap">
      <div class="grid guide__head">
        <div class="span-7 boss__title">
          <p class="t-label boss__label">Этап {b["n"]} · {e(b["who"])} · с {e(b["opens"])}</p>
          <h2 id="{bid}-h">{e(b["stage"])}</h2>
        </div>
        <div class="guide__meta span-5 start-8">
          <p>{e(b["lead"])}</p>
          {item}
          {vid_btn(b, None, "Смотреть видеогайд целиком")}
        </div>
      </div>
      <div class="grid guide">{tablist}{"".join(panels)}</div>
    </div>
  </section>'''


def frieze():
    out = []
    for b in BOSSES:
        f, w, h, pos = b["frieze"]
        out.append(
            f'        <a class="frieze__item" href="#{b["id"]}" style="--boss: {b["tint"]}">'
            f'<img src="assets/img/boss/{f}" width="{w}" height="{h}" alt="{e(b["stage"])}: {e(b["who"])}" style="--pos: {pos}" '
            f'{"fetchpriority=\"high\"" if b["n"] <= 3 else "loading=\"eager\""} decoding="async" data-source="client" data-subject="{e(b["who"])}, арт">'
            f'<span class="frieze__tag"><span class="mono">{b["n"]:02d}</span>{e(b["stage"])}</span></a>')
    return "\n".join(out)


def rows():
    return "\n".join(
        f'          <li><a class="rows__name" href="#{b["id"]}">{b["n"]}. {e(b["stage"])}</a>'
        f'<span class="rows__value">{e(b["opens"])}</span><p>{e(b["who"])}. {e(b["row"])}</p></li>'
        for b in BOSSES)


def icon(name, size=48):
    ext = "jpg" if name == "mvp" else "png"
    return f'<img class="ri__icon" src="assets/img/icons/{name}.{ext}" width="{size}" height="{size}" alt="" loading="lazy" decoding="async">'


def rewards():
    trs = "".join(
        f'<tr><th scope="row"><span class="rt__item">{icon(ic, 36)}{e(n)}</span></th><td class="mono">{e(nv)}</td><td class="mono">{e(hv)}</td></tr>'
        for ic, n, nv, hv in STAGE_REWARDS)
    table = (f'<table class="rt"><thead><tr><th scope="col">Предмет</th>'
             f'<th scope="col"><span class="rt__head">{icon("box-norm", 40)}Обычная</span></th>'
             f'<th scope="col"><span class="rt__head">{icon("box-hard", 40)}Героическая</span></th></tr></thead><tbody>{trs}</tbody></table>')

    def cell(x):
        if not x:
            return '<div class="ms__cell ms__cell--none"><span class="t-small muted">—</span></div>'
        ic, n, c = x
        return (f'<div class="ms__cell">{icon(ic, 56)}<span class="ms__name">{e(n)}</span>'
                f'{f"<span class=\"ms__n mono\">×{c}</span>" if c else ""}</div>')
    stars = "".join(f'<div class="ms__star"><span class="mono">{s}</span></div>' for s, _, _ in MILESTONES)
    norm = "".join(cell(x) for _, x, _ in MILESTONES)
    hard = "".join(cell(x) for _, _, x in MILESTONES)

    def li(x, tag):
        if not x:
            return ""
        ic, n, c = x
        return (f'<div class="ms-li">{icon(ic, 40)}<span>{e(n)}{f" ×{c}" if c else ""}</span>'
                f'<span class="t-label muted">{tag}</span></div>')
    phone = "".join(f'<li><span class="ms__star"><span class="mono">{s}</span></span><div>{li(a, "обычная")}{li(b, "героическая")}</div></li>'
                    for s, a, b in MILESTONES)
    return f'''
      <div class="rewards__stage">
        <p class="t-label muted rewards__cap">Награда за первое прохождение этапа, на персонажа</p>
        {table}
      </div>
      <div class="rewards__ms">
        <p class="t-label muted rewards__cap">Награды за испытания на Наследие, по числу выполненных</p>
        <div class="ms" role="table" aria-label="Награды за испытания">
          <div class="ms__row ms__row--stars" role="row"><div class="ms__lab" role="rowheader"></div>{stars}</div>
          <div class="ms__row" role="row"><div class="ms__lab t-label" role="rowheader">Обычная</div>{norm}</div>
          <div class="ms__row ms__row--hard" role="row"><div class="ms__lab t-label" role="rowheader">Героическая</div>{hard}</div>
        </div>
        <ol class="ms-list">{phone}</ol>
      </div>
      <div class="grid grid--top rewards__fin">
        <div class="span-6 rewards__fin-text">
          <p class="t-label muted">18 испытаний на героической сложности</p>
          <h3>Фон MVP «Эхо погибели»</h3>
          <p>Главная награда события: фон экрана MVP. Вместе с ним на 17 испытаниях выдаётся титул «Эхо погибели», на 16 — десять сундуков с жетонами браслета.</p>
        </div>
        <figure class="span-5 start-8 rewards__mvp"><img src="assets/img/shots/mvp-bg.jpg" width="452" height="434" loading="lazy" decoding="async" alt="Фон MVP «Эхо погибели»: персонаж в золотом сиянии над руинами" data-source="client" data-subject="Фон MVP"></figure>
      </div>'''


JS = r"""
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  /* the clips: a muted loop plays only while its panel is shown and on screen */
  const seen = new WeakMap();
  const sync = () => document.querySelectorAll('video.clip').forEach(v => {
    const on = !v.closest('[hidden]') && seen.get(v) && !still.matches;
    if (on) { if (v.preload !== 'auto') v.preload = 'auto'; v.play().catch(() => {}); } else if (!v.paused) v.pause();
  });
  const io = new IntersectionObserver(es => { es.forEach(x => seen.set(x.target, x.isIntersecting)); sync(); }, { rootMargin: '200px 0px' });
  document.querySelectorAll('video.clip').forEach(v => { io.observe(v); if (still.matches) v.controls = true; });
  document.addEventListener('click', ev => { if (ev.target.closest('[role="tab"]')) setTimeout(sync, 0); });
  document.addEventListener('keydown', ev => { if (ev.target.closest?.('[role="tab"]')) setTimeout(sync, 0); });
  /* the video guide in an overlay (not a <dialog>: YouTube refuses to play inside the top layer) */
  const layer = document.getElementById('vid'), frame = layer.querySelector('.vid__frame');
  let back = null;
  const close = () => {
    if (layer.hidden) return;
    layer.hidden = true; frame.replaceChildren(); document.documentElement.classList.remove('vid-open');
    if (back) back.focus();
  };
  document.addEventListener('click', ev => {
    const b = ev.target.closest('[data-video]');
    if (!b) return;
    /* a phone: the YouTube app (or its site) plays it full screen at the right second;
       an embedded player there goes black once it starts */
    if (matchMedia('(max-width: 767px), (pointer: coarse)').matches) {
      window.open('https://youtu.be/' + b.dataset.video + (b.dataset.t ? '?t=' + b.dataset.t : ''), '_blank', 'noopener');
      return;
    }
    back = b;
    const f = document.createElement('iframe');
    f.referrerPolicy = 'strict-origin-when-cross-origin';
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    f.title = b.dataset.title || 'Видеогайд';
    f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.video + '?autoplay=1&rel=0&playsinline=1' + (b.dataset.t ? '&start=' + b.dataset.t : '');
    frame.replaceChildren(f);
    layer.querySelector('#vid-title').textContent = b.dataset.title || 'Видеогайд';
    layer.hidden = false; document.documentElement.classList.add('vid-open');
    layer.querySelector('[data-vid-close]').focus();
  });
  layer.querySelector('[data-vid-close]').addEventListener('click', close);
  layer.addEventListener('click', ev => { if (ev.target === layer) close(); });
  document.addEventListener('keydown', ev => { if (ev.key === 'Escape') close(); });
})();
"""


def page():
    bosses = "".join(boss_section(b, i % 2 == 1) for i, b in enumerate(BOSSES))
    css = (HERE / "page.css").read_text()
    tpl = (HERE / "page.html").read_text()
    foot_b = "".join(f'<li><a href="#{b["id"]}">{e(b["stage"])}</a></li>' for b in BOSSES)
    foot_i = "".join(f'<li><a href="{INVEN}{b["inven"]}" rel="noopener">Этап {b["n"]}</a></li>' for b in BOSSES)
    foot_v = "".join(f'<li><a href="https://youtu.be/{v}" rel="noopener">Видео: {e(n)}</a></li>' for v, n in VIDEOS.items())
    return (tpl.replace("{{CSS}}", css).replace("{{JS}}", JS).replace("{{FRIEZE}}", frieze())
            .replace("{{ROWS}}", rows()).replace("{{BOSSES}}", bosses).replace("{{REWARDS}}", rewards())
            .replace("{{FOOT_BOSSES}}", foot_b).replace("{{FOOT_INVEN}}", foot_i).replace("{{FOOT_VIDEO}}", foot_v)
            .replace("{{VIDEO_AUTHORS}}", "바보온돌, Memorizer"))


if __name__ == "__main__":
    out = HERE / "index.html"
    out.write_text(page())
    print("wrote", out)
