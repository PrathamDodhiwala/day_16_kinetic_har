import io
import html
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="KINETIC | Motion Intelligence", page_icon="⚡", layout="wide", initial_sidebar_state="expanded")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800&family=DM+Sans:wght@400;500;600;700;800&display=swap');
:root{--bg:#080e13;--surface:#111c24;--surface2:#15252d;--border:#29414b;--text:#f2fbfc;--muted:#9db9c3;--cyan:#41e3ed;--lime:#b9fb70;--orange:#ffab6a}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:radial-gradient(ellipse at 88% 0%,#17303b 0%,transparent 36%),#080e13;color:var(--text)}
.block-container{max-width:1510px;padding-top:1.25rem;padding-bottom:2rem}
[data-testid="stSidebar"]{background:#0d1921;border-right:1px solid #2a424b}
[data-testid="stSidebar"]>div:first-child{padding-top:1.3rem}
[data-testid="stSidebar"] *{color:#e7f6f7!important}
[data-testid="stSidebar"] [data-testid="stRadio"] label{padding:.47rem .6rem;border-radius:9px;line-height:1.3}
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked){background:#19353d;border:1px solid #3c7780}
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p{color:#b9fb70!important;font-weight:700}
[data-testid="stSidebar"] [data-testid="stRadio"] label p{font-size:14px!important}
[data-testid="stSidebar"] [data-testid="stRadio"] label [data-testid="stMarkdownContainer"]{display:block}
[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"]{gap:.25rem}
[data-testid="stSidebar"] [data-testid="stRadio"] [data-baseweb="radio"]>div:first-child{display:none}
h1,h2,h3,h4,p,span,label{color:inherit}
.stMarkdown h2,.stMarkdown h3{color:#effcfd}
[data-testid="stWidgetLabel"] p{color:#d7f2f3!important;font-weight:700!important}
[data-testid="stSelectbox"] [data-baseweb="select"]>div,[data-testid="stTextInput"] input,[data-testid="stFileUploader"] section{background:#15252d!important;color:#f2fbfc!important;border:1px solid #3d606b!important;border-radius:10px!important}
[data-baseweb="select"] *{color:#f2fbfc!important}
[role="listbox"],[role="option"]{background:#172730!important;color:#f2fbfc!important}
[data-testid="stAlert"]{background:#18303a!important;border:1px solid #416573!important}
[data-testid="stAlert"] *{color:#e7f7f9!important}
.stButton>button,.stDownloadButton>button{background:#b9fb70!important;color:#101b1c!important;border:0!important;border-radius:9px!important;font-weight:800!important;min-height:43px}
.stButton>button:hover,.stDownloadButton>button:hover{background:#41e3ed!important;color:#071015!important}
[data-testid="stMetric"]{background:#13242c;border:1px solid #29414b;padding:15px;border-radius:12px}
[data-testid="stMetricLabel"] p{color:#a7c5cd!important}
[data-testid="stMetricValue"]{color:#efffff!important}
[data-testid="stDataFrame"]{border:1px solid #29414b;border-radius:10px}
[data-testid="stFileUploader"] small{color:#b9ced4!important}
hr{border-color:#29414b!important}
.brand{font-family:'Barlow Condensed',sans-serif;font-size:33px;font-weight:800;letter-spacing:2px;color:#f2ffff;line-height:1}
.brand em{color:#b9fb70;font-style:normal}
.brand-sub{font-size:10px;color:#86aeb8;letter-spacing:2.3px;margin-top:8px;font-weight:800}
.side-box{padding:14px;border:1px solid #2b4752;border-radius:12px;background:#12252e;margin-top:16px}
.side-box .live{font-size:11px;letter-spacing:1.4px;color:#b9fb70;font-weight:800}
.side-box p{font-size:12px;line-height:1.65;color:#afcbd0!important;margin:8px 0 0}
.topline{display:flex;justify-content:space-between;gap:12px;align-items:center;border-bottom:1px solid #27404a;padding:3px 0 13px;margin-bottom:20px}
.topline span{font-size:11px;letter-spacing:2px;color:#9ec4cb;font-weight:800}
.topline b{color:#b9fb70;font-size:11px;letter-spacing:1px}
.hero2{position:relative;overflow:hidden;border-radius:19px;border:1px solid #34535d;padding:31px 36px;background:linear-gradient(112deg,#19303c 0%,#11232c 55%,#102a30 100%);margin-bottom:19px}
.hero2:after{content:'◉';position:absolute;right:6%;top:-100px;font-size:350px;line-height:1;color:#41e3ed;opacity:.075;pointer-events:none}
.kicker{font-size:11px;font-weight:800;letter-spacing:2.5px;color:#b9fb70;text-transform:uppercase}
.hero2 h1{font-family:'Barlow Condensed',sans-serif;font-size:clamp(48px,6vw,76px);line-height:.94;letter-spacing:1px;font-weight:800;color:#f4ffff;margin:12px 0 13px}
.hero2 p{font-size:14px;line-height:1.7;color:#bdd3d8;max-width:700px;margin:0}
.metrics{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:0 0 18px}
.metric-box{background:#13232c;border:1px solid #2b4751;border-radius:13px;padding:16px 18px;min-height:105px}
.metric-box .label{color:#9bbac4;font-size:10px;letter-spacing:1.7px;font-weight:800;text-transform:uppercase}
.metric-box .value{font-family:'Barlow Condensed',sans-serif;color:#f4ffff;font-size:38px;line-height:1.15;font-weight:700;margin-top:7px}
.metric-box .detail{color:#89aab4;font-size:11px;margin-top:4px}
.sectionbar{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:24px 0 12px}
.sectionbar h2{font-family:'Barlow Condensed',sans-serif;font-size:31px;letter-spacing:.5px;font-weight:700;margin:0;color:#f4ffff}
.sectionbar span{font-size:10px;color:#a4c1ca;letter-spacing:1.3px;font-weight:800;text-transform:uppercase}
.panel-note{color:#a9c5cb;font-size:12px;line-height:1.6;margin-bottom:12px}
.pred-card{background:linear-gradient(135deg,#1d3c40,#122a30);border:1px solid #39736e;border-radius:15px;padding:24px;margin:13px 0 16px}
.pred-card .tag{color:#b9fb70;letter-spacing:2px;font-size:11px;font-weight:800}
.pred-card .name{font-family:'Barlow Condensed',sans-serif;color:#f2ffff;font-size:57px;font-weight:800;line-height:1.1;margin:10px 0}
.pred-card .small{color:#b3cfd0;font-size:12px}
.pred-card .bar{height:7px;background:#2b4a4b;border-radius:10px;margin-top:14px;overflow:hidden}
.pred-card .fill{height:100%;background:#b9fb70;border-radius:10px}
.inline-pill{display:inline-block;color:#b9fb70;background:#18362e;border:1px solid #396d4c;border-radius:30px;padding:7px 11px;font-size:11px;font-weight:800}
@media(max-width:850px){.metrics{grid-template-columns:repeat(2,minmax(0,1fr))}.hero2{padding:24px}.topline{flex-wrap:wrap}}
</style>""",unsafe_allow_html=True)

ACTIVITIES=['Walking','Running','Sitting','Standing','Stairs']
COLORS={'Walking':'#43d9e7','Running':'#b7f778','Sitting':'#a79bff','Standing':'#f6c86e','Stairs':'#ff8b83'}
RATE=25
WINDOW=100

def simulate_window(label,rng):
    t=np.arange(WINDOW)/RATE
    phase=rng.uniform(0,2*np.pi)
    noise=lambda scale:rng.normal(0,scale,WINDOW)
    if label=='Walking':
        f=rng.uniform(1.5,2.1); a=rng.uniform(.6,1.05)
        x=a*np.sin(2*np.pi*f*t+phase)+noise(.14)
        y=.6*a*np.sin(2*np.pi*f*t+phase+1)+noise(.12)
        z=9.81+.65*a*np.cos(2*np.pi*f*t+phase)+noise(.16)
    elif label=='Running':
        f=rng.uniform(2.5,3.3);a=rng.uniform(1.6,2.4)
        x=a*np.sin(2*np.pi*f*t+phase)+noise(.32)
        y=.8*a*np.sin(2*np.pi*f*t+phase+1)+noise(.28)
        z=9.81+1.2*a*np.cos(2*np.pi*f*t+phase)+noise(.36)
    elif label=='Sitting':
        x=.2+noise(.025);y=.15+noise(.025);z=9.78+noise(.035)
    elif label=='Standing':
        x=.03+noise(.055);y=.03+noise(.055);z=9.81+noise(.06)
    else:
        f=rng.uniform(1.0,1.5);a=rng.uniform(.9,1.35)
        x=a*np.sin(2*np.pi*f*t+phase)+noise(.16)
        y=.5*a*np.cos(2*np.pi*f*t+phase)+noise(.15)
        z=9.81+1.45*a*np.maximum(0,np.sin(2*np.pi*f*t+phase))+noise(.2)
    return np.column_stack((x,y,z))

def features(a):
    mag=np.linalg.norm(a,axis=1)
    out=[]
    for signal in [a[:,0],a[:,1],a[:,2],mag]:
        centered=signal-signal.mean()
        spectrum=np.abs(np.fft.rfft(centered))
        freqs=np.fft.rfftfreq(len(signal),1/RATE)
        peak=float(freqs[1+np.argmax(spectrum[1:])]) if len(spectrum)>1 else 0.
        out.extend([np.mean(signal),np.std(signal),np.min(signal),np.max(signal),np.mean(centered**2),peak])
    return np.array(out,dtype=float)

@st.cache_data(show_spinner=False)
def dataset(seed=21,per_class=55):
    rng=np.random.default_rng(seed)
    rows=[]; signals=[];labels=[]
    for label in ACTIVITIES:
        for _ in range(per_class):
            signal=simulate_window(label,rng)
            rows.append(features(signal));signals.append(signal);labels.append(label)
    return np.array(rows),np.array(labels),np.array(signals)

def fit_knn(train_x,train_y,test_x,k):
    mean=train_x.mean(axis=0);scale=train_x.std(axis=0);scale[scale<1e-8]=1
    a=(train_x-mean)/scale;b=(test_x-mean)/scale
    distances=np.sum((b[:,None,:]-a[None,:,:])**2,axis=2)
    neighbours=np.argsort(distances,axis=1)[:,:k]
    pred=[];confidence=[]
    for ids in neighbours:
        counts=pd.Series(train_y[ids]).value_counts()
        pred.append(counts.index[0]);confidence.append(counts.iloc[0]/k)
    return np.array(pred),np.array(confidence)

def split_indices(labels,seed=42):
    rng=np.random.default_rng(seed);tr=[];te=[]
    for label in ACTIVITIES:
        ids=np.where(labels==label)[0];rng.shuffle(ids)
        cut=int(.8*len(ids));tr.extend(ids[:cut]);te.extend(ids[cut:])
    return np.array(tr),np.array(te)

def plot_signal(signal,title):
    fig=go.Figure()
    t=np.arange(len(signal))/RATE
    for i,(name,color) in enumerate([('X','#43d9e7'),('Y','#b7f778'),('Z','#ff8b83')]):
        fig.add_trace(go.Scatter(x=t,y=signal[:,i],name=name,line=dict(color=color,width=2)))
    fig.update_layout(title=title,height=400,paper_bgcolor='#14232d',plot_bgcolor='#14232d',font_color='#dceef0',margin=dict(l=30,r=20,t=50,b=35),xaxis_title='Seconds',yaxis_title='Acceleration (m/s²)',legend_orientation='h',xaxis_gridcolor='#29404a',yaxis_gridcolor='#29404a',hovermode='x unified')
    return fig


# =========================================================
# APPLICATION — REDESIGNED INTERFACE
# =========================================================
x, y, signals = dataset()
tr, te = split_indices(y)

st.sidebar.markdown('<div class="brand">⚡ KINET<em>IC</em></div><div class="brand-sub">MOTION INTELLIGENCE SYSTEM</div>', unsafe_allow_html=True)
st.sidebar.markdown('---')
page = st.sidebar.radio('NAVIGATION', [
    '01  ·  Motion Lab',
    '02  ·  Model Performance',
    '03  ·  Signal Explorer',
    '04  ·  Data & Export'
], label_visibility='visible')
st.sidebar.markdown('---')
st.sidebar.markdown('<div class="brand-sub">MODEL CONFIGURATION</div>', unsafe_allow_html=True)
k = st.sidebar.slider('KNN neighbours (k)', 1, 15, 5, 2)
st.sidebar.markdown('<div class="side-box"><div class="live">● SYSTEM ONLINE</div><p>3-axis motion simulator<br>5 activity classes<br>25 Hz sampling rate<br>4-second signal windows</p></div>', unsafe_allow_html=True)
st.sidebar.caption('DEMO DATA ONLY · NOT A MEDICAL OR WEARABLE-DEVICE DIAGNOSTIC')

pred, conf = fit_knn(x[tr], y[tr], x[te], k)
accuracy = float(np.mean(pred == y[te]))

st.markdown('<div class="topline"><span>KINETIC / RESEARCH WORKSPACE</span><b>● SYNTHETIC DATA ACTIVE &nbsp; / &nbsp; DAY 16 OF 60</b></div>', unsafe_allow_html=True)
st.markdown('''<div class="hero2"><div class="kicker">Human activity recognition / sensor intelligence</div><h1>MOVEMENT.<br>DECODED.</h1><p>Turn raw accelerometer signals into activity predictions. Inspect motion signatures, analyse engineered features, and evaluate a transparent K-nearest neighbours classifier.</p></div>''', unsafe_allow_html=True)
st.markdown(f'''<div class="metrics">
<div class="metric-box"><div class="label">Sensor channels</div><div class="value">03</div><div class="detail">X / Y / Z accelerometer</div></div>
<div class="metric-box"><div class="label">Motion windows</div><div class="value">{len(y):03d}</div><div class="detail">Generated training + test data</div></div>
<div class="metric-box"><div class="label">Activity classes</div><div class="value">05</div><div class="detail">Distinct movement patterns</div></div>
<div class="metric-box"><div class="label">Held-out accuracy</div><div class="value">{accuracy:.1%}</div><div class="detail">Synthetic 20% test partition</div></div>
</div>''', unsafe_allow_html=True)

if page.startswith('01'):
    st.markdown('<div class="sectionbar"><h2>01 / Motion Laboratory</h2><span>Live-style signal simulation</span></div>', unsafe_allow_html=True)
    left, right = st.columns([1, 1.85], gap='large')
    with left:
        st.markdown('<div class="panel-note">Configure a simulated sensor window. The classification updates when you change the activity or signal variation.</div>', unsafe_allow_html=True)
        activity = st.selectbox('Simulated activity', ACTIVITIES)
        seed = st.slider('Signal variation', 1, 100, 13)
        signal = simulate_window(activity, np.random.default_rng(seed))
        prediction, confidence = fit_knn(x[tr], y[tr], features(signal)[None, :], k)
        name = html.escape(str(prediction[0]))
        agreement = float(confidence[0])
        st.markdown(f'''<div class="pred-card"><div class="tag">● CLASSIFIER OUTPUT</div><div class="name">{name.upper()}</div><div class="small">KNN neighbour agreement &nbsp; <strong style="color:#b9fb70">{agreement:.0%}</strong></div><div class="bar"><div class="fill" style="width:{agreement*100:.0f}%"></div></div><div class="small" style="margin-top:13px">Synthetic input: {html.escape(activity)} · {k} neighbours</div></div>''', unsafe_allow_html=True)
        st.caption('Neighbour agreement is not a calibrated probability.')
    with right:
        st.markdown('<div class="panel-note">ACCELEROMETER / THREE-AXIS WAVEFORM</div>', unsafe_allow_html=True)
        st.plotly_chart(plot_signal(signal, 'Motion signal / 4-second capture'), use_container_width=True)
    st.markdown('<div class="sectionbar"><h2>Feature Telemetry</h2><span>Magnitude diagnostics</span></div>', unsafe_allow_html=True)
    magnitude = np.linalg.norm(signal, axis=1)
    a, b, c = st.columns(3)
    a.metric('Mean magnitude', f'{magnitude.mean():.2f} m/s²')
    b.metric('Magnitude variability', f'{magnitude.std():.2f} m/s²')
    c.metric('Peak magnitude', f'{magnitude.max():.2f} m/s²')
    export = pd.DataFrame(signal, columns=['ax', 'ay', 'az']).assign(time_s=np.arange(WINDOW)/RATE)
    st.download_button('↓ Download sensor window', export.to_csv(index=False), 'kinetic_signal.csv', 'text/csv')

elif page.startswith('02'):
    st.markdown('<div class="sectionbar"><h2>02 / Model Performance</h2><span>Classification diagnostics</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="panel-note">Stratified 80/20 split across the five synthetic activity classes. This score does not measure real-world wearable performance.</div>', unsafe_allow_html=True)
    cm = pd.crosstab(pd.Categorical(y[te], categories=ACTIVITIES), pd.Categorical(pred, categories=ACTIVITIES), dropna=False).reindex(index=ACTIVITIES, columns=ACTIVITIES, fill_value=0)
    fig = go.Figure(go.Heatmap(z=cm.values, x=ACTIVITIES, y=ACTIVITIES, colorscale=[[0, '#172c37'], [1, '#b7f778']], text=cm.values, texttemplate='%{text}', textfont={'color': '#ffffff'}, hovertemplate='Actual %{y}<br>Predicted %{x}<br>Count %{z}<extra></extra>'))
    fig.update_layout(height=450, paper_bgcolor='#14232d', plot_bgcolor='#14232d', font_color='#dceef0', xaxis_title='Predicted activity', yaxis_title='Actual activity', margin=dict(l=25,r=20,t=30,b=35))
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('<div class="sectionbar"><h2>Per-Class Evaluation</h2><span>Precision / Recall / F1</span></div>', unsafe_allow_html=True)
    report=[]
    for label in ACTIVITIES:
        tp=int(np.sum((pred==label)&(y[te]==label)))
        fp=int(np.sum((pred==label)&(y[te]!=label)))
        fn=int(np.sum((pred!=label)&(y[te]==label)))
        precision=tp/(tp+fp) if tp+fp else 0
        recall=tp/(tp+fn) if tp+fn else 0
        f1=2*precision*recall/(precision+recall) if precision+recall else 0
        report.append({'Activity':label,'Precision':round(precision,3),'Recall':round(recall,3),'F1':round(f1,3),'Support':int(np.sum(y[te]==label))})
    st.dataframe(pd.DataFrame(report), use_container_width=True, hide_index=True)

elif page.startswith('03'):
    st.markdown('<div class="sectionbar"><h2>03 / Signal Explorer</h2><span>Time domain + frequency domain</span></div>', unsafe_allow_html=True)
    a, b = st.columns([1,2], gap='large')
    with a:
        activity=st.selectbox('Activity class', ACTIVITIES)
        ids=np.where(y==activity)[0]
        sample=st.slider('Example window',1,len(ids),1)
        signal=signals[ids[sample-1]]
        st.markdown(f'<div class="side-box"><div class="live">● ACTIVE SIGNAL</div><p>{html.escape(activity)} · Window {sample:02d}<br>{WINDOW} samples · {RATE} Hz · {WINDOW/RATE:.0f} seconds</p></div>', unsafe_allow_html=True)
    with b:
        st.plotly_chart(plot_signal(signal, f'{activity} / motion signature'), use_container_width=True)
    st.markdown('<div class="sectionbar"><h2>Frequency Signature</h2><span>FFT / X-axis acceleration</span></div>', unsafe_allow_html=True)
    centered=signal[:,0]-signal[:,0].mean()
    freq=np.fft.rfftfreq(WINDOW,1/RATE)
    amp=np.abs(np.fft.rfft(centered))
    fig=go.Figure(go.Bar(x=freq,y=amp,marker_color='#b7f778'))
    fig.update_layout(height=330,paper_bgcolor='#14232d',plot_bgcolor='#14232d',font_color='#dceef0',xaxis_title='Frequency (Hz)',yaxis_title='FFT amplitude',margin=dict(l=25,r=20,t=20,b=35),xaxis_gridcolor='#29404a',yaxis_gridcolor='#29404a')
    st.plotly_chart(fig,use_container_width=True)

else:
    st.markdown('<div class="sectionbar"><h2>04 / Data & Export</h2><span>Batch classification</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="panel-note">Upload a CSV with <strong>ax, ay, az</strong> columns. The app classifies consecutive, non-overlapping 100-row windows, assuming 25 Hz sampling.</div>', unsafe_allow_html=True)
    upload=st.file_uploader('Upload accelerometer CSV',type=['csv'])
    if upload is not None:
        try:
            incoming=pd.read_csv(upload)
            required=['ax','ay','az']
            if not all(col in incoming.columns for col in required):
                st.error('CSV must contain ax, ay, az columns.')
            else:
                numeric=incoming[required].apply(pd.to_numeric,errors='coerce')
                if numeric.isna().any().any() or not np.isfinite(numeric.to_numpy(dtype=float)).all():
                    st.error('The ax, ay, az columns must contain finite numeric values without missing entries.')
                elif len(numeric)<WINDOW:
                    st.error('At least 100 sensor rows are required.')
                else:
                    raw=numeric.to_numpy(dtype=float)
                    windows=[raw[i:i+WINDOW] for i in range(0,len(raw)-WINDOW+1,WINDOW)]
                    prediction,agreement=fit_knn(x[tr],y[tr],np.array([features(w) for w in windows]),k)
                    output=pd.DataFrame({'window':np.arange(1,len(windows)+1),'start_row':np.arange(len(windows))*WINDOW,'predicted_activity':prediction,'neighbour_agreement':agreement})
                    st.success(f'Processed {len(windows)} complete motion windows.')
                    st.dataframe(output,hide_index=True,use_container_width=True)
                    st.download_button('↓ Download predictions',output.to_csv(index=False),'kinetic_predictions.csv','text/csv')
        except Exception as exc:
            st.error(f'Could not process CSV: {exc}')
    else:
        st.info('No upload required. Explore the built-in synthetic signals in Motion Lab.')
    st.markdown('<div class="sectionbar"><h2>Training Dataset</h2><span>Class balance</span></div>', unsafe_allow_html=True)
    st.dataframe(pd.DataFrame({'Activity':ACTIVITIES,'Windows':[int(np.sum(y==label)) for label in ACTIVITIES]}),hide_index=True,use_container_width=True)

st.divider()
st.caption('KINETIC / DAY 16 OF 60 · SYNTHETIC SENSOR DATA · EDUCATIONAL CLASSIFIER · PYTHON + NUMPY + STREAMLIT')
