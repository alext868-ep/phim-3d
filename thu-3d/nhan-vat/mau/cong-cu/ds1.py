from nv import *
DS={}
def nv(ma,**k): DS[ma]=k
BAC='#ccd0da'; GO='#6b4629'
def d_trac(T,t6,g): ag=g(BAC,'#f4f6fa'); mai_dai(T,t6,HM); bui_cao(T,t6,HM,r=.033); quan_mu(T,t6,ag,g('#3d4a66','#8fa4cc'))
nv('vuong-trac',ten='Vuong Trac',mau='kho1',mai='kho2',cao=175,da_='trang',dau=d_trac,mat_mau='#59616e',
  mat=dict(eyeOutsideUp=.35,eyelidStraightUpper=.3,eyebrowRotateInner=.25,eyebrowGather=.2,chinSharp=.3,mouthCornerUp=.2,eyeSizeYShrink=.15),
  ao=dict(mau='#f5f2ea',lot='#fdfbf5',co='#eddfb6',co_hv='cuon',hv_mau='#c3a150',gau='#eddfb6',gau_hv='cuon',gau_rong=90,tay_rong=90,dai_tua=False,ngoc='#2f9d6e'),
  ao_shape=dict(UnderLong=0,UnderTight=20,ArmShort=0,ArmWide00=45,ArmWide01=100,ArmWideFlat00=40,ArmWideFlat01=40),dai=('#d9c48e',),quan=dict(mau='#efece4',ung='#2a2f42',ung_y=.62),giay='#2a2f42')
def d_cha(T,t6,g): toc_vuot(T,t6,HM,mat2=g('#77757a','#b9b9bd')); bui_cao(T,t6,HM,r=.027,h=.05); day_buoc(T,t6,g('#6a5140'),r=.027); tram_ngang(T,t6,g(GO),(0,.215,-.066),L=.05)
nv('cha',ten='Vuong Thien Thuy (cha)',cao=172,da_='sam',toc='#33302f',bong='#8f8d8d',dau=d_cha,bo_mai=True,skin=dict(nhan=2,stub=.75),mat_mau='#4a3a30',
  mat=dict(eyeSizeYShrink=.25,eyeSizeXShrink=.1,mandibleSize=.4,chinOutlineMale=.6,eyeOutsideDown=.2,noseShapeMale=.4),body=dict(shoulderBroad=.4,neckShort=.2),long_may_to=.3,
  ao=dict(mau='#8a6a4c',lot='#dccfb0',co='#4c3828',tay_cat=330,tay_gap='#cdb995',lai=1680,tap_de='#5c5260',dai_tua=True,dai='#6b4a32'),
  ao_shape=dict(UnderTight=30,UnderLong=0,UnderShort=0,ArmFat=55),dai=('#6b4a32',),quan=dict(mau='#4a3c32',hem=.74),giay='#b39a68',lo_tay=True)
def d_me(T,t6,g):
    toc_re(T,t6,HM)
    c=np.array([0,.045,-.03-bk(.045,180)+.012]); bui_cao(T,t6,HM,c=c,r=.038,h=.052,d=np.array([0,.0,-1.])); tram_ngang(T,t6,g(GO),c+[0,.016,-.026],d=(1,.35,0),L=.066)
nv('me',ten='Me Vuong Lam',cao=160,da_='lanh',nu=True,dau=d_me,bo_mai=True,skin=dict(nhan=.05),mat_mau='#5a4236',mat=dict(eyeOutsideDown=.25,mouthCornerUp=.25,eyebrowDrooping=.25,chinRoundness=.3,eyebrowSizeYShrink=.3),
  ao=dict(mau='#a9c3d2',lot='#f6f4ec',co='#6f93ad',tay_cat=250,tay_gap='#dde7ea',lai=1960,tap_de='#ece3cc',dai='#ece3cc',dai_tua=True),
  ao_shape=dict(UnderTight=35,UnderLong=0,ArmFat=20,AllVolume=-20,WestThin04=40),dai=('#ece3cc',),quan=dict(mau='#8ba6b6',hem=.74),giay='#3b3a42',lo_tay=True)
def d_chutu(T,t6,g): toc_vuot(T,t6,HM,xoa=False); bui_cao(T,t6,HM,r=.028,h=.054); day_buoc(T,t6,g('#243552'),r=.028,duoi=False); khan_dau(T,t6,g('#243552','#3e5680')); rau(T,t6,HM,'ngan')
nv('chu-tu',ten='Chu Tu',cao=178,da_='ngam',dau=d_chutu,bo_mai=True,skin=dict(nhan=1,stub=.45),mat=dict(mandibleSize=.4,chinOutlineMale=.5,eyeSizeYShrink=.15,mouthCornerUp=.15),body=dict(shoulderBroad=.6),long_may_to=.4,mat_mau='#4a3a30',
  ao=dict(mau='#34496a',lot='#f0ece0',co='#22314c',gau='#22314c',gau_rong=46,tay_rong=150,lai=1680,dai_tua=False),ao_shape=dict(UnderTight=30,ArmFat=30,ArmWideFlat01=100),dai=('#7a4f2c','da','#c9a45a'),quan=dict(mau='#3b4250',ung='#5b3d26',ung_y=.56),giay='#5b3d26')
def d_bacca(T,t6,g): toc_vuot(T,t6,HM,xoa=False,mat2=g('#8b898e','#c9c9cd')); bui_cao(T,t6,HM,r=.028,h=.05); quan_mu(T,t6,g('#3f9c78','#a7e8cb'),g('#d9b65a','#fff0b0'),r=.029); rau(T,t6,HM,'de')
nv('bac-ca',ten='Bac Ca',cao=172,da_='gia',toc='#3a383b',bong='#a5a5aa',dau=d_bacca,bo_mai=True,skin=dict(nhan=2.3,ma_hop=1),mat=dict(eyeSizeYShrink=1,eyeJitome=.5,eyeOutsideUp=.6,faceMale=1,chinSlim=.4,chinSharp=.5,eyebrowRotateInner=.3,noseBridgeNarrow=.3,eyelidStraightUpper=.5),mat_mau='#3a3230',
  ao=dict(mau='#4b2c5e',lot='#efe6d0',co='#5d3a6e',co_hv='cuon',hv_mau='#d8b35c',gau='#5d3a6e',gau_hv='cuon',gau_rong=110,tay_rong=120,dai_tua=False,ngoc='#3f9c78'),
  ao_shape=dict(UnderTight=25,ArmShort=0,ArmWide00=35,ArmWide01=80,ArmWideFlat01=40),dai=('#6b4480','ngoc','#4ba582'),quan=dict(mau='#3c2649',hem=1.0),giay='#1f1c22')
if __name__=='__main__':
    from multiprocessing import Pool
    L=sys.argv[1:] or list(DS)
    def f(m): dung(m,**DS[m]); return m
    import multiprocessing as mp; mp.set_start_method('fork')
    with mp.Pool(3) as p:
        for m in p.imap(f,L): print(m,flush=True)
