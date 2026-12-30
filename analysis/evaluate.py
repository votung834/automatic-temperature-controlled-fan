"""Reproduce the V1.0 evaluation with Python 3.8+ and no external packages."""
import csv
from pathlib import Path
from statistics import mean
from xml.sax.saxutils import escape

root = Path(__file__).resolve().parents[1]
out = root / 'results'
out.mkdir(exist_ok=True)


def check(valid, message):
    if not valid:
        raise ValueError(message)


def read(name, count):
    with (root / 'data' / (name + '.csv')).open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    check(len(rows) == count, name + ': unexpected row count')
    return rows


def temp(adc):
    return adc * 500 / 1024 - 50


def command(adc, was_on):
    t = temp(adc)
    if t <= 26 or (not was_on and t < 30):
        return 0
    return 64 + int(191 * min(1, max(0, (t - 30) / 10)) + 0.5)


def validate(row, adc, field='C'):
    check(0 <= adc < 1024 and abs(temp(adc) - float(row[field])) <= 0.005001, row)


sensor = read('temperature-test', 11)
errors = []
for i, row in enumerate(sensor):
    a = int(row['adc_count'])
    validate(row, a, 'serial_temperature_C')
    check(abs(a * 5 / 1024 - float(row['voltage_V'])) <= .000501, row)
    check(float(row['target_C']) == 5*i, row)
    errors.append(float(row['serial_temperature_C']) - 5*i)
print(f'Sensor MAE {mean(map(abs, errors)):.3f} C, RMSE {mean(e*e for e in errors)**.5:.3f} C')

switch = read('fan-switching', 21)
series = []
for off in [30, 28, 26]:
    group = [r for r in switch if int(r['off_C']) == off]
    check([int(r['adc']) for r in group] == [151, 158, 164, 158, 164, 158, 151], group)
    states = []
    last = -1
    for i, r in enumerate(group, 1):
        a = int(r['adc'])
        validate(r, a)
        check(int(r['step']) == i and int(r['ms']) > last and int(r['on_C']) == 30, r)
        check(int(r['mode']) == (1 if off == 30 else 2), r)
        check(abs(a * 5 / 1024 - float(r['V'])) <= .000501, r)
        last = int(r['ms'])
        bit = int(r['D9'])
        expected = temp(a) >= 30 or (off < 30 and bool(states and states[-1]) and temp(a) > off)
        check(bit == int(expected), r)
        states.append(bit)
    changes = sum(x != y for x, y in zip(states, states[1:]))
    series.append((off, states, changes))
    print('Lower threshold', off, 'changes', changes)

motor = read('pwm-motor', 5)
check([int(r['pwm']) for r in motor] == [0, 64, 128, 191, 255], motor)
for r in motor:
    check(abs(float(r['duty_pct']) - int(r['pwm']) * 100 / 255) <= .005001, r)
    check(float(r['supply_V']) == 5, r)
    check(abs(float(r['estimated_mW']) - 5 * float(r['supply_mA'])) < .001, r)
for field in ['rpm', 'estimated_mW']:
    values = [float(r[field]) for r in motor]
    check(all(x < y for x, y in zip(values, values[1:])), field)
    print(f'{field} at 128 as fraction of full scale: {values[2]/values[4]:.1%}')

samples = read('pwm-temperature', 13)
previous, last = False, -1
for row in samples:
    a = int(row['adc'])
    validate(row, a)
    check(int(row['ms']) > last and command(a, previous) == int(row['pwm']), row)
    previous, last = int(row['pwm']) > 0, int(row['ms'])
print('All 13 selected automatic commands match the replay.')

# Calculated checks only. No extra Tinkercad samples are implied.
for a, was_on, expected in [(155, True, 0), (156, True, 64), (163, False, 0),
                            (164, False, 65), (184, True, 252), (185, True, 255)]:
    check(command(a, was_on) == expected, a)
    print(f'ADC {a}: {temp(a):.2f} C, prior on={was_on}, PWM {expected}')


def label(x, y, text, size=17, color='#19344a', weight=400, align='start'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{align}">{escape(str(text))}</text>')


def save(name, title, subtitle, body, note):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 475" width="1040" height="475">',
           '<rect width="1040" height="475" fill="#ffffff"/>',
           '<g font-family="Arial, sans-serif">', label(36, 46, title, 29, weight=700),
           label(36, 79, subtitle, 18), *body, label(36, 449, note, 16, '#485d70'), '</g></svg>']
    (out / (name + '.svg')).write_text('\n'.join(svg) + '\n', encoding='utf-8')


teal = '#006c68'
ink = '#213e65'
parts = [label(36, 142, 'Reading (°C)', weight=700), label(935, 142, 'Changes', align='middle', weight=700)]
for i, row in enumerate(switch[:7]):
    parts.append(label(248+96*i, 142, row['C'], align='middle'))
for j, (off, states, changes) in enumerate(series):
    y = 165 + 80*j
    parts.append(label(36, y+36, 'Single 30 °C' if j == 0 else f'30 / {off} °C', 19, weight=700))
    for i, bit in enumerate(states):
        x = 248 + 96*i
        color = teal if bit else '#e9eff4'
        parts.append(f'<rect x="{x-45}" y="{y}" width="90" height="58" rx="5" fill="{color}"/>')
        parts.append(label(x, y+36, 'ON' if bit else 'OFF', 17, 'white' if bit else ink, 700, 'middle'))
    parts.append(label(935, y+38, changes, 26, ink, 700, 'middle'))
save('switching', 'A wider band avoided one restart between peaks',
     'Seven consecutive readings in Tinkercad. Each cell shows the D9 command.', parts,
     'Changes exclude startup. Columns show steps in sequence, not equal time intervals.')

parts = []
for x, field, heading, color, maximum in [(36, 'rpm', 'Motor speed (rpm)', ink, 10000),
                                         (553, 'estimated_mW', 'Supply input (mW)', teal, 400)]:
    parts.append(label(x, 132, heading, 20, color, 700))
    for i, row in enumerate(motor):
        y = 156 + 51*i
        v = float(row[field])
        parts.append(label(x, y+20, row['pwm'], 17, ink, 700))
        parts.append(f'<rect x="{x+48}" y="{y}" width="300" height="26" fill="#edf2f5"/>')
        parts.append(f'<rect x="{x+48}" y="{y}" width="{v*300/maximum:.2f}" height="26" fill="{color}"/>')
        parts.append(label(x+364, y+20, f'{v:,.0f}' if field == 'rpm' else f'{v:.1f}', 18, color, 700))
save('pwm-response', 'Speed and supply input rose with PWM',
     'Rows show the D9 command on a 0–255 scale. Input power uses 5.00 V × displayed current.', parts,
     'One Tinkercad observation per command. The 255 reading came from the automatic run.')
