"""Run with Python 3, pandas and Pillow. All paths are relative to this project."""
from pathlib import Path
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
out = root / "results"
out.mkdir(exist_ok=True)
df = pd.read_csv(root / "data/temperature-test.csv")
x, a, v, t = (df[k] for k in ('target_C','adc_count','voltage_V','serial_temperature_C'))
if list(x) != list(range(0,51,5)) or df.isna().any().any():
    raise ValueError("Expected one complete row per target from 0 to 50 in steps of 5.")
# The sketch uses full precision voltage internally, then rounds both displays.
volts = a * 5 / 1024
if not ((volts-v).abs().le(.00050001).all() and
        ((volts-.5)*100-t).abs().le(.00500001).all()):
    raise ValueError("Serial output disagrees with the ADC conversion.")
e = t - x
err = e.abs()
mae, rmse = err.mean(), (e.pow(2).mean())**.5
slope = x.cov(a)/x.var()
offset = a.mean()-slope*x.mean()
r2 = x.corr(a)**2
df['signed_error_C'] = e.round(2)
df['absolute_error_C'] = err.round(2)
df.to_csv(out/'temperature-errors.csv',index=False)
print(f'MAE {mae:.6f}, RMSE {rmse:.6f}, bias {e.mean():.6f}, max {err.max():.2f}')
print(f'ADC = {offset:.5f} + {slope:.5f} T, R² = {r2:.7f}')
print('Excluding first target:',err.iloc[1:].mean(),e.iloc[1:].pow(2).mean()**.5)

def font(n,b=False):
    suffix = ' Bold' if b else ''
    for face in ('/System/Library/Fonts/Supplemental/Arial'+suffix+'.ttf',
                 'DejaVuSans'+('-Bold' if b else '')+'.ttf',
                 'arial'+('bd' if b else '')+'.ttf'):
        try:
            return ImageFont.truetype(face,n)
        except OSError:
            continue
    return ImageFont.load_default(size=n)

ink,gray,teal,orange,grid='#102E46','#476078','#007B77','#B94B1E','#DAE4E9'
def chart(k,title,summary,unit,values,lo,hi,ticks,name):
    im=Image.new('RGB',(1500,880),'white')
    d=ImageDraw.Draw(im)
    def label(p,s,n=25,c=ink,b=False,align='lm'):
        d.text(p,s,font=font(n,b),fill=c,anchor=align)
    def X(i): return 160+124*i
    def Y(z): return round(727-447*(z-lo)/(hi-lo))
    label((66,57),f'TMP36    /    TINKERCAD SIMULATION                                     V0.1     •     FIGURE 0{k+2}',24,teal,True)
    label((65,127),title,50,ink,True)
    label((67,190),summary,29,gray)
    label((67,242),unit,23,ink,True)
    for z in ticks:
        y=Y(z)
        d.line((123,y,1440,y),grid,2)
        label((106,y),f'{z:.2f}' if k==3 else str(z),23,gray,align='rm')
    for i,z in enumerate(x):
        label((X(i),763),str(z),24,gray,align='mm')
    label((780,826),'Target temperature (°C)',26,ink,True,'mm')
    if k==3:
        for i,z in enumerate(values):
            u,y=X(i),Y(z)
            color=orange if i==err.idxmax() else teal
            d.rectangle((u-34,y,u+34,727),fill=color)
            label((u,y-22),f'{z:.2f}',24,color,True,'mm')
    else:
        model=x if k==1 else x*slope+offset
        d.line((X(0),Y(model.iloc[0]),X(10),Y(model.iloc[-1])),ink,4)
        for i,z in enumerate(values):
            u,y=X(i),Y(z)
            d.ellipse((u-11,y-11,u+11,y+11),teal,'white',2)
        label((157,328),'●  Serial readings',24,teal,True)
        label((157,373),'—  '+('Ideal reading = target' if k==1 else 'Linear fit'),24,ink)
    im.save(out/(name+'.png'))

chart(1,'Arduino temperature vs. target',f'Across 11 targets, the mean absolute difference was {mae:.3f} °C.',
      'Serial temperature (°C)',t,-3,53,range(0,51,10),'temperature')
chart(2,'ADC response vs. target',f'Linear fit: ADC = {offset:.2f} + {slope:.3f} × target (°C)      |      R² = {r2:.5f}',
      'ADC count',a,95,210,range(100,201,20),'adc')
chart(3,'Absolute error by target',f'Largest difference: {err.max():.2f} °C at {x[err.idxmax()]} °C.   RMSE: {rmse:.3f} °C.',
      'Absolute error (°C)',err,0,.35,[i/20 for i in range(8)],'absolute-error')
