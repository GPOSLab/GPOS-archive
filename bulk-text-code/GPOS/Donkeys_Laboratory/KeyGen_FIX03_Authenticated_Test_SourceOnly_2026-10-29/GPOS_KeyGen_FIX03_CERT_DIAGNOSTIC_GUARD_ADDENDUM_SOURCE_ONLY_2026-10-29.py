#!/usr/bin/env python3
"""GPOS Lil Baker / Donkey ONE-GO Android9 GPOSKEY1 signing trial.

100% OFFLINE. SINGLE SELF-CONTAINED NONSECRET TEST SCRIPT; reuses LOCAL Lil Baker
Android tools, BC 1.80 jars already on phone. Creates NO production key;
installs NOTHING; no GitHub, Dropbox, network, ADB or software packages.
All key material is disposable, generated under private Termux temp and erased
by removing the temp directory on completion. Do not use real keys/passwords.
"""
import base64
import gzip
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

EMBEDDED = {'recovered_qualified/KeyCreator.java': {'sha256': '57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd', 'body': 'ABzY8000000{^{Qad+Fc5&z$x0@2%6DwY`8O|rGF+ovd6>czJFtR!8Qm-fLVBq63qjsR^dslWT~0FVShQn5R4dM}PdfOm(x!`<%=NNI3Mmy86-+Fz!L@GseBO)ps%(Tjtf9llPJOp+v9`WHza2b+Kj88M%Vc+bCiHX8Z=gg>Wr%?>)}1}u~Qr+|J6nE#J}!VBL`;1OT&fJ!z=;w$*YvU?G@`qm=xBIi-KjX;vJjLIbQfth5nobzRTr}-7r+M6ZAg2E?yMSY(5FE)~mvy5(z;xw0YnK8OP=$tgmWyh>Fl`H=RUmgL|r6s8v6fDRyE;s&bwmGBxE2FPitQXTgZ4RTXWB7y#0sirlFPV@XbLRMkozpl>)*Vxn2`!Uto8~x3eQGXw<SXromVpV4SRB%<W$0x)spBMocUlJC@HP8a62s8Wg2yx>K}3Zhpsoqn3p7T)>=5_}NhJ@6J?ET>Jd$P{KYH*2?Ec{+VR4XcQpv)z%RubyA2_qX9eBJXG~!frj0Kf)<}14Y?0Gd$v-S)t{7(#OB+Fkw5j-n}@3L=+iXXY+!gs_Zhnm_!bEcvT<BrJXctc#6YjLmMxZTlzZM_ytju?%{$iORBlco{U<VlR-$6f<p5YHJVhleE2qo@xeWyv*(*)=(eBDSQ_I9ujx*xJ*ZfTcL!>rG+XWiXT3Tu2Ob{9eD3*GQt)UT5dS$lB}sGC5AJSvH}9dD_$b^V#f8zosPo_!&zh8nAH`dA$$6(&6XP@Vk$@y#eVBd;QwzufyHnhr55mAzK(+wD7_GmvZIx$&cjesINp5zQ`|x64e_G@NtdY*Gc_A_V1>)w*nL<37ASqBCiwpCP9$`0xSvnl1o7r$sP2XF_~vE>0v$^_Q)<VUS&Mv$>Ya*>SHob@+@G4W0=e|wSog|(g=4eIl*l94Y1CEDkBiu*E9yf$s$Uw{ese2`S|V8fTURx=7FLY<U%IlW<b~ttOa-BHH0cA2!uOef{SHDKw40)AnB%{IQ!*vdj8wbv*VXOc>@9^akMc@W1-$mgn~dcu0jHNbvB#7p1$9MM^`L@JX8qyq$}8zg1>-Fo~K`pI<G*fpq9OdjXRDMcL_j3k=P!43Sl2O`Upq*w!mY8IAWnU43h)RHXuqz_!*F3MKf4&3N}es890U6GlG;m#9FFxaioq!8`LT?1F}CLd+@J^zCn)1FN&>Fm)G?JBwaq6778`ysj2BJE4oA+A;fi(h2^sgMW%SXb)^_gED}W^Ccpn~Q#R2CW6e_-YQ)DnLz_r_#HQ1CoZ;&MtO^1kn%dwz4p|D20-tG4$~4GIkTrw`!f3D}7Yz9AD(%n!L!R%(Qw>>s_V1iV!mH`jQRe-{#<*(>S_tn7TocOpcalM1#yzez+8EDRkN`f1(Bw{V150Cq%r?&EwwQH#eoZysLc-dATKN9i^!#LeIz4?uAVk`0!H+G+%OnOej?)9mq>)#M;NqKx8S2z+HJI;i$SVoDr0Q#GxVEhr--O8WcO!Z^a=E)c(^flF9<xP4hv9aiz9vM&1;~>pB;e@^>$)58v1=$n#ENTIgtR9Um7)O;MJ#jltm2|xh83W7B8psx!ktw*)uRI9nZ35)(KdUl9MvZyXE8{!vUV%Ya`;|ED=oDWwT#n3<hBC<jV;d<sx~DYU`2qj0UpgxkKYrzq&!AM1}dMSDTXPJ5rgQ|36Y|pW*M5ye;yCP)P4~N0w{oyP8m*y0FopNkj>fa$s9@q4hfB|lWcQP5Ui}MgXL$IB?NIGt`N`<EMG+`H5fBk2cfx4h6-XKY|PUrp%8{;D-Np1s16KLAgPYzRrme2oM-Z*R@%6RVf3>}V}CS5cz1HN=-PShk@Xz=0l|t1PebAlx;z+u{IWlII=b!k+cIW{XcmjcD~~$fsn~lz@jh^0U~%&0`O^;8_e=L(`L5m>&~1!pZhl+Y?}Q6c*`nM9m<eGbIuYi>!fR_e(0E8%RJiSVBac<)sQjoiQ#3PP(On^zh*67Q{*uWf*pf637@!Wdd)$21q@`2~bs2034;9qbZ1VJ4`n8<nP`-sN3HBsj(U3ZtRlW&o<1FmAu)e=#UR!#HO}fYh*az%kLJ3$Yq-(l_I0_Z0VeE)n`&Bh(rZHe3UGV*&x8jdFnlV)KrKt+QV_V|zBQxf&s5k**Oe2PP3g-47V9lpVSqy>&eAlW)^CijSuqawUlo-;ak)uuIPKg_VLgUM$Wen3)*FkY=-KA>BgQ_@ISkoB%%}jm>HT-fuJAFl7&SvM|7dujCn>80Inlv=i=t@En&aWT_;a6o-*ffY3m5|%~+lpVcj8+h_#?6XboW!%ZbF)>Gg(KxzIj390o-Kk!$?0<5jR1;&mR|s3Mosj)CBu$Lwx9tx&G~#>zVaZpeH)8B#crvIw&>7BxNVr#S*9`wSi);8Kd?K#HFH2klL`6)VFSGA-EE<Yo};dQtAcUTNfPE!4jan9;PTiszUpECq&=TbX78rw?-j&SQH;kq<`_th!R3I&iG=410I#bdB&8fJLzZYZm(nSyyJ|!k<#E#x!dF4H*vR^JL^h0Oh?lk&^bH2*5D2&mHT%yDiN_gRL)3+5j|m`iMy``Qf+8_Wf=dt^#908E1BiVEJJo?jK(U4#*$o#`HF5Ob&XRn&f>#&(iWzovfj!g!d*$FYeiLIGll}mU{Oi67WIe!~05`6=T!Afn&0tp8bk3LKXo>YA81*4sS|95Gtjshnfqj)Pz!^EHy5Z7Fy_n2E4JilY{R9j@+%P#*nzKDw92iuK%|nRz5nnLL*N#J|WhozehXg=0*ZI^8pu-m%ug$Tyg;HD_Rjp4n7Hpx8;W{X(o5Ep$gka}!bsXmININK2L9~rRo`x8Mb#Y&|YKx95Hen&IUG4QyG6Xw9bBY17AWj!d`g0IBq**x8zlHyH{@ZvyIXZH6Qb0XL^HB50Ki-{SSC>Y$NghO}_|fE)X5Zb_*w%ahPkok&((pFUsd#h*+WT)y<4Ov^2Q<d`3Jf5`lpTe}=IrVe;Kwevm7tyV`fV#{tIn*z;?^$zdo`d8)`ll)=cs_WrWo72Ry|pK{*a~GyE$F8-JOr9+?;uT5BeVgOB-Ny!b{UC2$PtZ?wC0$O-<*<z)JgAv`(R{66;+~t7{di<KnyYtPHKzMo`+_N~(2%Ol)mAuejGS#h?MURQ?{QuWJZJ>wH}RZH<h|?nja>Y0N(>>RZnM?DHSoI@MvWdx~3cnpaZVeT3?1)kbI)^bZ^W6xFI~NSQjdI@9ct-PUc<%AM@OeCI@<(uj3sf@JzX?Uwe4ot)h39AsI3J8TTr^Ny2k$`@6l;b4`|%tH`1Fp@O6g3dYeSy~L#H)bYy_Tq|L7})xQmx`Y?p^EDj_^|j6rNx^`&(1V2je}=JOB)|}^No;f?Sq~GuBo?AVB>JChlk|(=$Je<fA>bC(XmA?z=n4idZk3~r{nX1c6gU7Qw2J{VI;JTQCxabXV*rw;+fZ*oF3w-wRU&#g27DvwzrFVJUN`y3{zeBAp+8=K9s>mPx;*2+y7f>CAE}l%%7c3En-_PN|6imzb3zBW-~#>DvD_F2HG?O)YZU@prcfPrG{2&SE!2MU5e0l!Kwk7n)fEuQoNF@j)^t49Tljx^0wP(UJEa$cVM(=M9}N88E=R6Hl%M++RlI1K`i@(5Hs!5<oXn$Ix4#NV@{qLnyjBiqt+}PeE9eU*Kuo+h3cp*PK$#9s1+e}mnR5<#R3A)RdsIya<=j)pNy{(9@@kp@?NP9gTxns1{7FHx*->A#nk~VX}wSPjesJTrr_#}1=z@K`6g;=CG{^nW%MFqnuNKXp`D~Y<ZW&DqE68~p1JtYs(5v_rump_4FJN*Mc53wAcTJD8U(A&-m&#|rhqaYz*GlMfG-$<bd)Qa85<@km;zL}KnIfyf+%RZJSPI36Ub+mEcEZv;x3D!`?R@D`LMmIt+mzPqEEXNu^O7nsa2QMjF}!{>Fm{IjpBmX7L00e10Y<<Y|x;cJY%TMCs3;l88Qcb0%TZF(0TpTq3pj`P>Hz>_u3JrT774&qUB>QO0;mPg?0;CMgiN3nDUlM3)r+TAURt{cRED-uC!K(`<!SO-m-SszMTut7{o8{j_|m7g~?uUTaMU@XiXRiRXGPPUoY?6svi$hdwpNeE^B%SlS#<JTC&n&7I}KbZVFUrKlh$LwO+wKq0$gG?s7)HH&WF-8A$m6w!t)}H1Od)2)lO8Hz2(~kM?hR14HRAWOTDw^qV*HkeEy~9k2A0+nxUa0wyZ8O)dZc'}, 'recovered_original/DonkeyEncryptedBackup.java': {'sha256': '349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc', 'body': 'ABzY8000000{_)m|8v?l6#t#S;w?XHrUi%O+TLzic4xp%SQ}u0Ztd-QoMH>mY9v>Zldv}b`<^U=zhFw%+wC^rC4lwxzJByRl425kAPWkCSh<T>DE9+hugC`~BXV=rXs}f*q=rApEpa&$Zg;I|H<{0=JgXfW$*^uHSQ4qIb|;$fkjSuSf2*>jqCp~=Ub`2RQ%Ryp_S?S?Xsnswd&IA(QW!&@EvV9aWKv!98qJGUStQXcay==@y6n!q8_0F6h1+BCvJ%vG4An}iU(xkT5@;dU^-?OPfqT)r8WTxYR8u*@7hez^cYRcOKxk{)$~BIkJZZoa=#Pf4{CDu$>q0Dr7J401m<tI6f{0PB+lqy>O?j$|hH!%jNMZy4*Mwo-UDRR}4aFTunkXZ(2DH<YlwgeCDTt|D5stb*i9`kzVxpIDLzj$)KseC*IAQ_Q5Hdw>A{rWfqdQa%Zw9a+nz}F?O@YMd;w>65{^8d!2~3#*f1x{^2F5=vpf5#yBkm!IBSAtJ20WxO#ee95P02!%c*%m}O}*h451s#*FiArb5KNcoWrP80dar>g<0gqPqHx`giBfk$hHaBDYjpgoH#s>q{^Oc3A%Mv_TTyP5F%BA`rd;TeD8i`39aqOeL=n|+BQO_?$B8Z&MBIT$bm`?L(Owi4qgVsxTp2NqX<5O~J?{tb{7L)t`HMD!DAhIYzUsd`ZC_q_z4qkN!=W@vFVRa(3JXY@#{iRy9^pG!Vx;IOQQ&!f7hX!LmY_&vUE_kADx!cQx74-e&pmB{O2MW~Wj5Ku6iNzrm~BnDsggo);4(ap#6lSr$BjAT1Y?VE2J{8T*5Yqq*R`no)Bt>9$!-x8^)gNqKEXqyB&ak77=YD(gMH`s_i*K140>=5M;GJK1ed_ck-MPUG$rL!`;Pl&GV><A!Jv7zUoXZEzxvmc!DxtTPYy`hip&O6|Js}4lnKsx(do=Ooz8)o6YuqO)_phi&6JZD2c(CiVb9OSPY;MAU}jVAV%8l@t^D@~CZxiTb>_-@I~%|D2E(cUwh%+-^cf<^d>ooT7|zDtWHP?I_9p(Ucj;Xl1qbI{`d;6^-Wp6x??#j_aOpjT6a0IIe}%+8E#~daf+^FQ!ADUNIobDZ9~gfK)X8ZJ41eK!B7-HnrDMc%yp%-IW~ylO=%o~Q3ih#A26pqXIXD#~aDEOv!B+73bJhMPGL-1xaLJ}kQ?2+<b>*q?7&yIy0rs&4i9ESTu*vDI)6UTwu9Dbr5Vpmv-7EGdb&s;OW1d?Qu@EbjXU5shRhD-1Y;tb;&v|M;eUlgL{aIDkwy1(|p`ZonBF}@gA9hl4#3}f0g<Ot(&Nd6<)tAOoPntUpW*zn%@;#D^>>#igQ>O^nrYp=Y$=U9g-0t9F<`4S=Z`j-^u8W-EqyTTGUsH@WH;pNMH{jaYX+L{3rNO1&Y#1&vJ0E8^9BjlG3wnn|MDpLQXA3Hc(sEsZxOwc(2?G0Zp8Ym$dBAb?p?&8Fne7;x)bUV^Nf<J|DB{XIcDBnn(@v(qANH=_ji<A#QQvQEikokS9Q3^fM)Og#wUY+(m?_o$m{V+(EsM8iy)Q{@z>Y-f*rHdYvJ6^b!=D}xr(}T%$mWOQrD<i=7ErGSnK~&i6Kgc@cU42#$osOo$y#Z;vh@x`yv}@YL8q13NWYepHxH<&S}rLoX{xWo9?vUg?dIH_vnZ;um@SA-WfH<6kvwxIA9}DX5>=sEw2{JRkJ_S~!T+NKQ!Ld=J~ZtA8bV5Vk&?Fi^=>3?{&_-rWCJhqSIMISd+ijuB)CECk7W*jTG)3O0)MQUpQ>u=b|eMm`{-|9ikzbXPjds+15=6rsuYkF->i|*94Ti(ok{_5os>A?>|fx<oR|Q+9w}4R9iBZl?d(egwPSom76{sc@#1c*VBMHBt=~x}6v2cWI&)4jh&<25n(!@j?&tHeAj58*9&S`Y)(~I?o!^u$1ze{5j|r}()OO2m7@Kt{+c@&g`F8J*8?u5`95}$Wk3rQNE@>bZ95+&-IaFb>smu@KS?er9Y@3$~>u%rg*_Qm5dA#rcA9y@J#qSV!ty7hiUR>s_`YzVq*9*31h3%cewtb$Y2ZieU`aOT8oK<=%ob&gP+23uJ$huk>Jeyl3JWjY(Fg(<8_12I72VGZAr?&zFui?>*s^gqTs|UgDNa+l?eVf<3?zsFF2RbxFG(?mrjYsWtFF|k@Dph(9XKsu3l3ji1*+R*i%udX$BCUPxCMCZXO>g5e&dJ|8aiyuXc3X7|PM^Q{VzbM@SiRXTcRQ>1H>Q`DD-zfnxT9umJHUx1GEJ>U$GF}!+I${}kcLI(+6VXa!Z*EN9A~$0P7Nv_8h-&o`gPCF7XSb'}, 'GposKeygenEncryptedSignerPort.java': {'sha256': 'b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24', 'body': 'ABzY8000000{^X9?{nHX6aJpRLgmB7^uQr`)AX*nwnM;8nWn%1xwO;EFp3eNH%9g=$w_H1|NFZu{|1}1xnnv_u%*@R>e*)>DFJnF>4Fj0U)hVmSN1Jiujnn49=$o;+vBUimzw;S-ceg{-#%Mwb{5X(OrCDN>ny3PdgsDB#kAe=XIv~CDSg>?HTOmJ(6OdsM&+y%eOKEf=iFoVJNU2a-31r7gP?pFGhj&dvf@>;{2*XrrwyvL<Ts%PYrf)N(VrocE3OpGQBRpvoD*v9*<+@QPZe`R$@SVkXM#!UjpOgmSC^G|YmBs|q-$03;=*^S$6&h;o<H9s&&m04FeV?^8f=s18{&NGjVHbSIX;?6%3;BS3+|CK#0erNpqk%s50)or*+v`V!R4sqGza~Q&!p4tcYEFT#5pCx*Ca?ICE6#hWK^>TVPB0`z9gYyB#{0rGzcMpNM%fp7@a8?z!zLl&v^O4`FsfD0aHXT8Q7pM*ylp98G746+h7s45)E{H0mdBR%5|XG><q9U2B$=_|AkyKWlRk2A-sJB4zN4!hss+g_JZ)n<1V2drwXlsQQ|VG`JB5D0U5t<H;-PN*rd<yATNq9gn~h&J^X-C1(FMmcKIESUcrBoQx79UYc-g|=j+-lND-N_*hMn@&>0^d5d;n4irm8<YbH!OYDz=p!h|S;DvBQb^#vn+=c++g{){zSC#_b41XQVeU(TA4Sk2tbG+N@qgbpC^Fq3|og2+|P5HM7($qdruLPFOz>A+x!^5f-r0`7VY#_?$9CrfY?{wXFD*ZdB)CCNDMWg2;d^am3{iJ}6AeS^0YlL;}PnS;GJ-*dCst_J~-b6_ag)&&#kCXOM^Ob!t`-}eZ760adUI-L%wCm-9NrcVD)=VCB)$ZK-gIywe#&5vKn;n8oWh3Pw&vg+jf!(Q2PcRrsbfHF`T2ybm6&%hSwWrN)KzQ+I+X)5cGd+FaRl9p~92!8mSScc(juEy)tjSm??R<qDpo&5cGIx_iKsbTV#JWJ+wlZRI1MaGPFfADT_aWS}>UiA7O#`P_OxzDT2;D{|kk4pUdsL6WKs0o({c2BCf%c>3ItRn8!S^)xy2P9>(BiS4nVrJLsr>Wh81M-e?gozKYpaOC;p=y>)vUI0_HhQ0OB%}cN0(t3%5mSU5jOQ))1neC^)5VAzWab+dGu3CR9BT$i3hPKgw?eL1Vi79HI1I{+0geArLile?r2;0S>@JutYbB57IZMYJ_{J)+k*D5QX3=^MYzg49LAIbPX4P$oRcdv`_0p=Hj|P{+X$`?gc8?rP-aDf)4BZCR6ETqAv@#ex6bk1V257s!(9p9~Sw8H+Ro@v+M^3x@STX(b3;AJt&L^jHIdT3a;8WLSYCGO?{z3Kh<r)Ul*)XR3jD2=e%@%1zaGO(4v0RF8Kmo!6_(P?L#pT+bhw3nbX>Njs<ZWZj%(p!z7U0_-<md&$sqpX(Id1)a^3R}?bUi53Z>$tC_{oH;Ngsx_DL(DX$-C)qHmurZE}%eK<wR-w;v@B-{8nt%6G5o0EyZh(oZ(<Jshoc)Rx}9cjmL0t=!US^Pa2sSAFWKR+xL<NQO@fd!N-8XOhMe3R`bLp0`_$UP=}?h`t|lS!&DZ|+^`9p*-n5t#rKG2=$Wy4fqe$8!j(qi%rqsTGmv+KzJp$X5Xtdo%1mG@!$%8?5+8lZKW~!5Yx4Rv+5b!IZ?ao1V6}ukK8&J{gfUchupZ3KB9UOqncRpFKk+Px&5P&k|JB+r85rj_U9mXgVP}+38pnod3z3`3D2eTdU3yXx#miTfQ85tHf-u*_ePvA4O>AzoHLZOND*ht#U&=S_Uk$7$?m)!PQtC_tbd!R6BsR%(D217q>phXw^fuWp@4BhLM#O$~(%R}=F{kIXB(yxF6Kf0yMkp6-K@DOUJyq31L)7sAb394EflCV}&C#P#sqBn35HN^M<n!46jX54|JT$6jHoSG!;nAbY^;vSLv7xs>AF(3Efvq$?ycAyie7C$5w*pQpCM$(KGpn0a*l^r%m(Z4Kc)ij5LYv=O&EK2X-;Wx{t%q7^+kcizTQ=W%%j+<G4%4r{pBz8bp5X9D)CsUJrpq>q2TNs+7lhB4(0H=njHmP*Pyj)BFlCZ`13T54vdm&+5L@cz@^1=<te;O$den-+M?yjGK-Xh8+{#BOgi54F9<s<WBJ?~Yocwd6xk0%LJlbVrN=qgR-!w2)FuwB)^p7YQS21@SRDz?G47?@bszPjlDhpYqaIP%dLMop{Y5MtH{?k||t59ikl0sR)2sM`j=5`F@+7z5j+%eA&@RWqBX0FHmJm#;e*BO~@jmYka>=9F;hxv7VNCCibb8K>YkFH$sz0t?J)NbZjL6qnCc4HR{t`_DL8F^zGZd}}J;%$qUXyhzD5r<tP*6?aAc10yv+Xi87qe>13MZ(yGZ<hAlro@l&ltl%=H@dd7l6CUoHIi(XH@mnu=Gk5Q7ydny9jcfWU4z=A!C+D^N$!vEO{{)9aH5<z)4p>R*Qz2If&sd+N$yZjpdyJ1gTUi>0j6VQ5zSW{`ZuGVXo%tQ0{v7s_>$WMn;H<clZ$9;*Tqk@mAUj+k=C$k^1c~;pfi?8v#e&2d`>HZGdbFz)f5<Z2A@Yl-oC!KuSPvMlUM1w2jXI*CsrnASn^w0S4pC&V#PR|=xVe#cedNbhAUAWvh4o;F=2^bWF?cXo7bDwi7V5fiP5xzOKoO#x5Gq2dZiXpUMkV>=58P(z|#5odfzZnkkN^*%Bg8Q&c;$2ngVoFmEYU)s|p;I9mh^kI^-X{Aupdss%^OlSHNe)^+QqJ)X{~lj*Jd`X<eJ9oOcHDbyBYqE}IOt!^q1gHj0lxiU%|a3|PXb=dGBMLrv^KbhfbldGz4$8U%{@?dUrG<v-WurCykKjPnXlUci&`PLK;1<lam2wm9(wvhpf|UeWWhxs$W~P}`<~co1~*hp6eW*Y7*sX|L<_C%wt%>99Q>Piy2?62}SM<}wI&cbgI(f&&3GhfNZ~OO_kud%)d54Z_c;114w?&E^tAFID!(pZL#EMp8z1ZDp}BDNABI8}+*9&h-7@qFXD^2`FN19Uqod<HO$n0m$X0!)G1<00'}, 'GPOS_GPOSKEY1_JvmBridgeFixture.java': {'sha256': '4bc3f9b7a470f683d412823f87cde04fbc9e2d8f60474ecdab0da936cfd656a3', 'body': 'ABzY8000000{@Lv-*ehH5Ps*c*zi)53u=;?>%(PuaKKH{P+($unM|+42zxPVWXY9eQeT_@{Z=**^6MsgFvi;b_S@ZWx8TVw&kz!wv#ijT-C~vVTQri-Pg*UJ7uq=Z&R3i%q1i%6WFP5aPhP&8aJPKrDt26@+@#|I)wpm%tH*{GlhO!RvCn8NaT<sWt$S=!Iw4tT46p197ek$JiA4MT{(cMg;cPOFVW1V|1VcX8hC6Mlzra??Ezyd95yqnkrsr4V>+m|fflI8;P}P2y(ajN{TA|bhGLJUUXhCTQi9zlVxPtMWLIVWPV60>Xcf_BJgt8)~nsO=8bZuD_QeX<HuvB3_m+0XfdivZ{^xa_MnVqa%ATO<h6eUs^;ean3eI#TjROY$7Zx!WSiUbxyaS4g!*4C_N8|t%9tNhf6G{cYLrz;J@uNKf*`&q{w{j9V|A?HE`u``7I^&4=L*$%j+(RUW2p9$8TT6_B=77%zNCQ)T>341*_T04NkJGh_>GA=`tl{qT6g$UY~B1qgR!$am^@JC61(st)$8_8?Qn?SFAWqMHu{(AUr$H>#!s};$F9c=Ida_hkF->|uft9-60^Py0;^<`&^;Lls=7e=gn-yidTk$JM@hH6Q|nE1~0pzZt8jc-QN^Jsd}?^27p$A`xsx})*58%O=CXu8*CPWQ>NmUr+RZBC<F7Ow!FhW*Pglec4%()(V<+OP?loGZ%pv<^UeAno=*l~O*~JL=J|M<rXE?Ev|`u?34%VyePn+Mot)GR$bUVv#A*fuG0r!KOk7JIU>k+=@V#t|%Qvqk=PoR?8KVp6W3s9e4faBB&#_erZ1eX;e^8XV73B)chH4Se}t1F+4he=WB{lDZ^<r8%5VoaO29-7&C%oqz>gI$z<~7ba>I9g~N+5?zQ2MCJ>i`+qZl7qpRsGJ`a!o{P2L0pmAa$5)xs&<aG50ym~2YWipFKe@DadB$_oT4R#B4-)s~4w9$UT>SpgXqUb=gfc;jN!E0p<=9R+^96sT=>$+|JyMGSf{g2&)HlCT@x0>gD>py$iIcUiS000'}, '__native_runner.py': {'sha256': '703579625941daf7532fd7d11913e706c368482a1f7e13b256afcc2304db94a7', 'body': 'ABzY8000000{^XAdw1f-lK-Di(ednAK?cP8<%Hy5j6GyLz`@LHvNOIqdbEtLLE=h+v2Sj^`~IrCCB(xXCmWw*TWWPzRoA<!`^|UdO%#?b&o6U-%hpfvBJk_Ev$M17>ExD`*=68A@F#X-T0v;WLHKmeCgUM<yl5RnrnTgZCcYp3R%NB1Sm3&z?U_r~_nk2C9M+${XWLqNTW2wkVm+6e4f~huVt6%~4cW)r;W--zY#j#9#*V$fFHgSuJY<n~?|c3|1Lo)l=3@q^;>`1-*jz46nkj~T9)AtOhaYlyzV_mG8%xek;j#Dp$q7x5fZCfV4xA?z@_R3eLjgr+^Mw}yu*26JfBbm)#QwE0m!9i!C$}`MQs84~VTL}BA{K7^h(*DYW9+LJFPLjSaJDw12y{3RGku3ePky}Mv1b$cY-Pqg1V?l>igTNYM=S`vd(Q`ttf!cl)}HTkM=%k9H=)go49nTo=+{b}S)u3La{+c4*crZFY`mpYng_u$(sQ$o&jgvK3uI!s<l~x$D=&^Pf=%*A(~cFG9gPXA?FF|VAfMsmn%glblEkn$<ecRtQ{%la0J#br!KlJ{4s5l9Ef2Y4r2H#``-6~^+UWl@w`O)y!iBO_u%T~<PisKGFztuUT1~%(jseC!_tWpUpqGc!AdHha;GB`@pz+Igbs>0m<vqrmkgG`$Z&bEy>|tA~>YWOP!(ux6;5{CXZenklj*>y-+%Q-%!*DkQ*f5y4T7wJ-#}8tmO;Iix3h&ou81dwNVMdFkXC<%yi~>J-4k8J6ZN@Yu0XoHNG9^smL<^!SecM>rkPW>|Mq<8NyWTRL|8Gye=H9TW)HCzmBrAe4zy?U}Lh(r1YCB_xl(@H!Bb{AN*myE$o3#TqhOR7yh3L8IXnf0h?DrhQkM;`DYv)XBwq2KZ+LdkvKTW5>TXn~2HBGDCY*%aDmeuXLtya6%?Krm6GF#1NqgAonrfcC()p4}qA-Y#65h1QOx=yFvws^bVG0l$IZg*Q|y;HBYP2TKu8m&&vsk?T^s<d6FX`4>XZFjmDZgQ*59Xmn%ZFMAUR-@Uh*|mDR=CrC-v)kpo+pKh2j#;;?ZnIUlTdiiTR<pYmr|MQ()h=&WI5yhi)vi@*q}aZ#*o3ZO*>$&TwarGm;<h?<r%|nSYIV2MwjEw+fO%bBb2@IT(r7oh?U+`@F}wAa?Sl7ULxS#<i4c6-Gy&FZx{lj0JG@c{E?#TZ>fmI(U8&SNt!l%n5+bKoF|9_Y-gK;*TeaI9bU26bv&JUiH*CAzY1cXNr&_Cbnq7#(ZkeXpuqzP0Rclu3RSubSTaNA8&8o#s$7(j5PNUmBq<_zB34X2JaVuS@UKPN)7G6va$+w#o*LI)-Zr7|-Yc;p&0&b_#fbgBJ!@Ce)rD=Cb9Dn4d{lWYG^$;qr*}+P`ha%`uxD~vAh#;XWFDl(NSZHyLu{UhYzZT&q1B5K{oA9jOic{#~&|h}bzo@kI9R3*)u`%u6l1&M@mu`O>&)*H_qd^IuO0`O@Re~XwZij=}aQ>Yp7WHR?ccV|k=N4Xo=8w}8YjgGz0gK(n!8$*DwE3ER7rAi!P$<jg9PYx`n0aza>cavUlpE9Wsn%@e3*v(agXFH{Y&}3A&1<2h6_^<@SFWZXHwc-vaS?2phcK02nk&mO&zY;kPdIs)d%aaCGE376yF~)EF8xm)t0m5m!vuVMSnx;3yGLdLVg%I=Um;lL?Z9_D+E$U-fx{I*&qa0+v-IN*4N`=NOOA;75}4<2g9o06H{TZ7_eF*bsW(O<f+rOvjo_g-4>t*dkVl(k3{LG_vyPM@{~7s4{;?of@JI|GkawWXT#Hx|Y~uAM7LXAA`D5}(2=QA;sL!AkIf2BdOLh?9?7JST?6&oWva2X|co?3uEfO5yk11zB3|}GquaJ&#dl94=Oo_sUh(!^?!8-J|<oCfaA_|$t34Uqw$>hek>W^+d&W47@-b!Vl9n&s9SMCZ0-8WYpQbazIFBGz}`1X!^dppV^9*sZsZ$_8K?dW>kpA+_v<KeH<;b1<zy!p-O4+g_29<@E4kqD%Gi512=<nGeDU&Q$&{W4{aWx#<bxsu#q_oP}Ry}TxzZ;^@rHa)-@5Hxx;A=DZ@Ao?O2-uq&3{Sb*zkyUP`tTL+WUl*Re$SX831ntA<_I5PBHn2G|^U2Kk<?_8D*iCF!Gxyo5KxVd}dyzp>&1XUO$CtASSU0`t&yk9MFn;OJv^@xt8MN5(!o9VK{o^6HKKVEs42{`jGFK~!OCewGtb=$(nSu^`Uq$)M&evok0z(-q4jHoE(JYjL6h(|hPphTpKd52hp$eoR3Bux@-=L_lPb{&pKQpkC5B>Sz-A-FUgjCYqPUuYv`xRlo__}a?EPKW0vcP>}+ehD17GxxHF&kZ850g#OrgmFVYES+|D!q$h$5<mGVUsITkUY4zMAa7Wyks(xu{#MyFe{y};|YYKs)2^UW)bMNT!n=&2vB(R*k?paxG*n7v31Ymyq2imyUB;4hFv`O{T8||mFqyN<XMOgeE}bqFO)T<?4`(gAb>~TNhswTZ+St{+JGdlxvv%Ob~+1ENz!0F#U<(C1^ovaD^&#__IJJ);cN_hB3mZiS(mkh)loU2v))V|MUGNrr)M?xXC10`=4YMqU<VM)D1Q_6L7;`?Q}TDZcz%RgDZ_5=f#@^3qLo)(6d^U*$17D)#TSEui^v{|GSv8qD!LB14h0c8g`9x5iGf6>KWG1uFT-C4H_7w=%qHWT--@gfv?`TMeu9s#BcQkr4Ckvxu@&J3g!Qyd?3Ow*U4ia!bG6&CeAmB*@L+jG+gt66pX>l>oaa6nA*XT+QB385hRwqmb&yS2iwy1%im1TU&fc(*Px)Xh3-{^Ai<{9vbW75Ld<TNb90&E-SR{_{RwmL2YFBvilK_krx&qv1D|1O=hXaN}IvcW9S-z3eVv<<4+Mo=SiKqo-z4wEVa#U1~%O?fN;<gDDXVgNteb+A`>0?`Sx#8?9cqP0tRk@-IWIc(#gQS#tEU*wskwj}OkmT`@TmrlyIU#eo%!gY3XKz*b$7l8>zWZK!Rq_1xP5z7Xw(!M*q$C6PqLYPKo8Jda4iWsLWMDWmBtwnCa5f)ZjRyTWBGqs@naz<SPz$PmaWgy!cyK-k5PQAfwW{{Vp6O+9B)JA2`hz(#j>&kqhf&T;&<M`_H8#lSj7G=-B@_7~;Y$eTFK}(2j{h&$mN2OUh`nA_gs=T!<bk~&xcT=m6Ph1-JnEg`;g?7;@Jo~^QIusJ-W1>PBx%HwbNuE%n<ckjx~i1A=XbR1`~P}@kBWr9gMkUCgmda0EK9le*I5-<2vS?_^fFMZcW~K=4mQtg&=pi%`ZD;M#xg}3F?X|EuFM#DX{db$U%;Td-&>78v|<9bKz%@R1u|^D%nM32`*TAj?)!{L>Fh~INw5a<kNul8S>5INS(wQ1(u7WXCg<_Z*xMq`P$Tw*H2)R#0J+60(_6wf!o{LAq8=By>;CvR(eH)FHA&Y@JC^QGG*(3>beBtOGGy$L7g01pu7#w7+QCxM&KZ>XnI3YH0)%Wb?^@1V)Ayo<zKeB96HuRX>H?bK)1?<8(gfjCo;K$__B3i>lpN7CE2X7LDaBfX!XfP!#jc2pP6A;U8maN#6EQyhSlIih+ly7;<SRit3B`gP)O+B>51Lcf)VuaW@<m@gP{o0zymzqHvU@5W7Tq3g2Xr0vDD6`q3U3kbMG?!_Z)x1J%i8za4v^=A(^2np0_`;o%;N;?c=c=gk<Y_<O`Y-l;#ZU(cNqqV&c^4YfYnM#I)vws^DE>-7_-+}F~dHLI9gHhxcI$f;$23xLeq6~O-CttEj{N@M;tQo7TT+hHBiB>p{PzqGOnbzw?|+?3&dPJ-G6&|_gay3EkmhrX$B;1iV%VnCKN92AIfLJJN0jSd0{083jc=ZD<L8v94PwqD0X14MLc~t1dFotBv5i%20{-aPfvszKo!pPn{cyXCquemWr~vm5q5t)92;p5F!8~&;b1tL&J9&CX80`tiQKf8fvn$$!DgMW7K$nObSPbls*Nv^Q}?7H@0<s*4Z^AF>Oni)NV0OTHE~4yaQta_Gno!gQ2m^yDHVeS@ldo}d16SX4lFYOK_z)qwG~yDl*l_KjusAz<cTnHVxs!8o4hL<vn7tgQp|RI3#X@Ma1{@Gy_qG|T1tsJohwDLdCzrx(N0_YD~#zSKXk$cX#%BIOvGB0N(G%NCOgh<2c+E{={5!rx*s$Gz;V8Se+Gqv|3)}yw?#vc$~)-HbT;}V5}tYgdT6|x++04dB=SI29jGaXElL*Uo>X;&sy%6Y(zeJWW)0l;TqKN&>FO}{gBsNzS4-_^t}Gs<R5eZe@n_7Ux-s$szjs#ED`&e>^h}hZXFvax`!QM0Fx`*NRSwcSTg37Dyj+g3yA=#Isj4B!G6H!Sm3UHVpXHDx*bfj*?+l3FsxyqYcs@&VnsY_SfTHbL^=N!-t}tHFD|)qbIT_Pg1Qpn4KjqkubeK&&mvqg_^KYGpPs!G5ogKK?4DWe-@U=`(ARbYk(qVlv8%oHRJ$VB`9Z4otu{c{{CFTSo=~OoYc8C^cB=_Q)%ZL+-AIk|Ve?r}^k(wS9{;9||zEA>3i8pzL3O$@KCe`QFs2xW}6==m|1>Q;tR;`#kVRWPwGuh+`Q^GpWC$5&11OT}vf^kXm@c7%YF{OlO{cFEJo!1N`kj8j2H!ePoZswV-D@`#h(;=Pj9qrQDtl%^>^?kS1yMl^YheVuF53;A7rFwS;wIl1=$0Th1EUShncTP<_?(I^u=i0a&-9k^Ouo9aaz2E}U+bLpGjPjTj0)hw*NaF1{xn9wQa+SpCgXqYpbG!YpnNbw=_KcqFjsdiiOMi%ujf}FW<rz7?VMEnpg~Ia^%`+)IkQ+LO19Pb_lNg2RKgA32u%x3jX)T~96I!^^?44ZG1Bs$0yI4ZWPHSI6VKIB|bww8TEU!g&DA>0!sg=!4n@$=<0EUAN<Ru@ms|;WF?C)jk%g`Sw?v@@Rjlzq3EX7Z2L?vzdesGIuc+%J~OO!wqurw97<S>OQEGF|g*F+JaVp-uNpl!9Jq=8JDHi=AGi&20Iy0*1vzn%nE|5MYS^%$^9B=FBES<?49b`_H=)Yc<Z-l~!xPmIaO`Sj!bHKvuwMafcx*wm~@A4HM53&H92G0GGRnF9wpr~8ZgD%|hmi4V^;(TV9iw1P;=3kvGTC2AT)2?LM)+-rKjau*`M-feAL+p7;g5gb&UY(sr=d}SiIbM_@q?7B^j|5grfYhMb~u96C&FaY2vgQ5N+hWfWK)W3-#TaticnDe$SqKxd-bd66nI&J$@7tv-g8DEWNABHdZ=FAm5c0!r9$re&oO0ddgQRZ;O`fQo+;`{#b#h=3p4;SoEZ|i#zASU%yt|~THYkJ*xRzlO&9W4ESz4a9tm{cdxRZ&@S@o0_$UevzIV+p9;{x;~OX@%e=6IKOB_k1^4dUP4$_{>HfUi6Z=;?9Kxp%d=iiQ&PC(7~Ku?_}D0e$uiMq{+#NrOo>vro$N&;b=bgC{tzfwGwGDIStyi2TX6d*B<zL+=Alw-LwATg}A3IK~a{ux$s@DQdIjz0shNyFdt3E;-bW#wu9u>r&7gGB>-@)O79Y93v=G{p`s7^J8{PG>{vV3sD8wzlNKdLGWiqy{9tl9Oq0afaNZw{LG7uU&qk$(<)>^lvCRH-RO|eZ+!s|%A5n+>z{V3c8l!Hzxj6+r<3kO3+sN1z@Wy&$Avw~{slq&7yR8|C$!h1yK^34K^`qhXsaP)Mp`FYBMfq;n!Nv!-s9P^ToLZVx@N{k22toraL3oJi`Y~_{y(wz<A=G7M8p+*R_2CcMsa|1nV!kNLH>mL*@|B>{ZWq-3tT5tXFS%f<_rv=QQqy=U#`6x3?9dYzx_X+tQ=E2^Wpkty2fL2%&YPmH3f$yknyRWIEsIk(9mg;gx;#utinT=N;S?nPweiRwii=ANzFhaTVRFYbZK|qU%}OEOCT<(0&^K@;=hxzRTSA|z!)=y1SQa;zSUwO8fKI}FWv?5sh{pwm2+*UR!Y2L^zDON_#Mwr-NCxtBXIG~pD9Z1hCWsC=E!E|&jN|(OyW{Z}4)Kq#WeA|zvxh>_6MmsrQ<r_XxV$HBLs68VTVBsoo%I5uQ&Q9r1MpotCy$H8FcLp7qK!@W)(m@TqUeEol0^R~9C?*SHG9@l$>qRo!=Mmh7zh%EL8@#RDl({hTTfBUSI~<%FBQFz`#(D4T_Axl000'}}
BC_PINS={
 'bcprov-1.80.jar':'caaf68a5fdf4a8e039b7e2623aa8370038614b14fbcd20ab4835db2f1c7e823d',
 'bcpkix-1.80.jar':'c4cc7873eda3b123859fc8c6aaa4c0afbb25131e2f796dcfc51beadb54d84993',
 'bcutil-1.80.jar':'278f097ff10af9b8f0ae317750fcd831f9a0122f5f1be844d2fd9de972d05c94',
}
class Hold(Exception): pass

def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(131072),b''):h.update(b)
 return h.hexdigest()

def roots():
 home=Path.home();pre=Path(os.environ.get('PREFIX','/nonexistent'))
 return [home/'GPOS/LilBaker_KeyGen',home/'GPOS/KeyGen',home/'GPOS/LilBaker',
 home/'GPOS',home/'android-sdk',home/'GPOS/AndroidSDK',home/'GPOS/Builder/android-sdk',
 pre/'share',pre/'opt']

def bc_existing():
 found={}; names=set(BC_PINS)
 # Existing known Lil Baker cache is first choice. Search only private GPOS/tool dirs.
 for base in roots():
  if not base.is_dir():continue
  stack=[(base,0)];scanned=0
  while stack and len(found)<3 and scanned<10000:
   folder,depth=stack.pop()
   try:children=list(folder.iterdir())
   except (PermissionError,OSError):continue
   scanned+=len(children)
   for item in children:
    if item.is_symlink():continue
    if item.is_file() and item.name in names and item.name not in found:
     if digest(item)==BC_PINS[item.name]:found[item.name]=item
    elif item.is_dir() and depth<6 and item.name not in ('node_modules','.git','build','cache'):
     stack.append((item,depth+1))
  if len(found)==3:break
 missing=sorted(names-set(found))
 if missing:raise Hold('LOCAL_LIL_BAKER_BC_JARS_NOT_FOUND_'+','.join(missing))
 return found

def locate_jar():
 candidates=[];home=Path.home()
 for root in [os.environ.get('ANDROID_HOME'),os.environ.get('ANDROID_SDK_ROOT'),
              str(home/'android-sdk'),str(home/'GPOS/AndroidSDK'),
              str(home/'GPOS/LilBaker_KeyGen'),str(home/'GPOS/Builder/android-sdk')]:
  if root:
   base=Path(root).expanduser()
   for api in ['android-35','android-34','android-33','android-28']:
    candidates.extend([base/'platforms'/api/'android.jar',base/'sdk/platforms'/api/'android.jar',base/api/'android.jar'])
   candidates.append(base/'android.jar')
 for candidate in candidates:
  if candidate.is_file() and not candidate.is_symlink() and candidate.stat().st_size>1000000:return candidate
 # Bounded established Lil Baker working directories, no full phone/storage scans.
 for base in roots()[:4]:
  if not base.is_dir():continue
  stack=[(base,0)];scanned=0
  while stack and scanned<7000:
   folder,depth=stack.pop()
   try:items=list(folder.iterdir())
   except (PermissionError,OSError):continue
   scanned+=len(items)
   for item in items:
    if item.is_symlink():continue
    if item.name=='android.jar' and item.is_file() and item.stat().st_size>1000000:
     return item
    if item.is_dir() and depth<5 and item.name not in ('.git','node_modules','runs'):
     stack.append((item,depth+1))
 raise Hold('ANDROID_PLATFORM_JAR_NOT_FOUND_IN_EXISTING_LIL_BAKER')

def tool_path():
 # Extend process-local PATH only; does not alter Termux config or packages.
 home=Path.home();pre=Path(os.environ.get('PREFIX','/nonexistent'))
 candidates=[home/'GPOS/LilBaker_KeyGen/bin',pre/'bin']
 for root in [os.environ.get('ANDROID_HOME'),os.environ.get('ANDROID_SDK_ROOT'),
              str(home/'android-sdk'),str(home/'GPOS/AndroidSDK'),
              str(home/'GPOS/Builder/android-sdk')]:
  if root:
   for ver in ['35.0.0','35.0.1','34.0.0','33.0.2']:
    candidates.append(Path(root)/'build-tools'/ver)
 os.environ['PATH']=os.pathsep.join(map(str,candidates))+os.pathsep+os.environ.get('PATH','')
 missing=[name for name in ('java','javac','keytool','aapt2','zipalign','apksigner') if not shutil.which(name)]
 if missing:raise Hold('EXISTING_LIL_BAKER_TOOL_MISSING_'+','.join(missing))

def main():
 os.umask(0o077)
 print('GPOS LIL BAKER / DONKEY: ONE DISPOSABLE ANDROID9 SIGNING TRIAL',flush=True)
 try:
  # Never write a test key or APK unless ALL prerequisites check out first.
  tool_path()
  platform=locate_jar()
  bc=bc_existing()
  with tempfile.TemporaryDirectory(prefix='gpos-lilbaker-oneshot-',dir=os.environ.get('TMPDIR') or None) as d:
   root=Path(d);root.chmod(0o700)
   for name,item in EMBEDDED.items():
    target=root/name
    target.parent.mkdir(parents=True,exist_ok=True)
    data=gzip.decompress(base64.b85decode(item['body']))
    if hashlib.sha256(data).hexdigest()!=item['sha256']:
     raise Hold('EMBEDDED_SOURCE_HASH_MISMATCH_'+name.replace('/','_'))
    target.write_bytes(data);target.chmod(0o600)
   dep=root/'deps';dep.mkdir(mode=0o700)
   for name,source in bc.items():
    target=dep/name;shutil.copyfile(source,target);target.chmod(0o600)
    if digest(target)!=BC_PINS[name]:raise Hold('DEPENDENCY_PIN_MISMATCH_'+name)
   print('LIL_BAKER: ALL EXISTING INGREDIENTS VERIFIED. RUNNING ONCE.',flush=True)
   proc=subprocess.run([sys.executable,str(root/'__native_runner.py'),'--source-root',str(root),
                       '--android-jar',str(platform)],cwd=str(root))
   print('GPOS_ANDROID9_NATIVE_TRIAL_EXIT='+str(proc.returncode),flush=True)
   return proc.returncode
 except Hold as e:
  print(json.dumps({'verdict':'HOLD','reason':str(e),'key_created':False,
                    'android_signing_performed':False,'no_install':True}),flush=True)
  return 41
 except Exception as e:
  print(json.dumps({'verdict':'HOLD','reason':'UNEXPECTED_'+type(e).__name__,
                    'no_success_claimed':True,'no_install':True}),flush=True)
  return 41

if __name__=='__main__':sys.exit(main())
