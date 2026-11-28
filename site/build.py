"""Builds site/index.html: the Vestiges of the End boss guide.

Data first (bosses, missions, mechanics), then the page. Run: python3 site/build.py
GIFs are hotlinked from the Korean Inven guides by 미니무르 (credited on the page);
every mechanic links to its moment in the video guide by Memorizer.
"""
import html
import re
from pathlib import Path

VIDEO = "cK0QfpGBDF8"
VIDEO_URL = f"https://youtu.be/{VIDEO}"
INVEN = {
    "prokel": "https://www.inven.co.kr/board/lostark/4821/110815",
    "ashtarot": "https://www.inven.co.kr/board/lostark/4821/110850",
    "firehorn": "https://www.inven.co.kr/board/lostark/4821/110877",
    "lauriel": "https://www.inven.co.kr/board/lostark/4821/110903",
}
BG = "https://blogger.googleusercontent.com/img/b/R29vZ2xl/"


def gif(tail):
    """a Blogger GIF from the Inven post, served 480 wide (the full ones weigh 18 MB)."""
    return BG + re.sub(r"/w\d+-h\d+/", "/w480/", tail)


def ts(sec):
    return f"{sec // 60}:{sec % 60:02d}"


# ---------------------------------------------------------------- data
BOSSES = [
    {
        "id": "prokel", "name": "Prokel", "ko": "프로켈", "level": 3,
        "title": "Рыцарь, истерзанный кошмаром", "opens": "2 декабря",
        "lead": "Самый трудный из четырёх. Каждое испытание по отдельности проходится легко, все три за один заход — уже нет.",
        "item": "Камень остановки времени: снимает заморозку на 75 полосах.",
        "missions": {
            1: "Не попасть под удары на 75 и 25 полосах HP",
            2: "Не набрать 4 стака дебаффа за пределами круга",
            3: "Уклониться от четырёх ударов отголоска",
        },
        "mechs": [
            (1, "75 полос: заморозка", 29,
             "Prokel поднимает руку, полную ледяной энергии. Примерно через 3,5 секунды жмите пробел или заранее включите остановку времени. Замёрзших он добивает, уходя в центр, а всем остальным этот рывок ничего не делает: это окно для урона. После наложения заморозку уже не снять.",
             "AVvXsEjTEnnpKi1sHRdzpyqpmhSxsw6roC2VqMpbUNKT33d-vKyR2HBf_-wNrrSFog_wmFgyriVn-RQuA-V3qR6iiHvrnmwF30bQ54oGn7lbnJF3kwb1wUvU-td7Jlpz5l1sRNEb5kVpc6XQnwTzDDT6Bg5u9OHcnof9nFYiATNWgpGUr8wrsEb2ni3KzlJN9g/w760-h461/Honeycam%202026-09-09%2010-48-09.gif"),
            (1, "25 полос: клинки клонов", 68,
             "Prokel и клоны направляют мечи на игроков и бьют рывком. Удар основного тела накладывает страх, удар клона только оглушает. Остановка времени и пробуждение не спасают: страх всё равно ловится, поэтому все рывки нужно обойти. Затем он снова уходит в центр.",
             "AVvXsEjeUC1oL4ndruLYLlsuJf7ApIJkQ5ynWokMSzHWbsNthG4weE5rCMSDnnZvxmgV-kM0QJ_KhRKadbr-4t6qVaPcwiLLcRd2sFnd7VBk5T7lRBE6Wi7IUpqn1aXEPmvPJ3KgPfr_CHJMAuZcnCHTtslWxPsOLbiImljvQQb0z7eqJVl6zlOntTTP-P5Lug/w785-h476/Honeycam%202026-09-09%2010-44-57.gif"),
            (2, "50 полос: круг вокруг босса", 101,
             "На 50 полосах Prokel встаёт в центр, и вокруг него появляется круг. Кто выходит или кого выталкивает за край, получает стак «сонного поглощения»; на четвёртом стаке испытание провалено. Держитесь внутри, особенно когда начнутся клинки на 25.",
             "AVvXsEjKngpetvQJ9tIrx50IvTVQrBbLvgf0mSRk3gPK8SaAHjMPzxIiEkee8SviEpZJaEUZG7fZiSApuDfJjF8ivpMVFr1VeOmRwEAHGbEvBxl_NzDnppOH3CidDQcoY4YIzjndFynNxG91dCdJnPh8zsbgmleuyiMr2KdurPp5J0W9h5C2ZC455b9kykvdPw/w630-h382/Honeycam%202026-09-09%2010-44-33.gif"),
            (3, "Удар на 270° вперёд", 130,
             "Огромный сектор на три четверти круга перед боссом. Безопасна только спина: уходите ему за спину, как только видите фиолетовую вспышку.",
             "AVvXsEhL23qnOPQcVUN9MNEdGGxZeqGlF-FOc46bm86IPpbuCM2ctM04nFxwGUujrmuhEimMDnDFprpzPyVDJy4UVUwlxBhoF1852saaFYbT4Ih3BJvTJNryJVtkKSnUHMw5cMc_gvR3YZhxCiqnWrnRCxrQ0BVXMgMzPGR8w2b8s-bpi1u-dbQHK-_jjZdDdA/w650-h394/Honeycam%202026-09-09%2010-46-42.gif"),
            (3, "Копья с клонами", 147,
             "Prokel и клоны целятся копьями в игроков. Убивают и копьё основного тела, и копья клонов, так что смещайтесь с линии каждого.",
             "AVvXsEj30qFz2QEezVfWr2AJ-h0_qdBmzFz8NF90-mAsPkA5ROK7kKyZMWkYu7tb4nisX_njq1V4jZmOcNAxERVIHIxVb56z6BQ3hlvU63g0R-xwBN5nhP2AU0WJ3D7RBf1j2znlrbJKotI_GrhZ0fe8UJqTO1uJ1nZVRkOzVmEix8UlOSH77c1CJ0grkIQ8KA/w688-h417/Honeycam%202026-09-09%2010-41-08.gif"),
            (3, "Две полосы и just guard", 157,
             "Две прямоугольные атаки, бросок копья в случайного игрока, затем взрыв по всему полю. Его нужно заблокировать: G через секунду после вспышки. На этом паттерне, по словам автора видео, ошибается почти каждая группа. Кого задел луч, тот лежит и заблокировать уже не может.",
             "AVvXsEjhJekyS9KycjVOeMWeMobLH-CBbsFE1D504395vA_bxA8iiSwF4v_8y5aUGsy2SUF2vk4ZC_0s6oKG0J4RgS8-cC1eAym8GrdpkTUyNqdjzoEF9a74mEC58b0-nudP2N0yBMIHRCZVqwUGM5C3EVRE6d8ShU74qXzX_6Yag_aRWIKMfQ77v8HCAocj-g/w794-h482/Honeycam%202026-09-09%2010-50-10.gif"),
            (3, "Рывок с разворотом", 190,
             "Рывок с мечом, бьющим одну сторону, затем обратный проход по другой. Сторону выдаёт клинок: держит меч справа, значит, бьёт справа. На обратном пути удар всегда с противоположной стороны.",
             "AVvXsEjySulPX169mJSVr26UhQAZLXbWe9-bpdUKlHpVzkco-jMT94WTcIIHsmDFhRLTQZSU3dzp1Pj1nFFhT38OAsPfIJRW1j1AqbgyL4NQQpcUp6FLUR-Mfq3UUxoym48PiUrSWrHs3n5HbPZ4of-Ylg3eOfLhxzihhaTheASa6xDrs7KmvuQOjuHR3Ul_qg/w1107-h356/Honeycam%202026-09-09%2013-31-15.gif"),
        ],
    },
    {
        "id": "ashtarot", "name": "Ashtarot", "ko": "아슈타로테", "level": 4,
        "title": "Пронзающий реальность лунный свет", "opens": "9 декабря",
        "lead": "Проще, чем выглядит: по сложности как Morphe с первых уровней. Решают контратаки и взгляд на нужного игрока.",
        "item": None,
        "missions": {
            1: "Три успешные совместные контратаки",
            2: "Не окаменеть от глаза Медузы",
            3: "Уклониться от ударов отголоска и провести контратаку",
        },
        "mechs": [
            (1, "Совместная контратака", 251,
             "С каждым паттерном Ashtarot копит дебафф «красный меч». На пятом стаке гарантированно идёт совместная контратака. Вариантов четыре: удержание и притяжение, клоны в четыре стороны и шаг назад, обруч с телепортом к игроку с агро, обруч клона, а затем основного тела. Нужно три успеха из любых.",
             "AVvXsEh08UuHxD2RAfZcf7UIzJduoIhuatTcTm1Elfe8yycBWGzzIBRLu1Sp4UboxTXXvK3fheXI3xwkaLV6vrNvgNbd4fMqWCMo2EzkFMQZq-gfN2sw1xI3ZuKjhaE_b6nCfn589LTRfztcoYanoa_ACBeWkK098p7o6hLLlSqTcskO7gD1wLcf_DtQqlKNJw/w665-h536/Honeycam%202026-09-16%2017-12-20.gif"),
            (2, "Синий и красный глаз", 323,
             "Примерно раз в минуту над случайным игроком появляется шар. Синий, волны сходятся внутрь: трое остальных смотрят на него. Красный, волны расходятся: отворачиваются. Ориентир всегда игрок с шаром, не босс. Сам носитель проходит испытание автоматически. Шар со временем белеет, решайте быстро.",
             "AVvXsEiRd9Gn8vm-93_MACW-xs6hzju498KauHctOHpzzFrsGHAEZ8TWuZA5KPvKK_B5wOQUxpAjfRsmGrmVfmzsM1mvqXIMDClybrvDvdqPLAdcggFytzz6jKwxPgvPfVdlPB6Lp9FnMA0qg-F-3SbGb0P3MFts13WHR_Q3ZBl08Are_K_FP2rq9Gln2xTaGg/w600-h483/Honeycam%202026-09-16%2017-16-46.gif"),
            (3, "Внутрь, затем наружу", 381,
             "Зона окрашена по внешнему краю, а центр чистый: стойте внутри. Сразу после этого копья бьют в центр, и нужно выйти. Правило из корейского гайда: красная зона значит сначала внутрь, потом наружу.",
             "AVvXsEgtMBnaUJWB2b68FNgGf0hgvnkjwf5QTFpYFXPYhxo4EqFMGjDTtIUf_HCrXS8RMZYrwDrP_Ma-G4yF2eJFmyG7Dsvb0wZPlgQnWinUJ9k8yXOtUmmdVJNIdEWajFhUwhW4K8IxwixOKNPICNeiw2fc6ajTHzhLnER_94w5Kr0wfSOSuuG8PlyjlyZahw/w656-h529/Honeycam%202026-09-16%2017-14-58.gif"),
            (3, "Наружу, затем внутрь", 384,
             "Если в зону уходит эффект, центр опасен: выйдите наружу, затем вернитесь, увернувшись от второй волны. Синяя зона значит сначала наружу, потом внутрь.",
             "AVvXsEgx9NScYDmiegVy4lqNqwe1Tf9EXMTfto53v-A1NJTm2m04lWK-RixqBj6KAVUU93GtkFcdif5LaeyPYSKAil_tnuRb2QOHHNOrCXgb_fxF9XehqZKuiHE9-RANakeVUzef-Y_UE2rvQ-qZaD6z7a-qdeBqXZT7Xnwh4CelxKv239th72lGbCoGE7nI6g/w749-h445/Honeycam%202026-09-16%2017-19-45.gif"),
            (3, "Бумеранг и контратака", 408,
             "Вспышка, бумеранг идёт по внешнему кругу. Прижмитесь к боссу и сразу после удара контратакуйте. Агро часто меняется, поэтому держитесь группой: неудачная контратака значит удар и провал.",
             "AVvXsEgcOLubmaorKc8-DNNryi8ITjAYwmnJUP1Y2hSbzGsyob9YOFprVxJm_KUUrRFfNSXYs-pu3m7ovmT6dRDxBo9IxGBaJf9HiiX6DslOOijl9-4-MOEscRZ3yoDON6pkr0VM2SoxP2T4D4M3GRfeeyPyRB8dtPwMl3ztPYRyL864M2bo5fiaPrrLCTBkew/w643-h518/Honeycam%202026-09-16%2017-10-42.gif"),
            (3, "Медуза, лужи и контратака", 417,
             "Три цикла Медузы с лужами-темницами. Расходящийся глаз значит отвернуться, сходящийся значит смотреть. Лужи обходите. Для испытания важна только финальная контратака после вспышки, и хватит одного успешного игрока.",
             "AVvXsEi-_xfyZ9FWms2pndMfiVqkKGDIm7W8qMdgEemzUfYv-2X-wK-jnwZjQmhWnZ5-UNUUhw3yYSZD_TgZLNTW-5UEZGLhHIAnOR5pKiiGxL4xAU7etm0qrW2S80-MRup-LU9nIFjpF1nQJlCKOsqln7zT_yNycNgx9NM95lCS443e9BvWZUxUrKTNdjuXiw/w669-h397/Honeycam%202026-09-16%2017-40-23.gif"),
        ],
    },
    {
        "id": "firehorn", "name": "Firehorn", "ko": "파이어혼", "level": 5,
        "title": "Яростное пламя", "opens": "16 декабря",
        "lead": "Когда-то лёгкий рейд, здесь его делает трудным третье испытание: пять ударов отголоска, часть из них очень быстрые.",
        "item": None,
        "missions": {
            1: "Сбить фазу со столбом на 60 полосах, ни разу не получив урон",
            2: "Не наступить в горящие лужи метеоров",
            3: "Уклониться от пяти ударов отголоска",
        },
        "mechs": [
            (1, "60 полос: столб", 464,
             "Firehorn встаёт и хватает столб. Размахи медленные: отойдите, когда он замахивается, бейте, когда удар прошёл. Нужно сбить полосу под HP, не пропустив ни одного удара. Безопасные места: голова после удара в землю, бок после удара назад, спина после большого рывка.",
             "AVvXsEgxXcUvXbcfAus67eWUKvKRyuQhz72YubJVTQoQFM4ze1HQnHTMFEivPIzcIajTCH7ARRTqImCJ3yi8vdJSCxcp0wJmvFA8uM6PYwHUzXdEijAa6w71D8khyOVKe3jKMZ6FgVdpEUjAZuOJhD-tr4afFElNJQVW-Rw1pOpP_Or7s2nuovutYSwlOyKGPw/w706-h437/Honeycam%202026-09-23%2011-19-51.gif"),
            (1, "Серии под just guard", 510,
             "В фазе со столбом две атаки нужно заблокировать. Четыре вспышки подряд: можно уйти ему за спину, но он быстро разворачивается, проще отбежать и вернуться. Три удара столбом в землю и медленный последний: G примерно через две секунды, на движении вниз.",
             "AVvXsEjyYZkhyphenhyphenaXIFGVCkuBgkkRtJDRtekmpSz-mPQDiyNc7rjvv2tGhhdp0MoqN_bviy3EdiUunx93X-G8mCm7XHTUBj4xZm_tuhmaSyZDASqMrwbFUPj9KYqKPYw8_xK_jf4iEdmurzRhA8Kg0Bb-fz43Zu3FAfxQeYQF-X0Cqlofu8sRORJ4_npBCKK92RQ/w736-h456/Honeycam%202026-09-23%2011-18-52.gif"),
            (2, "Метеоры и лужи", 543,
             "Примерно через минуту после начала (по корейскому гайду на 70 и 15 полосах) Firehorn бьёт себя в грудь и сбивает всех с ног. Не уворачивайтесь, примите удар и сразу вставайте. Затем на каждого падают четыре метеора: бегите к краю. Лужи горят почти до конца боя, и кто в них наступит, проваливает испытание.",
             "AVvXsEg4uNpdhPe-0ANGNl7stubo56XNwEFFuLhQInsBPtFdxGQI-XkK-d31vbptNsB9IYQGrQZo3f68f4j1IpVLfbl62YpIYdIGA4ELxPMFjA2nQEwPtBiV7E84C7_dOAH0WIrdXdTRvNeB_Sh7izWCteVJ-A6a_h-9cy9WN0jR1Es8vd2NtQ1CTwaVY2LXDQ/w690-h427/Honeycam%202026-09-23%2011-52-55.gif"),
            (3, "Захват рогом", 610,
             "Вспышка, бросок вперёд и захват. Схваченного освобождает контратака, но лучше не попадаться. После 60 полос паттерн усилен: перед захватом Firehorn делает полный оборот, и бьёт уже всю площадь.",
             "AVvXsEi1p-bobPxxwkMHTKVH5ReVtLZXpFZQsr1ose_e6fEwkTSTf1PpbEVPauaOwUO-5lbqp-3qj132XWwpT1ycWtXdddbyFlS067CGC9iU8skZGWwblWj_cP0Yh-IcG4g4Kr64wfEoFS8s17vTsiv_HjdoWDNiujw7j8-ldTxf8jbwvCfEE3W8H98a3tlJdA/w653-h404/Honeycam%202026-09-23%2011-38-56.gif"),
            (3, "Таран", 655,
             "Firehorn выставляет руку и бросается вперёд. Просто не стойте перед ним, хвост тоже видно заранее. Кто стоит близко к линии, того сбивает.",
             "AVvXsEgcfPn9aG4kvMTD3VTvpP3PWWObHUc3y5qSgmkx7VVdAkt8X5Xpg6Y0yuijQzx44zSlCgmqK4CUPj7qgPMFsEoiWz_3T8AP2_U5G5lLz7mTCjEBXQRX5C1yhcIRLBPh7gXIq5hjLKGk5uTj5fVz0ABZ3ue48i3S_D8QfVFHI-3uH5hH5iL3VT3Avg53jg/w601-h381/Honeycam%202026-09-23%2012-28-01.gif"),
            (3, "Три прыжка", 662,
             "Три прыжка с лужами, затем удар по большой зоне. Безопасно внутри, там, где он приземлился. Отходите понемногу при каждом прыжке, чтобы успеть вернуться к нему. Огненные кольца на испытание не влияют.",
             "AVvXsEgAMLP-qTx8C_qLMt57Bx03qLdWO3yTLAIUudquNHDtYhOSVM9b90cFMiYlbRf9zs5CObjmFXRgmzQNCFUgtaH6ovYV-91dF1gxKGstL7GsZqqukd1FedtuK28tYt0BP-ivxDgbF_oSNXdBMHwbVOBIWLxsi7ZWKd7NPPBvixoBrkHtPrP6LW2F3qi0cw/w622-h385/Honeycam%202026-09-23%2011-47-49.gif"),
            (3, "Двойной конус", 694,
             "Два удара конусом вперёд. Вплотную к боссу тоже не безопасно: держите дистанцию, но не перед мордой. После 60 полос замах меняется на три удара в землю подряд.",
             "AVvXsEjhdpc6v2XrglifZe9FOMgz4jKKIfCnn88Tze-gLSUIIA5Y56ASZWPIA_HuKpXfXVipRCmaPip_LKARMKdRiE3KjWmsQ6Yn7y-QKlXlTQ-T7TrFQyunkfCRHk_WXm7zmJM0nLi9VMjKUV_jv7eBCSm3O61Q6XWdAhJDTqmM2NpijvgdsUHHPdRbGVtgYw/w749-h464/Honeycam%202026-09-23%2011-49-55.gif"),
            (3, "Вращение и шаг внутрь", 712,
             "Один оборот, затем вспышка. Увернувшись от оборота, сразу бегите к боссу: снаружи не безопасно. Если сбило, вставайте внутрь, а без навыка подъёма это смерть. При высоком пинге окно очень узкое.",
             "AVvXsEhI-WRIUOXg-m_u8sB2ZAkS7Gy2qP1j_m70BINLim6n7vJWiuMzi26eqbuonAOdUP4h6BRqjEzYMRYF6LbcIqELXfiu2ngp7Vpwqmos5gZI2p8cmcbC7pnI1sVUpiYzU0Vd5ixG0a3PGFXyFXQbeTYzTLe9bQ3fMcPleSSAs8k_1qkVTqowL4blEtSfRQ/w748-h463/Honeycam%202026-09-23%2011-40-02.gif"),
        ],
    },
    {
        "id": "lauriel", "name": "Lauriel", "ko": "라우리엘", "level": 6,
        "title": "Носитель вечности", "opens": "23 декабря",
        "lead": "Всё держится на баффе света: +20% к силе атаки на 60 секунд, минус 2 секунды за каждый пропущенный удар.",
        "item": None,
        "missions": {
            1: "Убить босса, ни разу не попав в зону копий",
            2: "Ни на секунду не потерять бафф света",
            3: "Уклониться от четырёх ударов отголоска",
        },
        "mechs": [
            (2, "Старт: два just guard", 745,
             "Бой открывается двумя блоками подряд. Успех даёт лужу с баффом света: +20% к силе атаки на 60 секунд. Встаньте в неё, и бафф получат и те, у кого его нет.",
             "AVvXsEix1OC7OHpD4vhPpMqi9D2iiZhP-ev9noZK1JJvtHtz44mUjUvK-M1_FTQkdEGEOXrTmZ8YTwheEA-qMlvHUx9SGh3ulVXYdSeY-6_53QLbAXW1Gs6oGuSTs7vri4fHHN5B8121d7JZ0tDzDFEDrzD8EgVcWYu3v_W0R5vp4M59BjQV3c5GQ3PPAfcw_A/w687-h494/Honeycam%202026-09-30%2010-50-42.gif"),
            (1, "Зеркало и копья", 780,
             "Примерно раз в минуту Lauriel направляет зеркало на игрока с агро, остальные трое получают прямоугольник. Он висит, пока босса не сбить, а шкала сбития высокая. Таймер дебаффа подсказывает момент: к нулю уходите к краю и ставьте зону там. Игрок с агро уводит босса в сторону. Плохую зону не убрать, проще перезапустить.",
             "AVvXsEiOEku7FFbpvLMcd9qZaud5zTjodabSITlbP2wkfo3wG1Ang0zQ7dpoQ4cbqSQuG97aB6UA1vax2IfH8B6RMgVHcoXpGUrG1I_nrU8dXUtmaLEaqoU4Z8B43COmfKnBJpFzra-9DpE6xKVShxMcD5giLNVglYsso4goOoHlWTRfa_1ifxfGcExBfUymiQ/w652-h375/Honeycam%202026-09-30%2010-54-40.gif"),
            (2, "Продление баффа", 845,
             "Каждые 30–40 секунд Lauriel даёт блок или контратаку. Блок: два подряд, хватит первого. Контратака: бэкстеп дважды, первый обойти, на втором контратаковать. Успешный игрок получает ауру, и остальные обновляют бафф рядом с ним. Пропущенные удары съедают время быстрее, чем идут обновления, так что уважайте паттерны.",
             "AVvXsEhmdBd1kM3pD-TQaw0tcO6IB9pJpt9VwVLwSuk1iTUzdKY8n8ifycLcIldnD_GcwGdr_eHJS4_2_p8oSuBVocA-3pDtIMiVFZplJgNsALWlROQR3-mxC9FkBoGDt1bTxPPauaRwQ03T3F45BwhhprIPLmFjkiLh4KWKLq-tv5riwbJ0CJBvzUSwF6ZNZg/w701-h504/Honeycam%202026-09-30%2010-33-43.gif"),
            (3, "Молот", 921,
             "Захват молотом и кольцевые лужи: под них попадать можно. В конце медленный блок. Сначала будет жёлтая вспышка, это приманка; жмите G после второй, фиолетовой.",
             "AVvXsEhlotTDIbaPleYvcbiysPQ0O-Ue8AYSmPlUJZ7892G5HkdCFxIn9-Wt9a29xGTpNiZqdfmuI0AyFFYj376xnNydBWBul2KI0-rpZxnudumMcWzIYC_LW51EioK2wGCKr15Ynvj0Deyrr5iUvr5RtHQoJ_4F-7uUTnm7LMKslpucOpgKsU7hkxIeHZSFcg/w786-h452/Honeycam%202026-09-30%2011-07-46.gif"),
            (3, "Коса", 963,
             "Коса гоняется за игроками и запирает пойманных. Двигайтесь не переставая. Затем Lauriel стягивает всех к себе и бьёт большим кругом: именно этот удар проваливает испытание.",
             "AVvXsEjbkQ3hJCNYQffhY2uWymPXM0PNBc5h8t7yJbqKX1lzD4VdblW4XUZ3nXyiJuOtPRQ4JjaWAEf_NGqBacKzErqLqpV0LsSmLjb-hUJGFMOuUT7JcFhIa83LmoI1dfnKxIaCUSj3wwPZ0RL0S9UHyPu5MFOr-MYAEPulMx1C1FoYj90HcHjyfmivzNu_-A/w631-h363/Honeycam%202026-09-30%2011-09-43.gif"),
            (3, "Лук", 996,
             "Стрелы и прямоугольники на игроках: первые стрелы и зоны на испытание не влияют, но оглушают. Уворачиваться нужно от последнего выстрела, широким конусом после вспышки.",
             "AVvXsEgeztFtVzUP1x2Nekb5FMgZR1JEvsZoU4xtAcrt-ndHLoqWajaRPzxqVFJWsnBtJpy2pgk8X_A__W0P0dOx_jBchCaOrfWDh8K8QWEUXTPVtNj0tbUSD_8HvMZTurXfOrq-04l6niDfyfPzPd3334PDeZyNoy6ZxOqYYs0-zOPqKkAq05nhxCi8DwUYKQ/w645-h371/Honeycam%202026-09-30%2011-11-44.gif"),
            (3, "Лужи-темницы", 1015,
             "Лужи ползут за игроками и запирают. Сами они испытание не проваливают, но запертый не успеет к финалу. В конце блок: G сразу на вспышке, видеть босса вблизи не обязательно.",
             "AVvXsEjr18dxUYSnUJfjUBTud3NjC65Lnx3C8UYYBrIJofsD2XKWaxd2ikw-VlMPUeHAPeJKUxPLqWCK9HvhkBiDDn2bTEh2ZJjTu-ekTQAtSV0soLhjJ0ndgeoHlAjh56hyphenhyphen9R4gBXefUm4-w8xLgXBPMjgyBYOzNh12ctE1Rp_dMuW1gA95CASrbfFGAMTJuQ/w587-h447/Honeycam%202026-09-30%2011-16-04.gif"),
        ],
    },
]

ARROW = ('<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/>'
         '<path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>')
e = html.escape


def boss_section(b, flip):
    bid = b["id"]
    tabs, panels = [], []
    for m in (1, 2, 3):
        items = [x for x in b["mechs"] if x[0] == m]
        if not items:
            continue
        tabs.append(f'<p class="guide__group t-label">Испытание {m}</p>')
        for i, (mission, title, sec, desc, tail) in enumerate(b["mechs"]):
            if mission != m:
                continue
            pid = f"{bid}-{i}"
            first = not panels
            tabs.append(
                f'<button class="guide__tab" type="button" role="tab" id="{pid}-t" aria-controls="{pid}" '
                f'aria-selected="{"true" if first else "false"}"{"" if first else " tabindex=\"-1\""}>'
                f'<span>{e(title)}</span><span class="guide__time mono">{ts(sec)}</span></button>')
            panels.append(
                f'<div class="guide__panel" role="tabpanel" id="{pid}" aria-labelledby="{pid}-t"{"" if first else " hidden"}>'
                f'<div class="guide__gif"><img src="{gif(tail)}" alt="{e(b["name"])}: {e(title.lower())}, запись боя" '
                f'width="480" height="290" {"fetchpriority=\"low\"" if first else ""} loading="lazy" decoding="async" '
                f'referrerpolicy="no-referrer" data-source="inven" data-subject="{e(b["name"])} {e(title)}"></div>'
                f'<div class="guide__text">'
                f'<p class="t-label muted">Испытание {mission}. {e(b["missions"][mission])}</p>'
                f'<h3>{e(title)}</h3><p>{e(desc)}</p>'
                f'<a class="link" href="{VIDEO_URL}?t={sec}" target="_blank" rel="noopener">Смотреть в видео с {ts(sec)}</a>'
                f'</div></div>')
    item = f'<p class="muted">Боевой предмет: {e(b["item"])}</p>' if b["item"] else ""
    list_cls = "span-3" + (" start-10" if flip else "")
    view_cls = "span-9" + ("" if flip else " start-4")
    order = (f'<div class="guide__view {view_cls}">{"".join(panels)}</div>'
             f'<div class="guide__list {list_cls}" role="tablist" aria-label="Механики: {b["name"]}" aria-orientation="vertical">{"".join(tabs)}</div>'
             ) if flip else (
             f'<div class="guide__list {list_cls}" role="tablist" aria-label="Механики: {b["name"]}" aria-orientation="vertical">{"".join(tabs)}</div>'
             f'<div class="guide__view {view_cls}">{"".join(panels)}</div>')
    return f'''
  <section class="section guide{" guide--flip" if flip else ""}" id="{bid}" aria-labelledby="{bid}-h">
    <div class="wrap">
      <div class="grid guide__head">
        <h2 class="span-7" id="{bid}-h">{b["name"]}. <span class="muted">Уровень {b["level"]}, {b["opens"]}.</span></h2>
        <div class="guide__meta span-5 start-8">
          <p>{e(b["lead"])}</p>
          {item}
        </div>
      </div>
      <div class="grid grid--top">{order}</div>
    </div>
  </section>'''


def page():
    bosses = "".join(boss_section(b, i % 2 == 1) for i, b in enumerate(BOSSES))
    css = Path(__file__).with_name("page.css").read_text()
    tpl = Path(__file__).with_name("page.html").read_text()
    return tpl.replace("{{BOSSES}}", bosses).replace("{{CSS}}", css).replace("{{VIDEO_URL}}", VIDEO_URL) \
        .replace("{{INVEN_P}}", INVEN["prokel"]).replace("{{INVEN_A}}", INVEN["ashtarot"]) \
        .replace("{{INVEN_F}}", INVEN["firehorn"]).replace("{{INVEN_L}}", INVEN["lauriel"])


if __name__ == "__main__":
    out = Path(__file__).with_name("index.html")
    out.write_text(page())
    print("wrote", out)
