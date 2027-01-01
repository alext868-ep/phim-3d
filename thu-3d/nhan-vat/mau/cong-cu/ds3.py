from ds2 import *
import ds2
from nv import *
DS.clear(); BT.clear()
TIM=dict(mau='#3d2358',lot='#efe8f4',co='#231236',co_hv='cuon',hv_mau='#d2a84c',gau='#231236',gau_hv='cuon',gau_rong=90,tay_rong=100,dai_tua=False)
def g1(T,t6,g): q=(0,.196,-.066); toc_vuot(T,t6,HM); duoi_ngua(T,t6,HM,c=(0,.205,-.09),dai=.5); quan_mu(T,t6,g('#6b3fa0','#c9a6f0'),g('#d2a84c','#fff0b0'),c=q,r=.029,tram=.06); bui_cao(T,t6,HM,c=q,r=.027,h=.032)
nv('truong-cuong',ten='Truong Cuong',cao=182,da_='nhot',dau=g1,bo_mai=True,skin=dict(nhan=.25),mat=dict(chinSlim=.75,chinSharp=.6,chinDown=.35,eyeSizeYShrink=.7,eyeOutsideUp=.6,eyelidStraightUpper=.7,eyeJitome=.35,eyebrowRotateInner=.3,mouthCornerUp=.35,noseBridgeNarrow=.3),mat_mau='#4b3a63',ao=TIM,ao_shape=RONG,dai=('#231236','ngoc','#d2a84c'),quan=dict(mau='#24153a',hem=1.),giay='#17101f')
def g2(T,t6,g): toc_vuot(T,t6,HM); bui_cao(T,t6,HM,r=.025,h=.046); tram_ngang(T,t6,g('#8d93a0','#eef1f6'),(0,.215,-.066),L=.08); rau(T,t6,HM,'de',1.1)
nv('dao-hu',ten='Dao Hu chan nhan',cao=180,da_='nhot',toc='#8b8d94',bong='#dfe1e6',long_may='#d6d8dd',dau=g2,bo_mai=True,long_may_to=.9,skin=dict(nhan=2.2,ma_hop=1.6),mat=dict(faceMale=.8,chinSlim=.8,chinSharp=.3,mandibleSize=.25,eyeSizeYShrink=.5,eyebrowDrooping=.8,eyelidStraightUpper=.4,mouthCornerDown=.2),mat_mau='#4a5058',
  ao=dict(mau='#a9adb6',lot='#f3f3f1',co='#5d6470',co_hv='may',hv_mau='#c9ced8',gau='#5d6470',gau_hv='may',gau_rong=90,tay_rong=100,dai_tua=False),ao_shape=RONG,dai=('#5d6470','ngoc','#dfe3ea'),quan=dict(mau='#6a6f7a',hem=1.),giay='#2c2f36')
def g3(T,t6,g): toc_vuot(T,t6,HM); bui_cao(T,t6,HM,c=(.02,.196,-.062),r=.027,h=.04,d=np.array([.3,.9,-.3])); day_buoc(T,t6,g('#6b3a2c'),c=(.02,.196,-.062),r=.026,d=np.array([.3,.9,-.3])); rau(T,t6,HM,'quainon')
nv('tong-su-thuc',ten='Tong su thuc',cao=167,da_='hongdo',dau=g3,bo_mai=True,skin=dict(nhan=3,ma_hop=.3),mat=dict(faceMale=1,chinFullCheeked=.6,chinRound=.5,eyeSizeYShrink=.8,eyeDrooping=.9,eyeOutsideDown=.5,eyebrowDrooping=.6,mouthCornerUp=.15),body=dict(waistScaleMag=1,neckShort=.5),mat_mau='#4f3a30',**TRANG,
  ao=dict(mau='#6e3b30',lot='#e8d9c0',co='#3f211b',gau='#3f211b',gau_rong=70,tay_rong=90,dai='#3f211b',va=[(620,1330,76)]),ao_shape=dict(RONG,**BUNG),dai=('#3f211b',),quan=dict(mau='#3f2a22',hem=1.),giay='#271a15')
def g4(T,t6,g): bui_cao(T,t6,HM,r=.022,h=.034); day_buoc(T,t6,g('#4f86bf','#9cc4ea'),r=.022)
nv('beo-kiem-linh-cac',ten='De tu beo Kiem Linh Cac',cao=170,da_='hong',dau=g4,mat=dict(chinFullCheeked=1,chinRound=1,chinRoundness=.8,mandibleSize=.5,eyeSizeYShrink=.5,eyeSizeXShrink=.2,mouthCornerUp=.8,mouthWide=.4,eyebrowDrooping=.2),body=dict(waistScaleMag=1,neckShort=.7,shoulderBroad=.6),mat_mau='#4a3526',
  ao=dict(HN,gau_rong=50,tay_rong=70),ao_shape=dict(HEP,ArmFat=60,**BUNG),dai=('#4f86bf',),quan=dict(mau='#eef0f3',ung='#2d3a50',ung_y=.62),giay='#2d3a50')
def g5(T,t6,g): bui_cao(T,t6,HM,c=(0,.196,-.062),r=.03,h=.036); day_buoc(T,t6,g('#8a5fc0','#d9c2f7'),c=(0,.196,-.062),r=.03); tram_ngang(T,t6,g('#ccd0da','#ffffff'),(0,.214,-.066),d=(1,.3,0),L=.085); mai_dai(T,t6,HM,dai=.36,x=.082); toc_xoa(T,t6,HM,dai=.72,n=11)
nv('lieu-mi',ten='Lieu Mi',mau='kho1',cao=166,da_='trang',nu=True,toc='#17151b',bong='#4a4660',dau=g5,mat=dict(eyeSizeY=.3,eyeSizeX=.3,eyeOutsideUp=.55,eyebrowRotateInner=.15,mouthCornerUp=.35,chinSharp=.35,chinSlim=.3),mat_mau='#5b3f86',
  ao=dict(mau='#7a55ad',lot='#fbf6ff',co='#4d2f7c',co_hv='may',hv_mau='#d5dae6',gau='#4d2f7c',gau_hv='may',gau_rong=100,tay_rong=90,dai='#b69ae0'),ao_shape=dict(UnderTight=45,ArmFat=10,ArmWide01=45,AllVolume=-35,WestThin04=70),dai=('#b69ae0',),quan=dict(mau='#efe6f8',hem=1.),giay='#4d2f7c')
def g6(T,t6,g): bui_cao(T,t6,HM,r=.028,h=.04); quan_mu(T,t6,g(BAC,'#f4f6fa'),g('#8a5fc0','#d9c2f7'),r=.029,tram=.06); mai_dai(T,t6,HM,dai=.26); toc_xoa(T,t6,HM,dai=.5,n=10)
nv('nam-thuy-linh-can',ten='Nam thuy linh can',mau='kho1',mai='kho2',cao=181,da_='trang',dau=g6,long_may_to=.5,mat=dict(eyeSizeYShrink=.2,eyeOutsideUp=.4,eyelidStraightUpper=.4,eyebrowRotateInner=.35,chinOutlineMale=.5,mandibleSize=.25,noseBridgeNarrow=.2),body=dict(shoulderBroad=.5),mat_mau='#3d5f8c',
  ao=dict(mau='#6a4a96',lot='#f3eef8',co='#40296a',co_hv='ret',hv_mau='#d2a84c',gau='#40296a',gau_hv='ret',gau_rong=80,tay_rong=90,dai_tua=True,dai='#d2a84c'),ao_shape=RONG,dai=('#40296a','ngoc','#9fc8ea'),quan=dict(mau='#4b3a66',ung='#211933',ung_y=.62),giay='#211933')
TD=dict(mau='#6a4a96',lot='#f3eef8',co='#40296a',co_hv='ret',hv_mau='#b9a3dc',gau='#40296a',gau_rong=60,tay_rong=76,dai_tua=True,dai='#40296a')
def h1(T,t6,g): bui_cao(T,t6,HM,r=.03,h=.05); day_buoc(T,t6,g('#6b4fa0','#b9a3dc'),r=.03)
nv('ly-son',ten='Ly Son',cao=174,da_='lanh',dau=h1,long_may_to=1.,mat=dict(mandibleSize=.8,chinOutlineMale=.7,eyeSizeYShrink=.35,eyeOutsideUp=.2,eyebrowRotateInner=.15,mouthCornerUp=.55,mouthWide=.3),body=dict(shoulderBroad=.4),mat_mau='#4a3a30',ao=dict(TD,tui='#8a7a5c',the_bai=True),ao_shape=DO_SH,dai=('#40296a',),quan=dict(mau='#4b3a66',ung='#211933',ung_y=.62),giay='#211933')
def h2(T,t6,g): haibui(T,t6,HM,g('#a98be0','#e4d6fb'))
nv('au-duong-su-muoi',ten='Au Duong su muoi',mau='kho1',cao=158,da_='hong',nu=True,dau=h2,mat=dict(eyeSizeY=.5,eyeSizeX=.25,mouthCornerUp=.5,chinSlim=.25,chinRoundness=.2),mat_mau='#5b4a86',ao=dict(TD,mau='#9a7ccb',gau='#f3edfb',co='#6b4fa0',dai='#cdb8ee'),ao_shape=dict(UnderTight=20,ArmFat=10,ArmWide01=45,AllVolume=-30,WestThin04=65),dai=('#cdb8ee',),quan=dict(mau='#f1eaf8',hem=1.),giay='#6b4fa0')
def h3(T,t6,g): toc_vuot(T,t6,HM); bui_cao(T,t6,HM,r=.029,h=.05); quan_mu(T,t6,g('#6b3fa0','#c9a6f0'),g('#d2a84c','#fff0b0'),r=.03,tram=.06); rau(T,t6,HM,'ngan'); rau(T,t6,HM,'ria')
nv('lu-tung',ten='Lu Tung',cao=181,da_='ngam',dau=h3,bo_mai=True,long_may_to=.9,skin=dict(nhan=.9),mat=dict(mandibleSize=.6,chinOutlineMale=.8,eyeSizeYShrink=.35,eyeOutsideUp=.35,eyelidStraightUpper=.5,eyebrowRotateInner=.5),body=dict(shoulderBroad=.8),mat_mau='#3f3550',ao=TIM,ao_shape=RONG,dai=('#231236','ngoc','#d2a84c'),quan=dict(mau='#24153a',hem=1.),giay='#17101f')
def h4(T,t6,g): toc_vuot(T,t6,HM,xoa=False); mai_dai(T,t6,HM,dai=.3); toc_xoa(T,t6,HM,dai=.62,n=13); rau(T,t6,HM,'quainon'); rau(T,t6,HM,'dai',1.2)
nv('tu-do-nam',ten='Tu Do Nam',cao=184,da_='lanh',toc='#3c3b40',bong='#a9a9b2',dau=h4,bo_mai=True,long_may_to=1.,skin=dict(nhan=1.9),mat=dict(mandibleSize=.5,chinOutlineMale=.7,eyeSizeYShrink=.3,eyeOutsideUp=.6,eyebrowRotateInner=.8,eyebrowGather=.3,eyeJitome=.3,mouthCornerUp=.45),body=dict(shoulderBroad=.9),mat_mau='#e02418',
  ao=dict(mau='#8a1717',lot='#2a1414',co='#2a0d0d',co_hv='may',hv_mau='#f0a030',gau='#2a0d0d',gau_hv='may',gau_rong=150,tay_rong=130,nen_hv='may',nen_mau='#e0641e',dai_tua=False),ao_shape=RONG,dai=('#2a0d0d','ngoc','#f0a030'),quan=dict(mau='#3a0f0f',hem=1.),giay='#1a0b0b')
RD=dict(DO,mau='#9c3530',gau='#e6ddd0',co='#e6ddd0',tui='#8b8d92',dai_tua=False)
BT['vuong-lam-20t-ao-do']=dict(ten='Vuong Lam 20t ao do',goc='vuong-lam-goc',cao=172,ao=RD,ao_shape=dict(ArmFat=-80,ArmWideFlat00=100,ArmWideFlat01=100,ArmWide00=-60,ArmWide01=-90),dai=('#6d1f1b',),mat=dict(chinSharp=.35,chinSlim=.35,chinOutlineMale=.35,eyeSizeYShrink=.3,eyelidStraightUpper=.35,eyebrowRotateInner=.25))
BT['vuong-trac-21t']=dict(ten='Vuong Trac 21t',goc='vuong-trac',cao=181,ao=dict(DO,mau='#c0322c',co='#e9cf8e',co_hv='cuon',hv_mau='#b8862e',gau='#e9cf8e',gau_hv='cuon',gau_rong=90,tay_rong=90,nen_hv='cuon',nen_mau='#d4524a',dai_tua=False,ngoc='#2f9d6e'),dai=('#d9b460',),mat=dict(chinSharp=.55,chinSlim=.4,chinOutlineMale=.3,eyeSizeYShrink=.35,eyeOutsideUp=.5,eyelidStraightUpper=.45,mouthCornerUp=.3))
if __name__=='__main__':
    import multiprocessing as mp; mp.set_start_method('fork')
    with mp.Pool(4) as p:
        for m in p.imap_unordered(ds2.f,sys.argv[1:] or list(BT)+list(DS)): print(m,flush=True)
