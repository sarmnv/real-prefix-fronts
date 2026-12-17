# Этап A: профили и sanity конструкторов

## Профили и пороги

| профиль | N | integer | d_min | d_eq | d_ripple | d_max |
|---|---|---|---|---|---|---|
| uniform | 16 | True | 4 | 5 | 15 | 15 |
| m05 | 16 | True | 9 | 9 | 15 | 22 |
| d05 | 16 | True | 9 | 11 | 22 | 22 |
| block | 16 | True | 8 | 9 | 16 | 20 |
| spike_first | 16 | True | 15 | 15 | 29 | 29 |
| rand_q | 16 | False | 65561/5000 | 71971/5000 | 111971/5000 | 125561/5000 |
| latebit | 16 | True | 15 | 15 | 15 | 29 |

## Конструкторы (in-model, unit-delay, uniform arrivals)

### N=16

| сеть | клетки | unit-delay | классика (клетки/depth) | статус |
|---|---|---|---|---|
| ripple | 15 | 15 | 15/15 | OK |
| brent_kung | 26 | 6 | 26/6 | OK |
| sklansky | 32 | 4 | 32/4 | OK |
| kogge_stone | 49 | 4 | 49/4 | OK |
