from nv import *
DS={}; BT={}
def nv(ma,**k): DS[ma]=k
TRANG=dict(toc='#d6d7db',bong='#ffffff',long_may='#bfc0c6'); GO='#6b4629'; BAC='#ccd0da'
RONG=dict(UnderTight=25,ArmShort=0,ArmWide00=35,ArmWide01=80,ArmWideFlat01=40)
HEP=dict(UnderTight=30,ArmFat=30,ArmWideFlat01=100)
BUNG=dict(AllVolume=90,WestThin00=-60,WestThin01=-80,WestThin02=-90,WestThin03=-90,WestThin04=-80,WaistFlat=0,UnderTight=0)
HN=dict(mau='#f4f5f6',lot='#ffffff',co='#4f86bf',gau='#4f86bf',gau_rong=64,tay_rong=90,dai_tua=True,dai='#4f86bf')
# ---- MAU GOC
def m_bui(T,t6,g): toc_vuot(T,t6,HM); bui_cao(T,t6,HM,r=.028,h=.052); day_buoc(T,t6,g('#4a4038'),r=.028)
nv('mau-nam-trung-nien',ten='Mau nam trung nien',cao=175,da_='lanh',dau=m_bui,bo_mai=True,skin=dict(nhan=1.3),mat=dict(mandibleSize=.35,chinOutlineMale=.5,eyeSizeYShrink=.25),body=dict(shoulderBroad=.5),
  ao=dict(mau='#8c8478',lot='#efe9da',co='#5d564c',dai='#5d564c'),ao_shape=HEP,dai=('#5d564c',),quan=dict(mau='#4b453d',hem=1.),giay='#2c2724')
def m_gia(T,t6,g): toc_vuot(T,t6,HM); bui_cao(T,t6,HM,r=.026,h=.046); tram_ngang(T,t6,g(GO),(0,.215,-.066),L=.055); rau(T,t6,HM,'dai',.8)
nv('mau-nam-gia',ten='Mau nam gia',cao=168,da_='gia',dau=m_gia,bo_mai=True,skin=dict(nhan=3,ma_hop=.8),mat=dict(faceMale=1,eyeSizeYShrink=.5,eyeDrooping=.4,chinSlim=.3),**TRANG,
  ao=dict(mau='#8c8478',lot='#efe9da',co='#5d564c',dai_tua=False),ao_shape=RONG,dai=('#5d564c',),quan=dict(mau='#4b453d',hem=1.),giay='#2c2724')
def haibui(T,t6,mat,mday,x=.062,y=.168,z=-.02,r=.031):
    for s in(-1,1):
        c=np.array([s*x,y,z]); d=np.array([s*.55,.8,-.1]); d/=np.linalg.norm(d); bui_cao(T,t6,mat,c=c,r=r,h=.036,d=d); day_buoc(T,t6,mday,c=c,r=r*.95,d=d,duoi=False)
        b=c+[s*.02,.0,.004]; T.group('Dai buoc',mday,[([b,b+[s*.022,-.02,.006],b+[s*.032,-.07,.008],b+[s*.03,-.13,.01]],[np.array([s,.2,.3])]*4,.012,.002,'deu',None)],t6)
def m_thieunu(T,t6,g): haibui(T,t6,HM,g('#9aa0a8'))
nv('mau-nu-thieu-nu',ten='Mau nu thieu nu',mau='kho1',cao=160,da_='trang',nu=True,dau=m_thieunu,mat=dict(eyeSizeY=.1),mat_mau='#5a4a44',
  ao=dict(mau='#c9ccd1',lot='#ffffff',co='#9aa0a8',dai='#9aa0a8'),ao_shape=dict(UnderTight=20,ArmFat=20,AllVolume=-25,WestThin04=60),dai=('#9aa0a8',),quan=dict(mau='#e4e5e8',hem=1.),giay='#54505a')
def m_nutn(T,t6,g):
    toc_re(T,t6,HM); c=np.array([0,.045,-.03-bk(.045,180)+.012]); bui_cao(T,t6,HM,c=c,r=.038,h=.052,d=np.array([0,.0,-1.])); tram_ngang(T,t6,g(GO),c+[0,.016,-.026],d=(1,.35,0),L=.066)
nv('mau-nu-trung-nien',ten='Mau nu trung nien',cao=160,da_='lanh',nu=True,dau=m_nutn,bo_mai=True,skin=dict(nhan=.05),mat=dict(eyeOutsideDown=.2,chinRoundness=.3),mat_mau='#5a4236',
  ao=dict(mau='#c9ccd1',lot='#ffffff',co='#9aa0a8',dai='#9aa0a8'),ao_shape=dict(UnderTight=35,ArmFat=20,AllVolume=-20,WestThin04=40),dai=('#9aa0a8',),quan=dict(mau='#8f949b',hem=1.),giay='#3b3a42')
# ---- HANG DOI
def d1(T,t6,g): toc_vuot(T,t6,HM); bui_cao(T,t6,HM,r=.028,h=.05); day_buoc(T,t6,g('#8a7048'),r=.028)
nv('dan-lang-1',ten='Dan lang nam',cao=170,da_='ngam',dau=d1,bo_mai=True,skin=dict(nhan=.6,stub=.3),mat=dict(mandibleSize=.3,eyeSizeYShrink=.15),mat_mau='#4a3a30',
  ao=dict(mau='#8d6e4e',lot='#e4d8bb',co='#5f4630',lai=1640,dai='#5f4630',va=[(620,1330,80)]),ao_shape=HEP,dai=('#5f4630',),quan=dict(mau='#54463a',hem=.9),giay='#a58c5e')
nv('dan-lang-2',ten='Dan lang nu',cao=158,da_='lanh',nu=True,dau=m_nutn,bo_mai=True,mat=dict(chinRoundness=.3),mat_mau='#5a4236',
  ao=dict(mau='#a3805c',lot='#f0e6cf',co='#6d4f36',lai=1960,tap_de='#d6c6a2',dai='#6d4f36'),ao_shape=dict(UnderTight=35,ArmFat=20,AllVolume=-20,WestThin04=40),dai=('#6d4f36',),quan=dict(mau='#6d5a48',hem=.9),giay='#4a3d33')
def d2(T,t6,g): toc_vuot(T,t6,HM); bui_cao(T,t6,HM,r=.026,h=.046); tram_ngang(T,t6,g(GO),(0,.215,-.066),L=.065); rau(T,t6,HM,'dai',1.5)
nv('tam-to',ten='Tam to thuc',cao=163,da_='gia',dau=d2,bo_mai=True,skin=dict(nhan=3,ma_hop=.9),mat=dict(faceMale=1,eyeSizeYShrink=.5,eyeDrooping=.5,chinSlim=.3),body=dict(neckShort=.5),long_may_to=.6,mat_mau='#4a403a',**TRANG,
  ao=dict(mau='#8b8981',lot='#5a4030',co='#4f3828',gau='#4f3828',gau_rong=150,tay_rong=110,dai_tua=False),ao_shape=RONG,dai=('#4f3828',),quan=dict(mau='#4f3828',hem=1.),giay='#2c241f')
def d3(T,t6,g): bui_cao(T,t6,HM,r=.032,h=.05); day_buoc(T,t6,g('#c2322e','#e8655c'),r=.033)
nv('vuong-hao',ten='Vuong Hao',cao=163,da_='ngam',dau=d3,long_may_to=.9,mat=dict(chinFullCheeked=.9,chinRound=.6,chinRoundness=.5,eyeSizeY=.35,eyeSizeX=.2,mouthCornerUp=.5,mouthWide=.3),mat_mau='#4a3526',
  ao=dict(mau='#c39a4c',lot='#efe3c2',co='#7d5426',tay_cat=330,lai=1560,dai='#7d5426',tay_gap='#a67f3a'),ao_shape=dict(UnderTight=20,ArmFat=45,AllVolume=15,WestThin04=0,WaistFlat=0),dai=('#7d5426',),quan=dict(mau='#6a4a30',hem=.9),giay='#3e3026',lo_tay=True)
NGOC='#e6efe9'
def d4(T,t6,g): q=(0,.196,-.066); duoi_ngua(T,t6,HM,c=(0,.205,-.09),dai=.48); quan_mu(T,t6,g(NGOC,'#ffffff'),g('#8fc3b0'),c=q,r=.029,tram=.06); bui_cao(T,t6,HM,c=q,r=.027,h=.032)
MSH=dict(eyeSizeYShrink=.35,eyeOutsideUp=.5,eyelidStraightUpper=.5,eyebrowRotateInner=.35,eyebrowGather=.2,chinSharp=.5,mandibleSize=.15)
nv('truong-su-huynh',ten='Truong su huynh',cao=179,da_='trang',dau=d4,mat=MSH,mat_mau='#3f4a5c',ao=HN,ao_shape=RONG,dai=('#4f86bf',),quan=dict(mau='#eef0f3',ung='#2d3a50',ung_y=.62),giay='#2d3a50')
def d5(T,t6,g): toc_vuot(T,t6,HM,xoa=False); bui_cao(T,t6,HM,r=.03,h=.058); day_buoc(T,t6,g('#b9bec9','#f0f2f6'),r=.03,duoi=False); tram_ngang(T,t6,g('#1d2422','#5f7a70'),(0,.222,-.064),d=(1,.05,0),L=.085); rau(T,t6,HM,'bachom',.9)
nv('tam-su-huynh',ten='Tam su huynh',cao=180,da_='lanh',dau=d5,bo_mai=True,skin=dict(nhan=1.1),mat=dict(chinSlim=.5,chinDown=.4,eyeSizeYShrink=.45,eyeOutsideUp=.35,eyelidStraightUpper=.5,eyebrowRotateInner=.25),mat_mau='#33363d',
  ao=dict(mau='#2a2a30',lot='#eceae4',co='#aeb4c0',co_hv='cuon',hv_mau='#6d7482',gau='#aeb4c0',gau_hv='cuon',gau_rong=90,tay_rong=100,dai_tua=False),ao_shape=RONG,dai=('#aeb4c0','ngoc','#dfe3ea'),quan=dict(mau='#1f1f24',hem=1.),giay='#17171a')
def d6(T,t6,g): haibui(T,t6,HM,g('#e88aa4','#ffc4d2'))
nv('thieu-nu-linh-can',ten='Thieu nu linh can',mau='kho1',cao=157,da_='trang',nu=True,dau=d6,mat=dict(eyeSizeY=.35,eyeSizeX=.15,chinSmall=0) if 0 else dict(eyeSizeY=.35,eyeSizeX=.15,mouthCornerUp=.25),mat_mau='#6a4a3e',
  ao=dict(mau='#f3bcc8',lot='#ffffff',co='#e58ba2',gau='#fbf6f6',gau_rong=620,tay_rong=60,mep=False,dai='#e58ba2'),ao_shape=dict(UnderTight=10,ArmFat=20,ArmWide01=40,AllVolume=-25,WestThin04=60),dai=('#e58ba2',),quan=dict(mau='#ffffff',hem=1.),giay='#d98ba0')
def d7(T,t6,g): bui_cao(T,t6,HM,r=.03,h=.054); day_buoc(T,t6,g('#4f86bf','#9cc4ea'),r=.03)
nv('de-tu-hnp',ten='De tu Hang Nhac',cao=174,da_='lanh',dau=d7,mat=dict(eyeSizeYShrink=.1,chinOutlineMale=.3),mat_mau='#4a3a30',ao=HN,ao_shape=dict(RONG,ArmWide00=15,ArmWide01=45),dai=('#4f86bf',),quan=dict(mau='#eef0f3',ung='#2d3a50',ung_y=.62),giay='#2d3a50')
def d8(T,t6,g): toc_vuot(T,t6,HM); bui_cao(T,t6,HM,c=(0,.19,-.075),r=.033,h=.044); day_buoc(T,t6,g('#8b8578'),c=(0,.19,-.075),r=.03); rau(T,t6,HM,'de',.55)
nv('trung-nien-mat-vang',ten='Trung nien mat vang',cao=174,da_='vang',toc='#3a3838',dau=d8,bo_mai=True,skin=dict(nhan=2,ma_hop=1),mat=dict(chinSlim=.6,eyeDrooping=.5,eyeOutsideDown=.5,eyeSizeYShrink=.3,eyebrowDrooping=.6),mat_mau='#4a4238',
  ao=dict(mau='#8e8f8f',lot='#dcd9cf',co='#6d6e6f',dai_tua=True,dai='#6d6e6f'),ao_shape=RONG,dai=('#6d6e6f',),quan=dict(mau='#5c5c5c',hem=1.),giay='#33302d')
def d9(T,t6,g): duoi_ngua(T,t6,HM,c=(0,.2,-.085),dai=.34,w=.055); day_buoc(T,t6,g('#4f86bf','#9cc4ea'),c=(0,.196,-.07),r=.022)
nv('nu-de-tu',ten='Nu de tu Hang Nhac',cao=167,da_='lanh',nu=True,dau=d9,mat=dict(eyeSizeYShrink=.25,eyeOutsideUp=.45,eyebrowRotateInner=.3,chinSharp=.25),mat_mau='#3f3a3a',
  ao=dict(HN,tay_gap='#3f6fa3',lai=1640,gau_rong=50),ao_shape=dict(UnderTight=30,ArmFat=-80,ArmWideFlat00=100,ArmWideFlat01=100,ArmWide00=-60,ArmWide01=-90,ArmShort=0,AllVolume=-25,WestThin04=50),dai=('#3f6fa3',),quan=dict(mau='#eef0f3',xa_cap='#3f6fa3'),giay='#2d3a50')
def d10(T,t6,g): mai_dai(T,t6,HM); bui_cao(T,t6,HM,r=.026,h=.04); day_buoc(T,t6,g('#f2f2f2','#ffffff'),r=.027)
nv('thanh-nien-kiem-linh-cac',ten='Thanh nien Kiem Linh Cac',mau='kho1',mai='kho2',cao=178,da_='nhot',dau=d10,mat=dict(eyeSizeYShrink=.5,eyeJitome=.4,eyeOutsideUp=.3,eyelidStraightUpper=.7,mouthCornerDown=.3,chinSlim=.3,chinSharp=.4),mat_mau='#6a6f78',
  ao=dict(mau='#fafafa',lot='#ffffff',co='#ecedef',dai_tua=True,dai='#e6e7ea'),ao_shape=RONG,dai=('#e6e7ea',),quan=dict(mau='#f2f2f4',hem=1.),giay='#d8d9dd')
def d11(T,t6,g): mu_vai(T,t6,g('#3d2a24','#6b4a40'),g('#7a3b2c','#b0664f')); rau(T,t6,HM,'ria')
nv('chu-sau',ten='Chu Sau',cao=168,da_='do',dau=d11,bo_mai=True,mat=dict(chinFullCheeked=1,chinRound=.8,mandibleSize=.6,eyeSizeYShrink=.3,mouthCornerUp=.45),body=dict(waistScaleMag=1,neckShort=.6,shoulderBroad=.4),skin=dict(nhan=.3),mat_mau='#4a3526',
  ao=dict(mau='#8a3f2e',lot='#f0e2c4',co='#c89b55',co_hv='cuon',hv_mau='#7a3b2c',gau='#c89b55',gau_rong=50,tay_rong=60,nen_hv='hoa',nen_mau='#a6563f',dai_tua=False),ao_shape=dict(HEP,**BUNG),dai=('#c89b55',),quan=dict(mau='#4f2a22',hem=1.),giay='#2c211c')
def d12(T,t6,g): mu_vai(T,t6,g('#1f1f23','#55565e'),g('#2f3036','#70727c'),cao=.115); rau(T,t6,HM,'de',1.)
nv('ngu-thuc',ten='Ngu thuc',cao=168,da_='gia',dau=d12,bo_mai=True,skin=dict(nhan=2.6,ma_hop=1),mat=dict(faceMale=1,eyeSizeYShrink=1,eyeSizeXShrink=.4,eyeJitome=.5,chinSlim=.6),mat_mau='#3a3230',**TRANG,
  ao=dict(mau='#5d6b46',lot='#e9e2c8',co='#3c4730',gau='#3c4730',gau_rong=60,tay_rong=70,dai_tua=False),ao_shape=dict(RONG,ArmWide01=50),dai=('#3c4730',),quan=dict(mau='#3a4030',hem=1.),giay='#23231f')
def d13(T,t6,g): toc_vuot(T,t6,HM,xoa=False); bui_cao(T,t6,HM,r=.028,h=.05); day_buoc(T,t6,g('#6a4528'),r=.028,duoi=False); khan_dau(T,t6,g('#6a4528','#94683f')); rau(T,t6,HM,'quainon')
nv('tam-thuc',ten='Chu Ba',cao=174,da_='ngam',dau=d13,bo_mai=True,long_may_to=.8,skin=dict(nhan=1,stub=.5),mat=dict(chinFullCheeked=.8,chinRound=.5,mandibleSize=.4,eyeSizeY=.1,mouthCornerUp=.3),body=dict(shoulderBroad=.5),mat_mau='#4a3526',
  ao=dict(mau='#bd9346',lot='#f0e6c8',co='#7a5226',co_hv='cuon',hv_mau='#d9b56a',gau='#7a5226',gau_rong=50,tay_rong=60,dai='#7a5226',dai_tua=False),ao_shape=HEP,dai=('#5f4024','da','#c9a45a'),quan=dict(mau='#5c4630',hem=1.),giay='#33271e')
def d14(T,t6,g): toc_re(T,t6,HM,dinh=(0,.14,-.13)); bui_cao(T,t6,HM,c=(0,.19,-.07),r=.038,h=.06); tram_ngang(T,t6,g('#d9b65a','#fff0b0'),(0,.222,-.07),d=(1,.2,0),L=.085); tram_ngang(T,t6,g('#c8394a','#ff9aa6'),(0,.21,-.05),d=(-1,.35,0),L=.06)
nv('nu-quyen',ten='Nu quyen ho Vuong',cao=160,da_='hong',nu=True,dau=d14,bo_mai=True,skin=dict(nhan=.05),mat=dict(chinRoundness=.4,mouthCornerUp=.3),mat_mau='#4f3a34',
  ao=dict(mau='#8e2f48',lot='#fdf4ea',co='#d9b36a',co_hv='hoa',hv_mau='#8e2f48',gau='#d9b36a',gau_hv='hoa',gau_rong=80,tay_rong=80,nen_hv='hoa',nen_mau='#a84a62',dai='#d9b36a'),ao_shape=dict(UnderTight=25,ArmFat=20,ArmWide01=45,AllVolume=-15,WestThin04=35),dai=('#d9b36a',),quan=dict(mau='#6d2438',hem=1.),giay='#5a1f30')
def d15(T,t6,g): toc_vuot(T,t6,HM,xoa=False); bui_cao(T,t6,HM,r=.028,h=.05); quan_mu(T,t6,g('#d6a83e','#fff0a8'),g('#b3261f','#ff8a80'),r=.03); rau(T,t6,HM,'quainon'); rau(T,t6,HM,'ngan')
nv('ma-truong-lao',ten='Ma truong lao',cao=176,da_='do',dau=d15,bo_mai=True,long_may_to=1.,skin=dict(nhan=2.3),mat=dict(mandibleSize=.5,chinOutlineMale=.6,eyebrowRotateInner=.6,eyebrowGather=.4,eyeSizeYShrink=.2,mouthCornerDown=.4),body=dict(shoulderBroad=.7),mat_mau='#4a2f28',**TRANG,
  ao=dict(mau='#8c1f22',lot='#f0e2c4',co='#1f1b1c',co_hv='may',hv_mau='#c99a45',gau='#1f1b1c',gau_hv='may',gau_rong=110,tay_rong=110,dai_tua=False),ao_shape=RONG,dai=('#1f1b1c','ngoc','#d6a83e'),quan=dict(mau='#3a1414',hem=1.),giay='#17171a')
def d16(T,t6,g): toc_vuot(T,t6,HM,xoa=False); bui_cao(T,t6,HM,r=.03,h=.052); quan_mu(T,t6,g(BAC,'#f4f6fa'),g('#2f4a78','#8fa4cc'),r=.031)
nv('trung-nien-mat-lanh',ten='Trung nien mat lanh',cao=178,da_='lanh',dau=d16,bo_mai=True,skin=dict(nhan=1),mat=dict(mandibleSize=.7,chinOutlineMale=.8,eyeSizeYShrink=.45,eyelidStraightUpper=.6,eyebrowRotateInner=.2,mouthCornerUp=.45),body=dict(shoulderBroad=.6),mat_mau='#39465c',
  ao=dict(mau='#26395c',lot='#eef0f2',co='#15223b',co_hv='cuon',hv_mau='#8b9dbd',gau='#15223b',gau_hv='cuon',gau_rong=90,tay_rong=100,dai_tua=False),ao_shape=RONG,dai=('#15223b','ngoc','#ccd0da'),quan=dict(mau='#1b2740',hem=1.),giay='#14161c')
def d17(T,t6,g): toc_vuot(T,t6,HM,xoa=False); bui_cao(T,t6,HM,r=.028,h=.05); quan_mu(T,t6,g('#d6a83e','#fff0a8'),g('#3f9c78','#a7e8cb'),r=.03,tram=.06); rau(T,t6,HM,'muot',1.)
nv('cam-bao-lao',ten='Cam bao lao gia',cao=169,da_='hongdo',dau=d17,bo_mai=True,skin=dict(nhan=1.6),mat=dict(faceMale=1,chinFullCheeked=.9,chinRound=.6,eyeSizeYShrink=.4,eyeOutsideDown=.3,mouthCornerUp=.5),body=dict(waistScaleMag=1,neckShort=.5),mat_mau='#4a3a30',**TRANG,
  ao=dict(mau='#a87d3a',lot='#f6ead0',co='#5e3b1e',co_hv='cuon',hv_mau='#d9b65a',gau='#5e3b1e',gau_hv='cuon',gau_rong=100,tay_rong=100,nen_hv='may',nen_mau='#d4ad5e',dai_tua=False,ngoc='#3f9c78'),ao_shape=dict(RONG,**BUNG),dai=('#5e3b1e','ngoc','#4ba582'),quan=dict(mau='#4a321c',hem=1.),giay='#2c211a')
def d18(T,t6,g): toc_vuot(T,t6,HM); bui_cao(T,t6,HM,r=.024,h=.042); day_buoc(T,t6,g('#d8cfb8'),r=.024); rau(T,t6,HM,'dai',1.8)
nv('ly-truong-lao',ten='Ly truong lao',mau='kho1',cao=170,da_='gia',dau=d18,bo_mai=True,long_may_to=.8,skin=dict(nhan=3.2,ma_hop=1),mat=dict(faceMale=1,eyeSizeYShrink=1,eyeDrooping=.6,eyelidStraightUpper=.5,chinSlim=.4),mat_mau='#5a5048',toc='#e6e7ea',bong='#ffffff',long_may='#cfd0d4',
  ao=dict(mau='#ede5d0',lot='#fbf8ef',co='#d2c6a6',dai='#d2c6a6'),ao_shape=RONG,dai=('#d2c6a6',),quan=dict(mau='#dbd1b8',hem=1.),giay='#8c7f66')
def d19(T,t6,g): c=(.022,.196,-.06); bui_cao(T,t6,HM,c=c,r=.027,h=.05,d=np.array([.35,.9,-.25])/1.0); day_buoc(T,t6,g('#6b4a24'),c=c,r=.027,d=np.array([.35,.9,-.25])/1.0); rau(T,t6,HM,'rialua')
VANG=dict(mau='#c99f45',lot='#f3e8c8',co='#6b4a24',gau='#6b4a24',gau_rong=56,tay_rong=70,dai='#6b4a24')
nv('hoang-thu-lang',ten='Hoang Thu Lang',cao=170,da_='tai',dau=d19,mat=dict(eyeSizeYShrink=.9,eyeSizeXShrink=.4,eyeJitome=.7,eyeOutsideUp=.5,eyePosIn=.3,chinSlim=.6,chinSharp=.9,noseBridgeNarrow=.4,mouthCornerUp=.5,eyebrowRotateInner=.35),mat_mau='#3a2f26',
  ao=VANG,ao_shape=dict(RONG,ArmWide00=15,ArmWide01=45),dai=('#6b4a24',),quan=dict(mau='#5c4226',hem=1.),giay='#33271e')
nv('hoang-y-de-tu',ten='Hoang y de tu',cao=173,da_='lanh',dau=lambda T,t6,g:(bui_cao(T,t6,HM,r=.029,h=.05),day_buoc(T,t6,g('#6b4a24'),r=.029)),mat=dict(eyeSizeYShrink=.55,eyeDrooping=.4,eyebrowDrooping=.4,mouthCornerDown=.3),mat_mau='#4a3a30',
  ao=VANG,ao_shape=dict(RONG,ArmWide00=15,ArmWide01=45),dai=('#6b4a24',),quan=dict(mau='#5c4226',hem=1.),giay='#33271e')
def d20(T,t6,g):
    bui_cao(T,t6,HM,c=(0,.196,-.06),r=.03,h=.046); day_buoc(T,t6,g('#8d8a84'),r=.029); r=np.random.default_rng(8); L=[]
    for k in range(9): a=r.uniform(0,6.28); b=np.array([0,.222,-.065])+[math.sin(a)*.022,0,math.cos(a)*.022]; m=np.array([math.sin(a),.6,math.cos(a)]); L.append(([b,b+m*.018,b+m*[.035,.02,.035],b+m*[.045,-.02,.045]],[m]*4,.008,.003,'thon',None))
    T.group('Toc roi',HM,L,t6)
XAM=dict(mau='#8f9296',lot='#d9d8d2',co='#6c6f74',dai='#6c6f74')
nv('truong-ho',ten='Truong Ho',cao=168,da_='lanh',dau=d20,skin=dict(ma_hop=1.3),mat=dict(chinSlim=.8,eyeSizeYShrink=.15,eyeOutsideDown=.2,eyebrowDrooping=.2),mat_mau='#4a3a30',
  ao=dict(XAM,va=[(560,1380,85),(1280,1300,70),(1180,900,64)],the_bai=True),ao_shape=HEP,dai=('#6c6f74',),quan=dict(mau='#5d6064',hem=.95),giay='#3a3632')
# ---- CHUONG 11-20
DO=dict(mau='#b5352c',lot='#ffffff',co='#f4efe8',gau='#f4efe8',gau_rong=56,tay_rong=70,dai='#7c211d')
DO_SH=dict(RONG,ArmWide00=15,ArmWide01=45); DO_Q=dict(mau='#8d2b25',ung='#2b2022',ung_y=.62)
def e1(T,t6,g): toc_vuot(T,t6,HM); bui_cao(T,t6,HM,r=.026,h=.046); tram_ngang(T,t6,g('#4fa37c','#b9f0d4'),(0,.215,-.066),L=.07); rau(T,t6,HM,'de',.7)
nv('ton-dai-tru',ten='Ton Dai Tru',cao=169,da_='gia',dau=e1,bo_mai=True,long_may_to=.3,skin=dict(nhan=3.2,ma_hop=1.2),mat=dict(faceMale=1,eyeSizeYShrink=.25,eyeJitome=.45,eyeOutsideUp=.45,eyebrowRotateInner=.4,eyebrowGather=.4,chinSlim=.7,chinSharp=.5,mouthCornerDown=.35,noseBridgeNarrow=.3),mat_mau='#8a6a1e',**TRANG,
  ao=dict(mau='#232327',lot='#e6e2d6',co='#4d6140',co_hv='cuon',hv_mau='#87a06c',gau='#4d6140',gau_hv='cuon',gau_rong=90,tay_rong=90,dai_tua=False,tui='#6b6f58'),ao_shape=RONG,dai=('#4d6140','ngoc','#87b08a'),quan=dict(mau='#1c1c1f',hem=1.),giay='#151517')
def e2(T,t6,g):
    c=(.03,.194,-.062); d=np.array([.45,.85,-.28]); d/=np.linalg.norm(d); mai_dai(T,t6,HM,dai=.22); bui_cao(T,t6,HM,c=c,r=.029,h=.052,d=d); day_buoc(T,t6,g('#4f86bf','#9cc4ea'),c=c,r=.029,d=d)
nv('bach-y-de-tu',ten='Bach y de tu',mau='kho1',mai='kho2',cao=177,da_='trang',toc='#3a3236',bong='#77696f',dau=e2,mat=dict(eyeSizeYShrink=.4,eyeDrooping=.35,eyeOutsideUp=.55,eyelidStraightUpper=.55,eyebrowRotateInner=.15,mouthCornerUp=.3,chinSharp=.45,chinSlim=.2),mat_mau='#54606e',
  ao=dict(HN,gau_rong=50,tay_rong=70),ao_shape=DO_SH,dai=('#4f86bf',),quan=dict(mau='#eef0f3',ung='#2d3a50',ung_y=.62),giay='#2d3a50')
def e5(T,t6,g):   # bim toc to tha truoc vai trai
    bui_cao(T,t6,HM,c=(0,.196,-.06),r=.03,h=.03); day_buoc(T,t6,g('#c23a30','#ff8d80'),c=(0,.196,-.06),r=.03,duoi=False)
    duong=np.array([[.078,.03,-.055],[.1,-.03,-.02],[.098,-.085,.045],[.088,-.15,.095],[.082,-.24,.108],[.08,-.34,.108],[.078,-.43,.1]]); t=np.linspace(0,1,len(duong)); u=np.linspace(0,1,40); D=np.stack([np.interp(u,t,duong[:,k]) for k in range(3)],1)
    ke=np.ones(7)/7; D=np.stack([np.convolve(np.pad(D[:,k],3,mode='edge'),ke,'valid') for k in range(3)],1); S_=[]
    for j in range(3):
        f=u*math.pi*11+j*2*math.pi/3; q=D+np.stack([np.sin(f)*.0145,0*f,np.sin(2*f)*.008],1); S_.append(([p for p in q],[np.array([.35,0,1.])]*len(q),.03,.024,[(0,.9),(.6,1),(.92,.75),(1,.45)],60))
    T.group('Bim',HM,S_,t6); e=D[-1]; b=D[-3]
    T.group('Day bim',g('#c23a30','#ff8d80'),[([b+[0,.006,0],b-[0,.012,0]],[np.array([.3,0,1.])]*2,.036,.032,'deu',None)]+[([b,b+[s*.014,-.02,.016],b+[s*.024,-.06,.014]],[np.array([0,0,1.])]*3,.012,.003,'deu',None) for s in(-1,1)],t6)
    T.group('Duoi bim',HM,[([e+[0,.01,0],e+[s*.006,-.03,.004],e+[s*.003,-.07,0]],[np.array([0,0,1.])]*3,.03,.02,'nhon',None) for s in(-1,0,1)],t6)
nv('tu-su-muoi',ten='Tu su muoi',cao=158,da_='trang',nu=True,toc='#1f1d22',bong='#4c4c58',dau=e5,bo_sau=True,long_may_to=.75,mat=dict(eyeSizeY=.45,eyeSizeX=.25,mouthCornerUp=.35),mat_mau='#2a2226',
  ao=dict(DO),ao_shape=dict(UnderTight=20,ArmFat=20,ArmWide01=40,AllVolume=-25,WestThin04=60),dai=('#7c211d',),quan=dict(mau='#f3ece4',hem=1.),giay='#7c211d')
def e6(T,t6,g): bui_cao(T,t6,HM,c=(0,.192,-.065),r=.034,h=.05); day_buoc(T,t6,g('#f2f2f2','#ffffff'),c=(0,.192,-.065),r=.033,duoi=False); tram_ngang(T,t6,g('#eef5f0','#ffffff'),(0,.215,-.07),d=(1,.25,0),L=.08); mai_dai(T,t6,HM,dai=.26,x=.08)
nv('chu-su-ty',ten='Chu su ty',mau='kho1',cao=163,da_='trang',nu=True,dau=e6,mat=dict(eyeSizeY=.6,eyeSizeX=.3,eyeOutsideDown=.15,eyebrowDrooping=.25,mouthCornerUp=.25,chinRoundness=.2),mat_mau='#6a4a7c',
  ao=dict(DO,nen_hv='hoa',nen_mau='#c9564a'),ao_shape=dict(UnderTight=15,ArmFat=20,ArmWide01=50,AllVolume=-25,WestThin04=60),dai=('#f0e6d8',),quan=dict(mau='#f3ece4',hem=1.),giay='#e9ded0')
def e7(T,t6,g): toc_vuot(T,t6,HM,xoa=False); bui_cao(T,t6,HM,r=.029,h=.064); day_buoc(T,t6,g('#d0382e','#ff8d80'),r=.03)
nv('mat-ngua',ten='Mat ngua',cao=181,da_='tai',dau=e7,bo_mai=True,skin=dict(nhan=.5,ma_hop=1.2),mat=dict(chinDown=1,mandibleSize=.55,chinSlim=.35,faceMale=.8,noseShapeMale=.6,eyeJitome=.8,eyeSizeY=.15,eyeOutsideUp=.3,eyebrowRotateInner=.3,mouthCornerDown=.45),mat_mau='#3a2f26',
  ao=dict(DO),ao_shape=DO_SH,dai=('#7c211d',),quan=DO_Q,giay='#2b2022')
BT['vuong-lam-15t-ao-do']=dict(ten='Vuong Lam 15t ao do',goc='vuong-lam-goc',ao=dict(DO,tui='#8b8d92',dai_tua=False),ao_shape=dict(ArmFat=-80,ArmWideFlat00=100,ArmWideFlat01=100,ArmWide00=-60,ArmWide01=-90),dai=('#7c211d',))
BT['vuong-trac-ao-do']=dict(ten='Vuong Trac ao do',goc='vuong-trac',ao=dict(DO,mau='#c0322c',co='#e9cf8e',co_hv='cuon',hv_mau='#b8862e',gau='#e9cf8e',gau_hv='cuon',gau_rong=80,tay_rong=80,nen_hv='cuon',nen_mau='#d4524a',dai_tua=False,ngoc='#2f9d6e'),dai=('#d9b460',))
BT['vuong-hao-dong-tu']=dict(ten='Vuong Hao dong tu',goc='vuong-hao',muoi=True,ao=dict(mau='#86603f',lot='#d9c9a6',co='#5c3f28',tay_cat=330,lai=1480,dai='#4d3524',tay_gap='#6e4d31',tap_de='#b9a684',va=[(520,1300,70)]),dai=('#4d3524',))
BT['vuong-lam-15t']=dict(ten='Vuong Lam 15 tuoi',goc='vuong-lam-goc')
BT['mau-nam-thieu-nien']=dict(ten='Mau nam thieu nien',goc='vuong-lam-goc')
BT['vuong-lam-15t-rach']=dict(ten='Vuong Lam 15t ao rach',goc='vuong-lam-goc',vet=True,ao=dict(mau='#77695c',lot='#cfc4ae',co='#4f4338',dai='#54403a',lai=1500,rach=.75,vet_mau=True),dai=('#54403a',))
BT['vuong-lam-15t-ao-xam']=dict(ten='Vuong Lam 15t ao xam',goc='vuong-lam-goc',ao=dict(XAM,the_bai=True),ao_shape=dict(ArmFat=-80,ArmWideFlat00=100,ArmWideFlat01=100,ArmWide00=-60,ArmWide01=-90),dai=('#6c6f74',))
def f(m):
    try: (bien_the if m in BT else dung)(m,**(BT.get(m) or DS[m])); return m
    except Exception as e: import traceback; return m+' LOI '+traceback.format_exc()[-500:]
if __name__=='__main__':
    import multiprocessing as mp; mp.set_start_method('fork'); L=sys.argv[1:] or list(BT)+list(DS)
    with mp.Pool(4) as p:
        for m in p.imap_unordered(f,L): print(m,flush=True)
