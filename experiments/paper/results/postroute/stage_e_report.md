# Этап E: post-route анализ (abc_dch/full, verified)

## block N=16 asap7

- сетей: 16; uncertified candidates: 0
- tau-b(delay)=0.587; tau-b(ADP)=0.471
- post-route Pareto (within evaluated set): D=10, D=11, D=13, D=14, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=15, D=8, D=9, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=11.49 pr_delay=865.3117111734332 pr_pareto=True unit_pareto=True

## block N=16 nangate45

- сетей: 16; uncertified candidates: 0
- tau-b(delay)=0.797; tau-b(ADP)=0.343
- post-route Pareto (within evaluated set): D=10, D=11, D=13, D=14, D=15, D=9, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=15, D=8, D=9, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=115.44 pr_delay=944.7950199970023 pr_pareto=True unit_pareto=True

## block N=32 asap7

- сетей: 31; uncertified candidates: 0
- tau-b(delay)=0.614; tau-b(ADP)=0.351
- post-route Pareto (within evaluated set): D=15, D=19, D=24, D=25, D=28, D=30, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=12, D=13, D=14, D=15, D=16, D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=18.69 pr_delay=1492.359791299691 pr_pareto=True unit_pareto=True

## block N=32 nangate45

- сетей: 31; uncertified candidates: 0
- tau-b(delay)=0.849; tau-b(ADP)=0.192
- post-route Pareto (within evaluated set): D=14, D=15, D=17, D=18, D=19, D=23, D=24, D=25, D=27, D=28, D=29, D=30, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=12, D=13, D=14, D=15, D=16, D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=198.44 pr_delay=1658.0178341385476 pr_pareto=True unit_pareto=True

## block N=64 asap7

- сетей: 61; uncertified candidates: 0
- tau-b(delay)=0.602; tau-b(ADP)=0.283
- post-route Pareto (within evaluated set): D=24, D=27, D=30, D=33, D=36, D=40, D=45, D=48, D=49, D=52, D=55, D=57, D=58, D=60, D=61, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, D=31, D=32, D=33, D=34, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, D=46, D=47, D=48, D=49, D=50, D=51, D=52, D=53, D=54, D=55, D=56, D=57, D=58, D=59, D=60, D=61, D=62, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=33.69 pr_delay=3081.4906182285995 pr_pareto=True unit_pareto=True

## block N=64 nangate45

- сетей: 61; uncertified candidates: 0
- tau-b(delay)=0.884; tau-b(ADP)=0.36
- post-route Pareto (within evaluated set): D=24, D=26, D=27, D=28, D=29, D=30, D=33, D=34, D=36, D=37, D=38, D=45, D=47, D=49, D=51, D=52, D=53, D=55, D=57, D=59, D=61, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, D=31, D=32, D=33, D=34, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, D=46, D=47, D=48, D=49, D=50, D=51, D=52, D=53, D=54, D=55, D=56, D=57, D=58, D=59, D=60, D=61, D=62, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=364.42 pr_delay=3417.78982893004 pr_pareto=True unit_pareto=True

## d05 N=16 asap7

- сетей: 17; uncertified candidates: 0
- tau-b(delay)=0.388; tau-b(ADP)=-0.045
- post-route Pareto (within evaluated set): D=13, D=14, D=15, D=17, D=18, D=19, D=20, D=21, ref:kogge_stone, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=15, D=16, D=17, D=18, D=19, D=20, D=21, D=9, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=14', 'D=15', 'D=18']
    vs D=14: area 6.3%, delay 1.3%
    vs D=15: area 1.6%, delay 3.5%
    vs D=18: area 7.7%, delay 1.3%
- ripple: pr_area=11.49 pr_delay=1169.7213198047507 pr_pareto=True unit_pareto=True

## d05 N=16 nangate45

- сетей: 17; uncertified candidates: 0
- tau-b(delay)=0.791; tau-b(ADP)=0.104
- post-route Pareto (within evaluated set): D=11, D=12, D=13, D=15, D=18, D=19, D=20, D=21, D=9, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=15, D=16, D=17, D=18, D=19, D=20, D=21, D=9, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=115.44 pr_delay=1259.5791076819296 pr_pareto=True unit_pareto=True

## d05 N=32 asap7

- сетей: 33; uncertified candidates: 0
- tau-b(delay)=0.798; tau-b(ADP)=-0.084
- post-route Pareto (within evaluated set): D=19, D=20, D=21, D=25, D=28, D=30, D=31, D=34, D=36, D=39, D=40, D=42, D=43, D=45, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, D=31, D=32, D=33, D=34, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=18.69 pr_delay=2447.2175397249885 pr_pareto=True unit_pareto=True

## d05 N=32 nangate45

- сетей: 33; uncertified candidates: 0
- tau-b(delay)=0.92; tau-b(ADP)=0.027
- post-route Pareto (within evaluated set): D=20, D=21, D=23, D=27, D=28, D=29, D=30, D=31, D=32, D=33, D=34, D=35, D=36, D=38, D=40, D=42, D=43, D=44, ref:kogge_stone, ref:ripple
- unit Pareto: D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, D=31, D=32, D=33, D=34, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=20', 'D=21']
    vs D=20: area 3.4%, delay 3.2%
    vs D=21: area 3.9%, delay 0.5%
- ripple: pr_area=198.44 pr_delay=2661.510345447482 pr_pareto=True unit_pareto=True

## d05 N=64 asap7

- сетей: 64; uncertified candidates: 0
- tau-b(delay)=0.777; tau-b(ADP)=0.341
- post-route Pareto (within evaluated set): D=33, D=35, D=37, D=38, D=39, D=40, D=41, D=43, D=44, D=45, D=48, D=50, D=53, D=56, D=59, D=62, D=65, D=71, D=74, D=77, D=80, D=83, D=85, D=86, D=88, D=89, D=92, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=33, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, D=46, D=47, D=48, D=49, D=50, D=51, D=52, D=53, D=54, D=55, D=56, D=57, D=58, D=59, D=60, D=61, D=62, D=63, D=64, D=65, D=66, D=67, D=68, D=69, D=70, D=71, D=72, D=73, D=74, D=75, D=76, D=77, D=78, D=79, D=80, D=81, D=82, D=83, D=84, D=85, D=86, D=87, D=88, D=89, D=90, D=91, D=92, D=93, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=33.69 pr_delay=5171.184369601178 pr_pareto=True unit_pareto=True

## d05 N=64 nangate45

- сетей: 64; uncertified candidates: 0
- tau-b(delay)=0.935; tau-b(ADP)=-0.006
- post-route Pareto (within evaluated set): D=44, D=45, D=49, D=51, D=53, D=55, D=56, D=59, D=61, D=63, D=65, D=66, D=69, D=71, D=72, D=73, D=75, D=76, D=77, D=78, D=79, D=80, D=81, D=83, D=85, D=86, D=88, D=90, D=91, D=92, D=93, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=33, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, D=46, D=47, D=48, D=49, D=50, D=51, D=52, D=53, D=54, D=55, D=56, D=57, D=58, D=59, D=60, D=61, D=62, D=63, D=64, D=65, D=66, D=67, D=68, D=69, D=70, D=71, D=72, D=73, D=74, D=75, D=76, D=77, D=78, D=79, D=80, D=81, D=82, D=83, D=84, D=85, D=86, D=87, D=88, D=89, D=90, D=91, D=92, D=93, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=364.42 pr_delay=5640.832689834951 pr_pareto=True unit_pareto=True

## latebit N=16 asap7

- сетей: 18; uncertified candidates: 0
- tau-b(delay)=0.49; tau-b(ADP)=0.647
- post-route Pareto (within evaluated set): D=16, D=17, ref:ripple
- unit Pareto: ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=16', 'D=17', 'D=18', 'D=19', 'ref:ripple']
    vs D=16: area 20.2%, delay 1.5%
    vs D=17: area 19.7%, delay 1.7%
    vs D=18: area 19.5%, delay 1.7%
    vs D=19: area 19.2%, delay 1.7%
    vs ref:ripple: area 20.2%, delay 1.5%
- ripple: pr_area=11.49 pr_delay=1471.828436905298 pr_pareto=True unit_pareto=True

## latebit N=16 nangate45

- сетей: 18; uncertified candidates: 0
- tau-b(delay)=0.46; tau-b(ADP)=0.695
- post-route Pareto (within evaluated set): D=17, ref:ripple
- unit Pareto: ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=17', 'D=18', 'D=19', 'ref:ripple']
    vs D=17: area 22.8%, delay 0.3%
    vs D=18: area 22.5%, delay 0.2%
    vs D=19: area 22.1%, delay 0.1%
    vs ref:ripple: area 23.2%, delay 0.0%
- ripple: pr_area=115.44 pr_delay=1534.837035244152 pr_pareto=True unit_pareto=True

## latebit N=32 asap7

- сетей: 34; uncertified candidates: 0
- tau-b(delay)=0.722; tau-b(ADP)=0.818
- post-route Pareto (within evaluated set): D=33, D=34, ref:ripple
- unit Pareto: ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=32', 'D=33', 'D=34', 'D=36', 'ref:ripple']
    vs D=32: area 20.3%, delay 0.9%
    vs D=33: area 19.7%, delay 1.0%
    vs D=34: area 20.3%, delay 1.0%
    vs D=36: area 18.8%, delay 0.1%
    vs ref:ripple: area 20.5%, delay 1.0%
- ripple: pr_area=18.69 pr_delay=3064.3503290406215 pr_pareto=True unit_pareto=True

## latebit N=32 nangate45

- сетей: 34; uncertified candidates: 0
- tau-b(delay)=0.686; tau-b(ADP)=0.843
- post-route Pareto (within evaluated set): D=34, ref:brent_kung, ref:ripple
- unit Pareto: ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=198.44 pr_delay=3138.1026666110756 pr_pareto=True unit_pareto=True

## latebit N=64 asap7

- сетей: 66; uncertified candidates: 0
- tau-b(delay)=0.743; tau-b(ADP)=0.807
- post-route Pareto (within evaluated set): D=65, D=66, ref:ripple
- unit Pareto: ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=64', 'D=65', 'D=66', 'D=68', 'D=69', 'ref:ripple']
    vs D=64: area 31.0%, delay 0.7%
    vs D=65: area 31.1%, delay 0.9%
    vs D=66: area 31.1%, delay 0.9%
    vs D=68: area 30.7%, delay 0.2%
    vs D=69: area 30.6%, delay 0.2%
    vs ref:ripple: area 31.2%, delay 0.9%
- ripple: pr_area=33.69 pr_delay=6282.796949363956 pr_pareto=True unit_pareto=True

## latebit N=64 nangate45

- сетей: 66; uncertified candidates: 0
- tau-b(delay)=0.774; tau-b(ADP)=0.871
- post-route Pareto (within evaluated set): ref:ripple
- unit Pareto: ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=64', 'D=65', 'D=66', 'ref:ripple']
    vs D=64: area 34.9%, delay 0.1%
    vs D=65: area 34.8%, delay 0.2%
    vs D=66: area 34.7%, delay 0.2%
    vs ref:ripple: area 35.1%, delay 0.2%
- ripple: pr_area=364.42 pr_delay=6344.131442403977 pr_pareto=True unit_pareto=True

## m05 N=16 asap7

- сетей: 17; uncertified candidates: 0
- tau-b(delay)=0.098; tau-b(ADP)=0.317
- post-route Pareto (within evaluated set): D=14, D=17, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=9, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=10', 'D=11', 'D=12', 'D=13', 'D=14', 'D=16', 'D=17', 'D=20', 'D=9', 'ref:ripple']
    vs D=10: area 7.5%, delay 1.1%
    vs D=11: area 16.0%, delay 2.1%
    vs D=12: area 18.6%, delay 1.7%
    vs D=13: area 9.5%, delay 1.1%
    vs D=14: area 20.2%, delay 2.1%
    vs D=16: area 12.2%, delay 1.5%
    vs D=17: area 15.9%, delay 3.2%
    vs D=20: area 2.6%, delay 3.1%
    vs D=9: area 14.8%, delay 1.1%
    vs ref:ripple: area 20.2%, delay 2.1%
- ripple: pr_area=11.49 pr_delay=819.0800260265974 pr_pareto=True unit_pareto=True

## m05 N=16 nangate45

- сетей: 17; uncertified candidates: 0
- tau-b(delay)=0.361; tau-b(ADP)=0.5
- post-route Pareto (within evaluated set): D=11, D=13, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=9, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=10', 'D=11', 'D=12', 'D=13', 'D=14', 'D=16', 'D=17', 'D=18', 'D=19', 'D=20', 'D=9', 'ref:ripple']
    vs D=10: area 12.4%, delay 3.2%
    vs D=11: area 17.2%, delay 6.1%
    vs D=12: area 17.5%, delay 3.3%
    vs D=13: area 21.2%, delay 6.0%
    vs D=14: area 22.5%, delay 2.7%
    vs D=16: area 19.8%, delay 2.0%
    vs D=17: area 4.6%, delay 1.0%
    vs D=18: area 3.5%, delay 0.5%
    vs D=19: area 9.4%, delay 5.3%
    vs D=20: area 2.8%, delay 0.2%
    vs D=9: area 12.4%, delay 6.1%
    vs ref:ripple: area 23.2%, delay 3.0%
- ripple: pr_area=115.44 pr_delay=846.1511491475449 pr_pareto=True unit_pareto=True

## m05 N=32 asap7

- сетей: 33; uncertified candidates: 0
- tau-b(delay)=0.309; tau-b(ADP)=0.277
- post-route Pareto (within evaluated set): D=17, D=26, D=29, ref:ripple
- unit Pareto: D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=17', 'D=18', 'D=23', 'D=24', 'D=26', 'D=29', 'D=34', 'D=35', 'D=37', 'ref:ripple']
    vs D=17: area 9.2%, delay 0.3%
    vs D=18: area 10.8%, delay 0.1%
    vs D=23: area 13.5%, delay 0.0%
    vs D=24: area 15.1%, delay 0.1%
    vs D=26: area 15.9%, delay 0.3%
    vs D=29: area 18.4%, delay 0.2%
    vs D=34: area 15.0%, delay 0.3%
    vs D=35: area 16.4%, delay 0.0%
    vs D=37: area 16.1%, delay 0.1%
    vs ref:ripple: area 20.5%, delay 0.1%
- ripple: pr_area=18.69 pr_delay=1624.188339377497 pr_pareto=True unit_pareto=True

## m05 N=32 nangate45

- сетей: 33; uncertified candidates: 0
- tau-b(delay)=0.366; tau-b(ADP)=0.33
- post-route Pareto (within evaluated set): D=21, D=27, D=29, ref:ripple
- unit Pareto: D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=17', 'D=18', 'D=19', 'D=20', 'D=21', 'D=22', 'D=23', 'D=24', 'D=25', 'D=26', 'D=27', 'D=28', 'D=29', 'D=30', 'D=32', 'D=33', 'D=35', 'D=36', 'D=37', 'D=38', 'D=39', 'D=40', 'ref:ripple']
    vs D=17: area 15.9%, delay 2.9%
    vs D=18: area 18.9%, delay 1.4%
    vs D=19: area 18.4%, delay 3.0%
    vs D=20: area 20.8%, delay 1.2%
    vs D=21: area 21.0%, delay 3.1%
    vs D=22: area 22.7%, delay 1.3%
    vs D=23: area 23.7%, delay 3.1%
    vs D=24: area 24.6%, delay 1.5%
    vs D=25: area 26.3%, delay 3.0%
    vs D=26: area 26.5%, delay 1.6%
    vs D=27: area 29.0%, delay 3.1%
    vs D=28: area 29.1%, delay 1.1%
    vs D=29: area 31.1%, delay 3.0%
    vs D=30: area 31.7%, delay 1.7%
    vs D=32: area 28.9%, delay 1.0%
    vs D=33: area 11.6%, delay 0.2%
    vs D=35: area 24.9%, delay 2.9%
    vs D=36: area 8.7%, delay 0.2%
    vs D=37: area 26.3%, delay 1.5%
    vs D=38: area 24.3%, delay 1.5%
    vs D=39: area 20.4%, delay 1.7%
    vs D=40: area 21.4%, delay 1.0%
    vs ref:ripple: area 32.1%, delay 1.7%
- ripple: pr_area=198.44 pr_delay=1648.7097243000903 pr_pareto=True unit_pareto=True

## m05 N=64 asap7

- сетей: 65; uncertified candidates: 0
- tau-b(delay)=0.197; tau-b(ADP)=0.226
- post-route Pareto (within evaluated set): D=71, D=82, ref:ripple
- unit Pareto: D=33, D=34, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, D=46, D=47, D=48, D=49, D=50, D=51, D=52, D=53, D=54, D=55, D=56, D=57, D=58, D=59, D=60, D=61, D=62, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=33', 'D=34', 'D=35', 'D=36', 'D=37', 'D=38', 'D=39', 'D=40', 'D=41', 'D=42', 'D=43', 'D=44', 'D=45', 'D=46', 'D=47', 'D=48', 'D=49', 'D=50', 'D=51', 'D=52', 'D=53', 'D=54', 'D=55', 'D=56', 'D=57', 'D=58', 'D=59', 'D=60', 'D=61', 'D=62', 'D=64', 'D=65', 'D=66', 'D=67', 'D=68', 'D=69', 'D=70', 'D=71', 'D=72', 'D=73', 'D=74', 'D=75', 'D=76', 'D=77', 'D=78', 'D=79', 'D=80', 'D=81', 'D=82', 'D=83', 'D=84', 'ref:ripple']
    vs D=33: area 20.2%, delay 1.5%
    vs D=34: area 13.5%, delay 0.8%
    vs D=35: area 20.5%, delay 1.9%
    vs D=36: area 21.3%, delay 1.7%
    vs D=37: area 14.1%, delay 0.8%
    vs D=38: area 21.7%, delay 1.8%
    vs D=39: area 22.4%, delay 1.4%
    vs D=40: area 14.0%, delay 0.6%
    vs D=41: area 22.6%, delay 1.9%
    vs D=42: area 23.6%, delay 1.5%
    vs D=43: area 13.7%, delay 0.6%
    vs D=44: area 23.8%, delay 1.8%
    vs D=45: area 24.8%, delay 1.6%
    vs D=46: area 13.4%, delay 0.6%
    vs D=47: area 25.0%, delay 1.9%
    vs D=48: area 26.0%, delay 1.5%
    vs D=49: area 13.1%, delay 0.5%
    vs D=50: area 26.1%, delay 2.0%
    vs D=51: area 27.2%, delay 1.7%
    vs D=52: area 12.8%, delay 0.8%
    vs D=53: area 27.3%, delay 1.8%
    vs D=54: area 28.3%, delay 1.7%
    vs D=55: area 12.5%, delay 0.6%
    vs D=56: area 28.5%, delay 1.7%
    vs D=57: area 29.5%, delay 1.3%
    vs D=58: area 12.2%, delay 0.6%
    vs D=59: area 29.7%, delay 1.6%
    vs D=60: area 30.7%, delay 1.4%
    vs D=61: area 12.3%, delay 0.7%
    vs D=62: area 31.0%, delay 1.9%
    vs D=64: area 15.8%, delay 0.7%
    vs D=65: area 28.6%, delay 1.9%
    vs D=66: area 16.1%, delay 0.9%
    vs D=67: area 11.6%, delay 0.9%
    vs D=68: area 12.9%, delay 0.6%
    vs D=69: area 28.8%, delay 1.8%
    vs D=70: area 28.8%, delay 1.4%
    vs D=71: area 27.2%, delay 2.4%
    vs D=72: area 28.6%, delay 1.0%
    vs D=73: area 26.6%, delay 2.1%
    vs D=74: area 12.0%, delay 1.5%
    vs D=75: area 8.4%, delay 0.6%
    vs D=76: area 25.3%, delay 1.8%
    vs D=77: area 25.1%, delay 1.8%
    vs D=78: area 25.4%, delay 1.1%
    vs D=79: area 13.0%, delay 0.9%
    vs D=80: area 23.9%, delay 2.0%
    vs D=81: area 24.1%, delay 0.7%
    vs D=82: area 15.4%, delay 2.6%
    vs D=83: area 22.8%, delay 0.8%
    vs D=84: area 20.0%, delay 1.5%
    vs ref:ripple: area 31.2%, delay 2.0%
- ripple: pr_area=33.69 pr_delay=3229.009504224223 pr_pareto=True unit_pareto=True

## m05 N=64 nangate45

- сетей: 65; uncertified candidates: 0
- tau-b(delay)=0.52; tau-b(ADP)=0.307
- post-route Pareto (within evaluated set): D=33, D=35, D=55, D=59, D=61, D=62, D=67, ref:ripple
- unit Pareto: D=33, D=34, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, D=46, D=47, D=48, D=49, D=50, D=51, D=52, D=53, D=54, D=55, D=56, D=57, D=58, D=59, D=60, D=61, D=62, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=33', 'D=34', 'D=35', 'D=36', 'D=37', 'D=38', 'D=39', 'D=40', 'D=41', 'D=42', 'D=43', 'D=44', 'D=45', 'D=46', 'D=47', 'D=48', 'D=49', 'D=50', 'D=51', 'D=52', 'D=53', 'D=54', 'D=55', 'D=56', 'D=57', 'D=58', 'D=59', 'D=60', 'D=61', 'D=62', 'D=64', 'D=65', 'D=66', 'D=67', 'D=68', 'D=69', 'D=70', 'D=71', 'D=72', 'D=73', 'D=74', 'D=75', 'D=76', 'D=77', 'D=78', 'D=79', 'D=82', 'ref:ripple']
    vs D=33: area 15.7%, delay 2.1%
    vs D=34: area 20.3%, delay 0.9%
    vs D=35: area 17.0%, delay 2.0%
    vs D=36: area 21.3%, delay 0.7%
    vs D=37: area 18.4%, delay 1.8%
    vs D=38: area 22.3%, delay 0.7%
    vs D=39: area 19.8%, delay 1.8%
    vs D=40: area 23.3%, delay 0.8%
    vs D=41: area 21.1%, delay 1.9%
    vs D=42: area 24.3%, delay 0.8%
    vs D=43: area 22.5%, delay 1.7%
    vs D=44: area 25.2%, delay 0.6%
    vs D=45: area 23.9%, delay 1.8%
    vs D=46: area 26.2%, delay 0.6%
    vs D=47: area 25.2%, delay 1.8%
    vs D=48: area 27.2%, delay 0.8%
    vs D=49: area 26.6%, delay 1.8%
    vs D=50: area 28.2%, delay 0.6%
    vs D=51: area 28.0%, delay 1.8%
    vs D=52: area 29.2%, delay 0.5%
    vs D=53: area 29.4%, delay 1.9%
    vs D=54: area 30.2%, delay 0.8%
    vs D=55: area 30.7%, delay 2.0%
    vs D=56: area 31.2%, delay 0.6%
    vs D=57: area 32.1%, delay 1.8%
    vs D=58: area 32.2%, delay 0.6%
    vs D=59: area 33.5%, delay 1.9%
    vs D=60: area 33.6%, delay 0.9%
    vs D=61: area 34.6%, delay 1.8%
    vs D=62: area 34.9%, delay 0.9%
    vs D=64: area 31.9%, delay 0.9%
    vs D=65: area 13.1%, delay 0.4%
    vs D=66: area 15.1%, delay 0.1%
    vs D=67: area 31.4%, delay 1.9%
    vs D=68: area 13.1%, delay 0.3%
    vs D=69: area 32.1%, delay 0.9%
    vs D=70: area 30.9%, delay 0.8%
    vs D=71: area 29.0%, delay 0.6%
    vs D=72: area 28.3%, delay 0.8%
    vs D=73: area 25.5%, delay 0.7%
    vs D=74: area 14.4%, delay 0.4%
    vs D=75: area 12.7%, delay 0.2%
    vs D=76: area 9.9%, delay 0.3%
    vs D=77: area 26.4%, delay 0.7%
    vs D=78: area 11.4%, delay 0.3%
    vs D=79: area 12.3%, delay 0.4%
    vs D=82: area 12.9%, delay 0.4%
    vs ref:ripple: area 35.1%, delay 0.7%
- ripple: pr_area=364.42 pr_delay=3269.195580912765 pr_pareto=True unit_pareto=True

## rand_q N=16 asap7

- сетей: 50; uncertified candidates: 0
- tau-b(delay)=0.379; tau-b(ADP)=0.151
- post-route Pareto (within evaluated set): D=115457/5000, D=25049/1250, D=26299/1250, D=70457/5000, D=85457/5000, ref:kogge_stone, ref:ripple, ref:sklansky
- unit Pareto: D=101971/5000, D=106971/5000, D=17549/1250, D=65561/5000, D=66971/5000, D=70457/5000, D=71971/5000, D=76971/5000, D=81971/5000, D=86971/5000, D=91971/5000, D=96971/5000, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=115457/5000', 'D=17549/1250', 'D=18799/1250', 'D=70457/5000', 'D=71971/5000', 'D=75457/5000', 'D=95457/5000']
    vs D=115457/5000: area 13.7%, delay 1.3%
    vs D=17549/1250: area 5.4%, delay 1.0%
    vs D=18799/1250: area 2.0%, delay 0.5%
    vs D=70457/5000: area 4.0%, delay 1.6%
    vs D=71971/5000: area 3.8%, delay 1.1%
    vs D=75457/5000: area 1.0%, delay 0.8%
    vs D=95457/5000: area 5.3%, delay 0.4%
- ripple: pr_area=11.49 pr_delay=1400.9629012434743 pr_pareto=True unit_pareto=True

## rand_q N=16 nangate45

- сетей: 50; uncertified candidates: 0
- tau-b(delay)=0.611; tau-b(ADP)=0.247
- post-route Pareto (within evaluated set): D=105561/5000, D=106971/5000, D=110561/5000, D=18799/1250, D=23799/1250, D=25049/1250, D=27549/1250, D=71971/5000, D=76971/5000, D=85457/5000, D=90457/5000, D=95457/5000, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=101971/5000, D=106971/5000, D=17549/1250, D=65561/5000, D=66971/5000, D=70457/5000, D=71971/5000, D=76971/5000, D=81971/5000, D=86971/5000, D=91971/5000, D=96971/5000, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=115.44 pr_delay=1502.864166447182 pr_pareto=True unit_pareto=True

## rand_q N=32 asap7

- сетей: 29; uncertified candidates: 5
- tau-b(delay)=0.451; tau-b(ADP)=0.113
- post-route Pareto (within evaluated set): D=315813/10000, D=345813/10000, D=375813/10000, D=405813/10000, ref:ripple
- unit Pareto: D=119009/5000, D=119893/5000, D=235813/10000, D=245813/10000, D=255813/10000, D=265813/10000, D=275813/10000, D=285813/10000, D=295813/10000, D=305813/10000, D=315813/10000, D=325813/10000, D=335813/10000, D=345813/10000, D=355813/10000, D=365813/10000, D=375813/10000, D=385813/10000, D=395813/10000, D=405813/10000, D=415813/10000, D=425813/10000, D=435813/10000, D=943/40, D=983/40, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=255813/10000', 'D=285813/10000', 'D=315813/10000', 'D=335813/10000', 'D=345813/10000']
    vs D=255813/10000: area 7.5%, delay 1.5%
    vs D=285813/10000: area 9.0%, delay 1.4%
    vs D=315813/10000: area 10.4%, delay 1.7%
    vs D=335813/10000: area 10.8%, delay 0.9%
    vs D=345813/10000: area 13.1%, delay 0.9%
- ripple: pr_area=18.69 pr_delay=2582.642544268765 pr_pareto=True unit_pareto=True

## rand_q N=32 nangate45

- сетей: 29; uncertified candidates: 5
- tau-b(delay)=0.377; tau-b(ADP)=0.0
- post-route Pareto (within evaluated set): D=305813/10000, D=325813/10000, D=335813/10000, D=345813/10000, D=365813/10000, D=375813/10000, D=385813/10000, D=395813/10000, D=405813/10000, D=415813/10000, D=425813/10000, D=435813/10000, ref:ripple
- unit Pareto: D=119009/5000, D=119893/5000, D=235813/10000, D=245813/10000, D=255813/10000, D=265813/10000, D=275813/10000, D=285813/10000, D=295813/10000, D=305813/10000, D=315813/10000, D=325813/10000, D=335813/10000, D=345813/10000, D=355813/10000, D=365813/10000, D=375813/10000, D=385813/10000, D=395813/10000, D=405813/10000, D=415813/10000, D=425813/10000, D=435813/10000, D=943/40, D=983/40, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=245813/10000', 'D=255813/10000', 'D=265813/10000', 'D=275813/10000', 'D=285813/10000', 'D=295813/10000', 'D=305813/10000', 'D=315813/10000', 'D=325813/10000', 'D=335813/10000']
    vs D=245813/10000: area 9.9%, delay 1.2%
    vs D=255813/10000: area 8.7%, delay 0.4%
    vs D=265813/10000: area 11.1%, delay 1.5%
    vs D=275813/10000: area 11.8%, delay 0.6%
    vs D=285813/10000: area 12.6%, delay 2.0%
    vs D=295813/10000: area 12.7%, delay 1.1%
    vs D=305813/10000: area 14.7%, delay 2.1%
    vs D=315813/10000: area 14.5%, delay 1.1%
    vs D=325813/10000: area 17.0%, delay 1.9%
    vs D=335813/10000: area 19.9%, delay 0.8%
- ripple: pr_area=198.44 pr_delay=2691.545653021876 pr_pareto=True unit_pareto=True

## rand_q N=64 asap7

- сетей: 49; uncertified candidates: 0
- tau-b(delay)=0.671; tau-b(ADP)=-0.153
- post-route Pareto (within evaluated set): D=291521/5000, D=321521/5000, D=326521/5000, D=336521/5000, D=341521/5000, D=351521/5000, D=356521/5000, D=366521/5000, D=381521/5000, D=386521/5000, D=396521/5000, D=401521/5000, D=411521/5000, D=416521/5000, D=426521/5000, D=431521/5000, D=446521/5000, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=231521/5000, D=236521/5000, D=241521/5000, D=246521/5000, D=251521/5000, D=256521/5000, D=261521/5000, D=266521/5000, D=271521/5000, D=276521/5000, D=281521/5000, D=286521/5000, D=291521/5000, D=296521/5000, D=301521/5000, D=306521/5000, D=311521/5000, D=316521/5000, D=321521/5000, D=326521/5000, D=331521/5000, D=336521/5000, D=341521/5000, D=346521/5000, D=351521/5000, D=356521/5000, D=361521/5000, D=366521/5000, D=371521/5000, D=376521/5000, D=381521/5000, D=386521/5000, D=391521/5000, D=396521/5000, D=401521/5000, D=406521/5000, D=411521/5000, D=416521/5000, D=421521/5000, D=426521/5000, D=431521/5000, D=436521/5000, D=441521/5000, D=446521/5000, D=451521/5000, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=33.69 pr_delay=5355.762944247999 pr_pareto=True unit_pareto=True

## rand_q N=64 nangate45

- сетей: 49; uncertified candidates: 0
- tau-b(delay)=0.819; tau-b(ADP)=-0.274
- post-route Pareto (within evaluated set): D=256521/5000, D=321521/5000, D=326521/5000, D=336521/5000, D=346521/5000, D=356521/5000, D=366521/5000, D=371521/5000, D=376521/5000, D=386521/5000, D=391521/5000, D=396521/5000, D=406521/5000, D=411521/5000, D=421521/5000, D=426521/5000, D=431521/5000, D=441521/5000, D=446521/5000, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=231521/5000, D=236521/5000, D=241521/5000, D=246521/5000, D=251521/5000, D=256521/5000, D=261521/5000, D=266521/5000, D=271521/5000, D=276521/5000, D=281521/5000, D=286521/5000, D=291521/5000, D=296521/5000, D=301521/5000, D=306521/5000, D=311521/5000, D=316521/5000, D=321521/5000, D=326521/5000, D=331521/5000, D=336521/5000, D=341521/5000, D=346521/5000, D=351521/5000, D=356521/5000, D=361521/5000, D=366521/5000, D=371521/5000, D=376521/5000, D=381521/5000, D=386521/5000, D=391521/5000, D=396521/5000, D=401521/5000, D=406521/5000, D=411521/5000, D=416521/5000, D=421521/5000, D=426521/5000, D=431521/5000, D=436521/5000, D=441521/5000, D=446521/5000, D=451521/5000, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=364.42 pr_delay=5653.27651358416 pr_pareto=True unit_pareto=True

## spike_first N=16 asap7

- сетей: 18; uncertified candidates: 0
- tau-b(delay)=0.417; tau-b(ADP)=0.174
- post-route Pareto (within evaluated set): D=15, D=16, D=21, D=23, D=26, ref:kogge_stone, ref:ripple
- unit Pareto: D=15, D=16, D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=16', 'D=18', 'D=21', 'D=24', 'D=25', 'D=27']
    vs D=16: area 6.9%, delay 2.5%
    vs D=18: area 8.6%, delay 1.5%
    vs D=21: area 14.4%, delay 2.5%
    vs D=24: area 6.3%, delay 2.2%
    vs D=25: area 4.0%, delay 2.2%
    vs D=27: area 6.4%, delay 1.0%
- ripple: pr_area=11.49 pr_delay=1869.721266700708 pr_pareto=True unit_pareto=True

## spike_first N=16 nangate45

- сетей: 18; uncertified candidates: 0
- tau-b(delay)=0.589; tau-b(ADP)=0.241
- post-route Pareto (within evaluated set): D=17, D=19, D=23, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=15, D=16, D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=115.44 pr_delay=1959.5789435555844 pr_pareto=True unit_pareto=True

## spike_first N=32 asap7

- сетей: 34; uncertified candidates: 0
- tau-b(delay)=0.721; tau-b(ADP)=0.076
- post-route Pareto (within evaluated set): D=33, D=34, D=35, D=39, D=52, D=55, D=57, D=58, D=59, D=60, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=31, D=32, D=33, D=34, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, D=46, D=47, D=48, D=49, D=50, D=51, D=52, D=53, D=54, D=55, D=56, D=57, D=58, D=59, D=60, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=18.69 pr_delay=3947.2167756571253 pr_pareto=True unit_pareto=True

## spike_first N=32 nangate45

- сетей: 34; uncertified candidates: 0
- tau-b(delay)=0.803; tau-b(ADP)=0.087
- post-route Pareto (within evaluated set): D=31, D=49, D=50, D=51, D=56, D=57, D=58, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=31, D=32, D=33, D=34, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, D=46, D=47, D=48, D=49, D=50, D=51, D=52, D=53, D=54, D=55, D=56, D=57, D=58, D=59, D=60, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=198.44 pr_delay=4155.147781403912 pr_pareto=True unit_pareto=True

## spike_first N=64 asap7

- сетей: 66; uncertified candidates: 0
- tau-b(delay)=0.792; tau-b(ADP)=0.029
- post-route Pareto (within evaluated set): D=107, D=109, D=113, D=114, D=116, D=118, D=121, D=67, D=71, D=83, D=95, D=97, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=100, D=101, D=102, D=103, D=104, D=105, D=106, D=107, D=108, D=109, D=110, D=111, D=112, D=113, D=114, D=115, D=116, D=117, D=118, D=119, D=120, D=121, D=122, D=123, D=124, D=63, D=64, D=65, D=66, D=67, D=68, D=69, D=70, D=71, D=72, D=73, D=74, D=75, D=76, D=77, D=78, D=79, D=80, D=81, D=82, D=83, D=84, D=85, D=86, D=87, D=88, D=89, D=90, D=91, D=92, D=93, D=94, D=95, D=96, D=97, D=98, D=99, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=33.69 pr_delay=8271.182849739489 pr_pareto=True unit_pareto=True

## spike_first N=64 nangate45

- сетей: 66; uncertified candidates: 0
- tau-b(delay)=0.943; tau-b(ADP)=0.044
- post-route Pareto (within evaluated set): D=102, D=104, D=106, D=107, D=110, D=111, D=113, D=120, D=121, D=122, D=124, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=100, D=101, D=102, D=103, D=104, D=105, D=106, D=107, D=108, D=109, D=110, D=111, D=112, D=113, D=114, D=115, D=116, D=117, D=118, D=119, D=120, D=121, D=122, D=123, D=124, D=63, D=64, D=65, D=66, D=67, D=68, D=69, D=70, D=71, D=72, D=73, D=74, D=75, D=76, D=77, D=78, D=79, D=80, D=81, D=82, D=83, D=84, D=85, D=86, D=87, D=88, D=89, D=90, D=91, D=92, D=93, D=94, D=95, D=96, D=97, D=98, D=99, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=364.42 pr_delay=8740.834722686941 pr_pareto=True unit_pareto=True

## uniform N=16 asap7

- сетей: 15; uncertified candidates: 0
- tau-b(delay)=0.728; tau-b(ADP)=0.238
- post-route Pareto (within evaluated set): D=10, D=13, D=5, D=6, D=7, D=8, ref:kogge_stone, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=4, D=5, D=6, D=7, D=8, D=9, ref:ripple
- BK: pr_pareto=False; доминаторы: ['D=5', 'D=6', 'D=7']
    vs D=5: area 2.2%, delay 2.9%
    vs D=6: area 6.0%, delay 2.8%
    vs D=7: area 2.0%, delay 17.7%
- ripple: pr_area=11.49 pr_delay=469.72137290879346 pr_pareto=True unit_pareto=True

## uniform N=16 nangate45

- сетей: 15; uncertified candidates: 0
- tau-b(delay)=0.903; tau-b(ADP)=0.467
- post-route Pareto (within evaluated set): D=10, D=11, D=12, D=13, D=14, D=5, D=6, D=7, D=8, D=9, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=4, D=5, D=6, D=7, D=8, D=9, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=115.44 pr_delay=559.5791607859724 pr_pareto=True unit_pareto=True

## uniform N=32 asap7

- сетей: 30; uncertified candidates: 0
- tau-b(delay)=0.769; tau-b(ADP)=0.605
- post-route Pareto (within evaluated set): D=10, D=12, D=15, D=18, D=21, D=24, D=27, D=28, D=30, D=7, D=9, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=15, D=16, D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, D=5, D=6, D=7, D=8, D=9, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=18.69 pr_delay=947.2169715252221 pr_pareto=True unit_pareto=True

## uniform N=32 nangate45

- сетей: 30; uncertified candidates: 0
- tau-b(delay)=0.94; tau-b(ADP)=0.766
- post-route Pareto (within evaluated set): D=10, D=11, D=12, D=13, D=14, D=15, D=16, D=17, D=18, D=19, D=21, D=22, D=23, D=24, D=26, D=29, D=6, D=7, D=8, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=15, D=16, D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, D=5, D=6, D=7, D=8, D=9, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=198.44 pr_delay=1161.5106654261353 pr_pareto=True unit_pareto=True

## uniform N=64 asap7

- сетей: 61; uncertified candidates: 0
- tau-b(delay)=0.824; tau-b(ADP)=0.751
- post-route Pareto (within evaluated set): D=10, D=12, D=15, D=18, D=21, D=24, D=27, D=30, D=33, D=37, D=40, D=43, D=46, D=52, D=55, D=58, D=60, D=61, D=9, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=15, D=16, D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, D=31, D=32, D=33, D=34, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, D=46, D=47, D=48, D=49, D=50, D=51, D=52, D=53, D=54, D=55, D=56, D=57, D=58, D=59, D=6, D=60, D=61, D=62, D=7, D=8, D=9, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=33.69 pr_delay=2071.1827808383987 pr_pareto=True unit_pareto=True

## uniform N=64 nangate45

- сетей: 61; uncertified candidates: 0
- tau-b(delay)=0.972; tau-b(ADP)=0.878
- post-route Pareto (within evaluated set): D=10, D=11, D=12, D=15, D=16, D=17, D=19, D=20, D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=31, D=32, D=33, D=34, D=36, D=38, D=40, D=41, D=42, D=43, D=44, D=45, D=46, D=47, D=49, D=50, D=51, D=52, D=53, D=55, D=56, D=57, D=59, D=60, D=61, D=62, D=7, D=8, D=9, ref:brent_kung, ref:kogge_stone, ref:ripple
- unit Pareto: D=10, D=11, D=12, D=13, D=14, D=15, D=16, D=17, D=18, D=19, D=20, D=21, D=22, D=23, D=24, D=25, D=26, D=27, D=28, D=29, D=30, D=31, D=32, D=33, D=34, D=35, D=36, D=37, D=38, D=39, D=40, D=41, D=42, D=43, D=44, D=45, D=46, D=47, D=48, D=49, D=50, D=51, D=52, D=53, D=54, D=55, D=56, D=57, D=58, D=59, D=6, D=60, D=61, D=62, D=7, D=8, D=9, ref:ripple
- BK: pr_pareto=True; доминаторы: []
- ripple: pr_area=364.42 pr_delay=2540.833543562826 pr_pareto=True unit_pareto=True
