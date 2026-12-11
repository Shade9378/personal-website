"""Render published results only; requires matplotlib and numpy. Sources: physio-stress-det/outputs/training_results.md and expression-game/output/training_results.md on github.com/Shade9378. Diagrams also use the technical_details.md and source files in those repositories."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({'font.family':'Arial','font.size':13,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#cccccc','axes.labelcolor':'#383838','text.color':'#111111','xtick.color':'#555555','ytick.color':'#383838','svg.fonttype':'none','svg.hashsalt':'portfolio-results'})
blue,teal,orange='#1f57d6','#16827b','#bb6428'
root=Path('public/images')
def save(fig, folder, name):
    fig.savefig(root/folder/(name+'.svg'),bbox_inches='tight',metadata={'Date':None})
    plt.close(fig)
def axis(ax, horizontal=False):
    ax.set_axisbelow(True); ax.grid(axis='x' if horizontal else 'y',color='#e8e8e8'); ax.tick_params(length=0,pad=9)
def horizontal(folder,name,labels,vals,errors):
    fig,ax=plt.subplots(figsize=(10,5.5)); y=np.arange(len(labels))
    ax.barh(y,vals,xerr=errors,color=blue,height=.56,error_kw={'ecolor':'#333333','capsize':3,'elinewidth':1})
    ax.set_yticks(y,labels); ax.invert_yaxis(); ax.set_xlim(0,1.16); ax.set_xticks([0,.2,.4,.6,.8,1]); ax.set_xlabel('Macro-F1'); axis(ax,True)
    for i,v in enumerate(vals): ax.text(1.12,i,f'{v:.3f}',ha='right',va='center',fontsize=12)
    save(fig,folder,name)
horizontal('physio-stress-det','model-comparison',['Logistic regression','Random forest','XGBoost','1D CNN','TCN','Sensor encoders','MLP'],[.924,.899,.897,.603,.574,.733,.928],[.109,.154,.134,.277,.297,.221,.094])
horizontal('physio-stress-det','sensor-comparison',['ACC','ACC + PPG','ACC + EDA','ACC + TEMP','ACC + PPG + EDA','ACC + PPG + TEMP','ACC + EDA + TEMP','ACC + PPG + EDA + TEMP'],[.7837,.8294,.8052,.8155,.8092,.9074,.8917,.9074],[.1458,.1860,.1822,.2087,.1647,.1510,.0994,.1376])
fig,ax=plt.subplots(figsize=(10,4.4)); left=np.zeros(2)
for label,values,color in zip(['Sample + window','Feature extraction','Model inference','Local history','Prepare publication','Publish + UI frame'],[[1.143,.801],[.408,.390],[1.134,1.455],[13.611,13.492],[.014,.031],[49.254,63.426]],['#8bb4f5','#dcad78',teal,'#77838f','#be9ed2',blue]):
    ax.barh([0,1],values,left=left,label=label,color=color,height=.48); left+=values
ax.set_yticks([0,1],['LR','MLP']); ax.invert_yaxis(); ax.set_xlim(0,90); ax.set_xlabel('Mean processing time (ms)'); axis(ax,True)
for i,v in enumerate([65.565,79.595]): ax.text(v+1,i,f'{v:.2f} ms',va='center',fontsize=12)
ax.legend(ncol=3,loc='upper center',bbox_to_anchor=(.5,1.37),frameon=False,fontsize=11)
save(fig,'physio-stress-det','latency-breakdown')
fig,ax=plt.subplots(figsize=(10,5)); x=np.arange(3); w=.33
for off,values,err,label,color in [(-w/2,[68.30,63.01,68.10],[.48,.41,.11],'Accuracy',blue),(w/2,[66.91,60.25,66.17],[.47,.46,.36],'Macro-F1 x 100',teal)]:
    bars=ax.bar(x+off,values,w,yerr=err,capsize=4,label=label,color=color); ax.bar_label(bars,fmt='%.2f',padding=8,fontsize=11)
ax.set_xticks(x,['ResNet18','MobileNetV3-S','EfficientNet-B0']); ax.set_ylim(0,82); ax.set_ylabel('Score (%)'); axis(ax); ax.legend(frameon=False,ncol=2,loc='upper center');save(fig,'expression-game','cnn-comparison')
fig,ax=plt.subplots(figsize=(10,5.5)); y=np.arange(5); h=.32
for off,values,label,color in [(-h/2,[69.33,59.55,59.51,68.73,69.01],'Accuracy',blue),(h/2,[66.27,50.34,52.36,66.47,66.40],'Macro-F1 x 100',teal)]:
    bars=ax.barh(y+off,values,h,label=label,color=color); ax.bar_label(bars,fmt='%.2f',padding=4,fontsize=11)
ax.set_yticks(y,['Image embeddings','Landmarks','Landmarks + blendshapes','Image + landmarks','Image + landmarks\n+ blendshapes']);ax.invert_yaxis();ax.set_xlim(0,82);ax.set_xlabel('Score (%)');axis(ax,True);ax.legend(ncol=2,frameon=False,loc='lower center',bbox_to_anchor=(.5,1.01));save(fig,'expression-game','feature-comparison')
fig,axes=plt.subplots(2,1,figsize=(10,8),sharex=True)
acc=[[68.82,62.69,68.07],[68.85,62.72,68.04],[68.15,17.41,42.63]]
f1=[[67.45,59.80,66.62],[67.48,59.76,66.58],[66.83,13.57,37.18]]
for ax,groups,title in zip(axes,[acc,f1],['Accuracy (%)','Macro-F1 x 100 (%)']):
    for i,(vals,label,color) in enumerate(zip(groups,['FP32','FP16','INT8'],[blue,teal,orange])):
        bars=ax.bar(x+(i-1)*.25,vals,.25,label=label,color=color);ax.bar_label(bars,fmt='%.1f',padding=4,fontsize=10)
    ax.set_ylim(0,82);ax.set_ylabel(title);axis(ax)
axes[0].legend(ncol=3,frameon=False,loc='upper center');axes[1].set_xticks(x,['ResNet18','MobileNetV3-S','EfficientNet-B0']);save(fig,'expression-game','quantization-comparison')
def diagram(folder,name,boxes):
    fig,ax=plt.subplots(figsize=(9,7));ax.set_xlim(0,10);ax.set_ylim(0,10);ax.axis('off')
    for i,(title,detail) in enumerate(boxes):
        y=8.5-i*1.85
        ax.add_patch(FancyBboxPatch((.7,y-.55),8.6,1.25,boxstyle='round,pad=0.15',facecolor='#f7f9fc',edgecolor='#9ab3e2',linewidth=1.3))
        ax.text(5,y+.25,title,ha='center',va='center',weight='bold',fontsize=15)
        ax.text(5,y-.18,detail,ha='center',va='center',fontsize=12)
        if i<len(boxes)-1:ax.annotate('',xy=(5,y-1.05),xytext=(5,y-.72),arrowprops={'arrowstyle':'->','color':blue,'lw':1.8})
    save(fig,folder,name)
diagram('physio-stress-det','system-architecture',[
('Sensor acquisition','ACC required; optional raw PPG, EDA and temperature'),
('60-second window + signal validation','Filter readings and check which sensors have usable data'),
('Calculate features and run the matching MLP','6-25 inputs; normalize; 16 hidden neurons; stress probability'),
('Run predictions every 5 or 10 seconds','ONNX Runtime thread counts set to one'),
('Show predictions and save history on the watch','Display heart rate; save up to 2,000 predictions')])
diagram('expression-game','system-architecture',[
('Camera capture thread','Read camera frames and keep only the newest one'),
('Find faces and prepare model inputs','Track facial points; resize each face to 112 x 112'),
('Run the model and smooth its predictions','Seven expression classes; average recent predictions'),
('PySide6 game interface','Recognition, imitation and live practice'),
('Save each player\'s baseline and progress','Compare face movements with the player\'s neutral expression')])
