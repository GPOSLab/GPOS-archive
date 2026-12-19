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

EMBEDDED = {'recovered_qualified/KeyCreator.java': {'sha256': '57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd', 'body': 'ABzY8000000{^{Qad+Fc5&z$x0@2%6DwY`8O|rGF+ovd6>czJFtR!8Qm-fLVBq63qjsR^dslWT~0FVShQn5R4dM}PdfOm(x!`<%=NNI3Mmy86-+Fz!L@GseBO)ps%(Tjtf9llPJOp+v9`WHza2b+Kj88M%Vc+bCiHX8Z=gg>Wr%?>)}1}u~Qr+|J6nE#J}!VBL`;1OT&fJ!z=;w$*YvU?G@`qm=xBIi-KjX;vJjLIbQfth5nobzRTr}-7r+M6ZAg2E?yMSY(5FE)~mvy5(z;xw0YnK8OP=$tgmWyh>Fl`H=RUmgL|r6s8v6fDRyE;s&bwmGBxE2FPitQXTgZ4RTXWB7y#0sirlFPV@XbLRMkozpl>)*Vxn2`!Uto8~x3eQGXw<SXromVpV4SRB%<W$0x)spBMocUlJC@HP8a62s8Wg2yx>K}3Zhpsoqn3p7T)>=5_}NhJ@6J?ET>Jd$P{KYH*2?Ec{+VR4XcQpv)z%RubyA2_qX9eBJXG~!frj0Kf)<}14Y?0Gd$v-S)t{7(#OB+Fkw5j-n}@3L=+iXXY+!gs_Zhnm_!bEcvT<BrJXctc#6YjLmMxZTlzZM_ytju?%{$iORBlco{U<VlR-$6f<p5YHJVhleE2qo@xeWyv*(*)=(eBDSQ_I9ujx*xJ*ZfTcL!>rG+XWiXT3Tu2Ob{9eD3*GQt)UT5dS$lB}sGC5AJSvH}9dD_$b^V#f8zosPo_!&zh8nAH`dA$$6(&6XP@Vk$@y#eVBd;QwzufyHnhr55mAzK(+wD7_GmvZIx$&cjesINp5zQ`|x64e_G@NtdY*Gc_A_V1>)w*nL<37ASqBCiwpCP9$`0xSvnl1o7r$sP2XF_~vE>0v$^_Q)<VUS&Mv$>Ya*>SHob@+@G4W0=e|wSog|(g=4eIl*l94Y1CEDkBiu*E9yf$s$Uw{ese2`S|V8fTURx=7FLY<U%IlW<b~ttOa-BHH0cA2!uOef{SHDKw40)AnB%{IQ!*vdj8wbv*VXOc>@9^akMc@W1-$mgn~dcu0jHNbvB#7p1$9MM^`L@JX8qyq$}8zg1>-Fo~K`pI<G*fpq9OdjXRDMcL_j3k=P!43Sl2O`Upq*w!mY8IAWnU43h)RHXuqz_!*F3MKf4&3N}es890U6GlG;m#9FFxaioq!8`LT?1F}CLd+@J^zCn)1FN&>Fm)G?JBwaq6778`ysj2BJE4oA+A;fi(h2^sgMW%SXb)^_gED}W^Ccpn~Q#R2CW6e_-YQ)DnLz_r_#HQ1CoZ;&MtO^1kn%dwz4p|D20-tG4$~4GIkTrw`!f3D}7Yz9AD(%n!L!R%(Qw>>s_V1iV!mH`jQRe-{#<*(>S_tn7TocOpcalM1#yzez+8EDRkN`f1(Bw{V150Cq%r?&EwwQH#eoZysLc-dATKN9i^!#LeIz4?uAVk`0!H+G+%OnOej?)9mq>)#M;NqKx8S2z+HJI;i$SVoDr0Q#GxVEhr--O8WcO!Z^a=E)c(^flF9<xP4hv9aiz9vM&1;~>pB;e@^>$)58v1=$n#ENTIgtR9Um7)O;MJ#jltm2|xh83W7B8psx!ktw*)uRI9nZ35)(KdUl9MvZyXE8{!vUV%Ya`;|ED=oDWwT#n3<hBC<jV;d<sx~DYU`2qj0UpgxkKYrzq&!AM1}dMSDTXPJ5rgQ|36Y|pW*M5ye;yCP)P4~N0w{oyP8m*y0FopNkj>fa$s9@q4hfB|lWcQP5Ui}MgXL$IB?NIGt`N`<EMG+`H5fBk2cfx4h6-XKY|PUrp%8{;D-Np1s16KLAgPYzRrme2oM-Z*R@%6RVf3>}V}CS5cz1HN=-PShk@Xz=0l|t1PebAlx;z+u{IWlII=b!k+cIW{XcmjcD~~$fsn~lz@jh^0U~%&0`O^;8_e=L(`L5m>&~1!pZhl+Y?}Q6c*`nM9m<eGbIuYi>!fR_e(0E8%RJiSVBac<)sQjoiQ#3PP(On^zh*67Q{*uWf*pf637@!Wdd)$21q@`2~bs2034;9qbZ1VJ4`n8<nP`-sN3HBsj(U3ZtRlW&o<1FmAu)e=#UR!#HO}fYh*az%kLJ3$Yq-(l_I0_Z0VeE)n`&Bh(rZHe3UGV*&x8jdFnlV)KrKt+QV_V|zBQxf&s5k**Oe2PP3g-47V9lpVSqy>&eAlW)^CijSuqawUlo-;ak)uuIPKg_VLgUM$Wen3)*FkY=-KA>BgQ_@ISkoB%%}jm>HT-fuJAFl7&SvM|7dujCn>80Inlv=i=t@En&aWT_;a6o-*ffY3m5|%~+lpVcj8+h_#?6XboW!%ZbF)>Gg(KxzIj390o-Kk!$?0<5jR1;&mR|s3Mosj)CBu$Lwx9tx&G~#>zVaZpeH)8B#crvIw&>7BxNVr#S*9`wSi);8Kd?K#HFH2klL`6)VFSGA-EE<Yo};dQtAcUTNfPE!4jan9;PTiszUpECq&=TbX78rw?-j&SQH;kq<`_th!R3I&iG=410I#bdB&8fJLzZYZm(nSyyJ|!k<#E#x!dF4H*vR^JL^h0Oh?lk&^bH2*5D2&mHT%yDiN_gRL)3+5j|m`iMy``Qf+8_Wf=dt^#908E1BiVEJJo?jK(U4#*$o#`HF5Ob&XRn&f>#&(iWzovfj!g!d*$FYeiLIGll}mU{Oi67WIe!~05`6=T!Afn&0tp8bk3LKXo>YA81*4sS|95Gtjshnfqj)Pz!^EHy5Z7Fy_n2E4JilY{R9j@+%P#*nzKDw92iuK%|nRz5nnLL*N#J|WhozehXg=0*ZI^8pu-m%ug$Tyg;HD_Rjp4n7Hpx8;W{X(o5Ep$gka}!bsXmININK2L9~rRo`x8Mb#Y&|YKx95Hen&IUG4QyG6Xw9bBY17AWj!d`g0IBq**x8zlHyH{@ZvyIXZH6Qb0XL^HB50Ki-{SSC>Y$NghO}_|fE)X5Zb_*w%ahPkok&((pFUsd#h*+WT)y<4Ov^2Q<d`3Jf5`lpTe}=IrVe;Kwevm7tyV`fV#{tIn*z;?^$zdo`d8)`ll)=cs_WrWo72Ry|pK{*a~GyE$F8-JOr9+?;uT5BeVgOB-Ny!b{UC2$PtZ?wC0$O-<*<z)JgAv`(R{66;+~t7{di<KnyYtPHKzMo`+_N~(2%Ol)mAuejGS#h?MURQ?{QuWJZJ>wH}RZH<h|?nja>Y0N(>>RZnM?DHSoI@MvWdx~3cnpaZVeT3?1)kbI)^bZ^W6xFI~NSQjdI@9ct-PUc<%AM@OeCI@<(uj3sf@JzX?Uwe4ot)h39AsI3J8TTr^Ny2k$`@6l;b4`|%tH`1Fp@O6g3dYeSy~L#H)bYy_Tq|L7})xQmx`Y?p^EDj_^|j6rNx^`&(1V2je}=JOB)|}^No;f?Sq~GuBo?AVB>JChlk|(=$Je<fA>bC(XmA?z=n4idZk3~r{nX1c6gU7Qw2J{VI;JTQCxabXV*rw;+fZ*oF3w-wRU&#g27DvwzrFVJUN`y3{zeBAp+8=K9s>mPx;*2+y7f>CAE}l%%7c3En-_PN|6imzb3zBW-~#>DvD_F2HG?O)YZU@prcfPrG{2&SE!2MU5e0l!Kwk7n)fEuQoNF@j)^t49Tljx^0wP(UJEa$cVM(=M9}N88E=R6Hl%M++RlI1K`i@(5Hs!5<oXn$Ix4#NV@{qLnyjBiqt+}PeE9eU*Kuo+h3cp*PK$#9s1+e}mnR5<#R3A)RdsIya<=j)pNy{(9@@kp@?NP9gTxns1{7FHx*->A#nk~VX}wSPjesJTrr_#}1=z@K`6g;=CG{^nW%MFqnuNKXp`D~Y<ZW&DqE68~p1JtYs(5v_rump_4FJN*Mc53wAcTJD8U(A&-m&#|rhqaYz*GlMfG-$<bd)Qa85<@km;zL}KnIfyf+%RZJSPI36Ub+mEcEZv;x3D!`?R@D`LMmIt+mzPqEEXNu^O7nsa2QMjF}!{>Fm{IjpBmX7L00e10Y<<Y|x;cJY%TMCs3;l88Qcb0%TZF(0TpTq3pj`P>Hz>_u3JrT774&qUB>QO0;mPg?0;CMgiN3nDUlM3)r+TAURt{cRED-uC!K(`<!SO-m-SszMTut7{o8{j_|m7g~?uUTaMU@XiXRiRXGPPUoY?6svi$hdwpNeE^B%SlS#<JTC&n&7I}KbZVFUrKlh$LwO+wKq0$gG?s7)HH&WF-8A$m6w!t)}H1Od)2)lO8Hz2(~kM?hR14HRAWOTDw^qV*HkeEy~9k2A0+nxUa0wyZ8O)dZc'}, 'recovered_original/DonkeyEncryptedBackup.java': {'sha256': '349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc', 'body': 'ABzY8000000{_)m|8v?l6#t#S;w?XHrUi%O+TLzic4xp%SQ}u0Ztd-QoMH>mY9v>Zldv}b`<^U=zhFw%+wC^rC4lwxzJByRl425kAPWkCSh<T>DE9+hugC`~BXV=rXs}f*q=rApEpa&$Zg;I|H<{0=JgXfW$*^uHSQ4qIb|;$fkjSuSf2*>jqCp~=Ub`2RQ%Ryp_S?S?Xsnswd&IA(QW!&@EvV9aWKv!98qJGUStQXcay==@y6n!q8_0F6h1+BCvJ%vG4An}iU(xkT5@;dU^-?OPfqT)r8WTxYR8u*@7hez^cYRcOKxk{)$~BIkJZZoa=#Pf4{CDu$>q0Dr7J401m<tI6f{0PB+lqy>O?j$|hH!%jNMZy4*Mwo-UDRR}4aFTunkXZ(2DH<YlwgeCDTt|D5stb*i9`kzVxpIDLzj$)KseC*IAQ_Q5Hdw>A{rWfqdQa%Zw9a+nz}F?O@YMd;w>65{^8d!2~3#*f1x{^2F5=vpf5#yBkm!IBSAtJ20WxO#ee95P02!%c*%m}O}*h451s#*FiArb5KNcoWrP80dar>g<0gqPqHx`giBfk$hHaBDYjpgoH#s>q{^Oc3A%Mv_TTyP5F%BA`rd;TeD8i`39aqOeL=n|+BQO_?$B8Z&MBIT$bm`?L(Owi4qgVsxTp2NqX<5O~J?{tb{7L)t`HMD!DAhIYzUsd`ZC_q_z4qkN!=W@vFVRa(3JXY@#{iRy9^pG!Vx;IOQQ&!f7hX!LmY_&vUE_kADx!cQx74-e&pmB{O2MW~Wj5Ku6iNzrm~BnDsggo);4(ap#6lSr$BjAT1Y?VE2J{8T*5Yqq*R`no)Bt>9$!-x8^)gNqKEXqyB&ak77=YD(gMH`s_i*K140>=5M;GJK1ed_ck-MPUG$rL!`;Pl&GV><A!Jv7zUoXZEzxvmc!DxtTPYy`hip&O6|Js}4lnKsx(do=Ooz8)o6YuqO)_phi&6JZD2c(CiVb9OSPY;MAU}jVAV%8l@t^D@~CZxiTb>_-@I~%|D2E(cUwh%+-^cf<^d>ooT7|zDtWHP?I_9p(Ucj;Xl1qbI{`d;6^-Wp6x??#j_aOpjT6a0IIe}%+8E#~daf+^FQ!ADUNIobDZ9~gfK)X8ZJ41eK!B7-HnrDMc%yp%-IW~ylO=%o~Q3ih#A26pqXIXD#~aDEOv!B+73bJhMPGL-1xaLJ}kQ?2+<b>*q?7&yIy0rs&4i9ESTu*vDI)6UTwu9Dbr5Vpmv-7EGdb&s;OW1d?Qu@EbjXU5shRhD-1Y;tb;&v|M;eUlgL{aIDkwy1(|p`ZonBF}@gA9hl4#3}f0g<Ot(&Nd6<)tAOoPntUpW*zn%@;#D^>>#igQ>O^nrYp=Y$=U9g-0t9F<`4S=Z`j-^u8W-EqyTTGUsH@WH;pNMH{jaYX+L{3rNO1&Y#1&vJ0E8^9BjlG3wnn|MDpLQXA3Hc(sEsZxOwc(2?G0Zp8Ym$dBAb?p?&8Fne7;x)bUV^Nf<J|DB{XIcDBnn(@v(qANH=_ji<A#QQvQEikokS9Q3^fM)Og#wUY+(m?_o$m{V+(EsM8iy)Q{@z>Y-f*rHdYvJ6^b!=D}xr(}T%$mWOQrD<i=7ErGSnK~&i6Kgc@cU42#$osOo$y#Z;vh@x`yv}@YL8q13NWYepHxH<&S}rLoX{xWo9?vUg?dIH_vnZ;um@SA-WfH<6kvwxIA9}DX5>=sEw2{JRkJ_S~!T+NKQ!Ld=J~ZtA8bV5Vk&?Fi^=>3?{&_-rWCJhqSIMISd+ijuB)CECk7W*jTG)3O0)MQUpQ>u=b|eMm`{-|9ikzbXPjds+15=6rsuYkF->i|*94Ti(ok{_5os>A?>|fx<oR|Q+9w}4R9iBZl?d(egwPSom76{sc@#1c*VBMHBt=~x}6v2cWI&)4jh&<25n(!@j?&tHeAj58*9&S`Y)(~I?o!^u$1ze{5j|r}()OO2m7@Kt{+c@&g`F8J*8?u5`95}$Wk3rQNE@>bZ95+&-IaFb>smu@KS?er9Y@3$~>u%rg*_Qm5dA#rcA9y@J#qSV!ty7hiUR>s_`YzVq*9*31h3%cewtb$Y2ZieU`aOT8oK<=%ob&gP+23uJ$huk>Jeyl3JWjY(Fg(<8_12I72VGZAr?&zFui?>*s^gqTs|UgDNa+l?eVf<3?zsFF2RbxFG(?mrjYsWtFF|k@Dph(9XKsu3l3ji1*+R*i%udX$BCUPxCMCZXO>g5e&dJ|8aiyuXc3X7|PM^Q{VzbM@SiRXTcRQ>1H>Q`DD-zfnxT9umJHUx1GEJ>U$GF}!+I${}kcLI(+6VXa!Z*EN9A~$0P7Nv_8h-&o`gPCF7XSb'}, 'GposKeygenEncryptedSignerPort.java': {'sha256': 'b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24', 'body': 'ABzY8000000{^X9?{nHX6aJpRLgmB7^uQr`)AX*nwnM;8nWn%1xwO;EFp3eNH%9g=$w_H1|NFZu{|1}1xnnv_u%*@R>e*)>DFJnF>4Fj0U)hVmSN1Jiujnn49=$o;+vBUimzw;S-ceg{-#%Mwb{5X(OrCDN>ny3PdgsDB#kAe=XIv~CDSg>?HTOmJ(6OdsM&+y%eOKEf=iFoVJNU2a-31r7gP?pFGhj&dvf@>;{2*XrrwyvL<Ts%PYrf)N(VrocE3OpGQBRpvoD*v9*<+@QPZe`R$@SVkXM#!UjpOgmSC^G|YmBs|q-$03;=*^S$6&h;o<H9s&&m04FeV?^8f=s18{&NGjVHbSIX;?6%3;BS3+|CK#0erNpqk%s50)or*+v`V!R4sqGza~Q&!p4tcYEFT#5pCx*Ca?ICE6#hWK^>TVPB0`z9gYyB#{0rGzcMpNM%fp7@a8?z!zLl&v^O4`FsfD0aHXT8Q7pM*ylp98G746+h7s45)E{H0mdBR%5|XG><q9U2B$=_|AkyKWlRk2A-sJB4zN4!hss+g_JZ)n<1V2drwXlsQQ|VG`JB5D0U5t<H;-PN*rd<yATNq9gn~h&J^X-C1(FMmcKIESUcrBoQx79UYc-g|=j+-lND-N_*hMn@&>0^d5d;n4irm8<YbH!OYDz=p!h|S;DvBQb^#vn+=c++g{){zSC#_b41XQVeU(TA4Sk2tbG+N@qgbpC^Fq3|og2+|P5HM7($qdruLPFOz>A+x!^5f-r0`7VY#_?$9CrfY?{wXFD*ZdB)CCNDMWg2;d^am3{iJ}6AeS^0YlL;}PnS;GJ-*dCst_J~-b6_ag)&&#kCXOM^Ob!t`-}eZ760adUI-L%wCm-9NrcVD)=VCB)$ZK-gIywe#&5vKn;n8oWh3Pw&vg+jf!(Q2PcRrsbfHF`T2ybm6&%hSwWrN)KzQ+I+X)5cGd+FaRl9p~92!8mSScc(juEy)tjSm??R<qDpo&5cGIx_iKsbTV#JWJ+wlZRI1MaGPFfADT_aWS}>UiA7O#`P_OxzDT2;D{|kk4pUdsL6WKs0o({c2BCf%c>3ItRn8!S^)xy2P9>(BiS4nVrJLsr>Wh81M-e?gozKYpaOC;p=y>)vUI0_HhQ0OB%}cN0(t3%5mSU5jOQ))1neC^)5VAzWab+dGu3CR9BT$i3hPKgw?eL1Vi79HI1I{+0geArLile?r2;0S>@JutYbB57IZMYJ_{J)+k*D5QX3=^MYzg49LAIbPX4P$oRcdv`_0p=Hj|P{+X$`?gc8?rP-aDf)4BZCR6ETqAv@#ex6bk1V257s!(9p9~Sw8H+Ro@v+M^3x@STX(b3;AJt&L^jHIdT3a;8WLSYCGO?{z3Kh<r)Ul*)XR3jD2=e%@%1zaGO(4v0RF8Kmo!6_(P?L#pT+bhw3nbX>Njs<ZWZj%(p!z7U0_-<md&$sqpX(Id1)a^3R}?bUi53Z>$tC_{oH;Ngsx_DL(DX$-C)qHmurZE}%eK<wR-w;v@B-{8nt%6G5o0EyZh(oZ(<Jshoc)Rx}9cjmL0t=!US^Pa2sSAFWKR+xL<NQO@fd!N-8XOhMe3R`bLp0`_$UP=}?h`t|lS!&DZ|+^`9p*-n5t#rKG2=$Wy4fqe$8!j(qi%rqsTGmv+KzJp$X5Xtdo%1mG@!$%8?5+8lZKW~!5Yx4Rv+5b!IZ?ao1V6}ukK8&J{gfUchupZ3KB9UOqncRpFKk+Px&5P&k|JB+r85rj_U9mXgVP}+38pnod3z3`3D2eTdU3yXx#miTfQ85tHf-u*_ePvA4O>AzoHLZOND*ht#U&=S_Uk$7$?m)!PQtC_tbd!R6BsR%(D217q>phXw^fuWp@4BhLM#O$~(%R}=F{kIXB(yxF6Kf0yMkp6-K@DOUJyq31L)7sAb394EflCV}&C#P#sqBn35HN^M<n!46jX54|JT$6jHoSG!;nAbY^;vSLv7xs>AF(3Efvq$?ycAyie7C$5w*pQpCM$(KGpn0a*l^r%m(Z4Kc)ij5LYv=O&EK2X-;Wx{t%q7^+kcizTQ=W%%j+<G4%4r{pBz8bp5X9D)CsUJrpq>q2TNs+7lhB4(0H=njHmP*Pyj)BFlCZ`13T54vdm&+5L@cz@^1=<te;O$den-+M?yjGK-Xh8+{#BOgi54F9<s<WBJ?~Yocwd6xk0%LJlbVrN=qgR-!w2)FuwB)^p7YQS21@SRDz?G47?@bszPjlDhpYqaIP%dLMop{Y5MtH{?k||t59ikl0sR)2sM`j=5`F@+7z5j+%eA&@RWqBX0FHmJm#;e*BO~@jmYka>=9F;hxv7VNCCibb8K>YkFH$sz0t?J)NbZjL6qnCc4HR{t`_DL8F^zGZd}}J;%$qUXyhzD5r<tP*6?aAc10yv+Xi87qe>13MZ(yGZ<hAlro@l&ltl%=H@dd7l6CUoHIi(XH@mnu=Gk5Q7ydny9jcfWU4z=A!C+D^N$!vEO{{)9aH5<z)4p>R*Qz2If&sd+N$yZjpdyJ1gTUi>0j6VQ5zSW{`ZuGVXo%tQ0{v7s_>$WMn;H<clZ$9;*Tqk@mAUj+k=C$k^1c~;pfi?8v#e&2d`>HZGdbFz)f5<Z2A@Yl-oC!KuSPvMlUM1w2jXI*CsrnASn^w0S4pC&V#PR|=xVe#cedNbhAUAWvh4o;F=2^bWF?cXo7bDwi7V5fiP5xzOKoO#x5Gq2dZiXpUMkV>=58P(z|#5odfzZnkkN^*%Bg8Q&c;$2ngVoFmEYU)s|p;I9mh^kI^-X{Aupdss%^OlSHNe)^+QqJ)X{~lj*Jd`X<eJ9oOcHDbyBYqE}IOt!^q1gHj0lxiU%|a3|PXb=dGBMLrv^KbhfbldGz4$8U%{@?dUrG<v-WurCykKjPnXlUci&`PLK;1<lam2wm9(wvhpf|UeWWhxs$W~P}`<~co1~*hp6eW*Y7*sX|L<_C%wt%>99Q>Piy2?62}SM<}wI&cbgI(f&&3GhfNZ~OO_kud%)d54Z_c;114w?&E^tAFID!(pZL#EMp8z1ZDp}BDNABI8}+*9&h-7@qFXD^2`FN19Uqod<HO$n0m$X0!)G1<00'}, 'GPOS_GPOSKEY1_JvmBridgeFixture.java': {'sha256': '4bc3f9b7a470f683d412823f87cde04fbc9e2d8f60474ecdab0da936cfd656a3', 'body': 'ABzY8000000{@Lv-*ehH5Ps*c*zi)53u=;?>%(PuaKKH{P+($unM|+42zxPVWXY9eQeT_@{Z=**^6MsgFvi;b_S@ZWx8TVw&kz!wv#ijT-C~vVTQri-Pg*UJ7uq=Z&R3i%q1i%6WFP5aPhP&8aJPKrDt26@+@#|I)wpm%tH*{GlhO!RvCn8NaT<sWt$S=!Iw4tT46p197ek$JiA4MT{(cMg;cPOFVW1V|1VcX8hC6Mlzra??Ezyd95yqnkrsr4V>+m|fflI8;P}P2y(ajN{TA|bhGLJUUXhCTQi9zlVxPtMWLIVWPV60>Xcf_BJgt8)~nsO=8bZuD_QeX<HuvB3_m+0XfdivZ{^xa_MnVqa%ATO<h6eUs^;ean3eI#TjROY$7Zx!WSiUbxyaS4g!*4C_N8|t%9tNhf6G{cYLrz;J@uNKf*`&q{w{j9V|A?HE`u``7I^&4=L*$%j+(RUW2p9$8TT6_B=77%zNCQ)T>341*_T04NkJGh_>GA=`tl{qT6g$UY~B1qgR!$am^@JC61(st)$8_8?Qn?SFAWqMHu{(AUr$H>#!s};$F9c=Ida_hkF->|uft9-60^Py0;^<`&^;Lls=7e=gn-yidTk$JM@hH6Q|nE1~0pzZt8jc-QN^Jsd}?^27p$A`xsx})*58%O=CXu8*CPWQ>NmUr+RZBC<F7Ow!FhW*Pglec4%()(V<+OP?loGZ%pv<^UeAno=*l~O*~JL=J|M<rXE?Ev|`u?34%VyePn+Mot)GR$bUVv#A*fuG0r!KOk7JIU>k+=@V#t|%Qvqk=PoR?8KVp6W3s9e4faBB&#_erZ1eX;e^8XV73B)chH4Se}t1F+4he=WB{lDZ^<r8%5VoaO29-7&C%oqz>gI$z<~7ba>I9g~N+5?zQ2MCJ>i`+qZl7qpRsGJ`a!o{P2L0pmAa$5)xs&<aG50ym~2YWipFKe@DadB$_oT4R#B4-)s~4w9$UT>SpgXqUb=gfc;jN!E0p<=9R+^96sT=>$+|JyMGSf{g2&)HlCT@x0>gD>py$iIcUiS000'}, '__native_runner.py': {'sha256': '30f16766a40682ed162feb34c857cbbfc467b40cb0cec6398aa2d55c9cf451d7', 'body': 'ABzY8000000{^XA`*YgJmj0c;qQ}`<K?36aoMEOg#tst)D2%g{O?*{)w2ZDn;!1+pcXs~w{Z4mF2!j*P*18f~>c=_Vr@!-Tz4@uUjl#0!`DO0!*ybr-27Wzvc6N3(o8GW8y9oRT{=}|LD+tXv2%mavIvFv?i#9=IS}V?I;D^!YDl7fU0@w9y&s?#A?}UNpu)*vD+ttduI*WM}>$%)~G`L{rqs!@h#BOg!JvIs0CJdad9eaUao__Or$Rh9F_xyVX&e6}z#|W&7GtZA=bG0&Qq-gee{4EF{e$L_f%8TD`Ejc=+$3E~UCp0}GYHy=BaGqGm@4YAv1r?nwmR<zH4&QM6^5fML``6Z7d9KHu+{&~{fsdx88TvemSh)2g76mJgwr^g%WUl$Z*~W|_tiy?z={qcX^5Z3sJ)4%#)@IB@NJMAjIJb>>#DdVf_k766dWv~z<M}>!gb+b^8``|cFr8hF|EScN6?)D+7i3p~ossML)>}EHMG&kaJvZO_Of1uM!Awk-a@_E6?ZpvVuu1-C+OZ<DUt=O_d&%twoX_ZS!|fO=l8a$+$T`bPp~eS2Ah`}4A*ezx2eI10j)&YaQu&o3{b9%nHu^u!otYh!NTDnNHuCN8X#?u#rv0$psNq+@7--ycKkdK4dU-et!Z;ZN$r%X-jo)|cb0M=!?=jwnTn)nUMrF&!9(JXw-l?EDET*jw-s5rWHuhF&D=9?I4TCi^40lU}4TE{>4VHn!@q<{PDas{H;r+%8Bc8l3&1kvutmO5dQQ#-fK_uyJ%$SBGL}z$ShJ-1dXi2L|-?kPuWCNE;OU&0B*IT9I|Lw`w+#5ENI5Y1}(jtHXIzZ<xfJb1f?Ufy;#Jx=%>Fi?4CesDmZXCcESXl`T(Q~u$<c9UxpE-sf?G;C_^_bRdyDsmvE8Plynofha>W<TDnpV5nuGYFOtJ`&3t#+;3acrk$wwldGt75lJ*TS!=<7ma_>|OyPVq9-@old)L@pipqnjN#<?zYT&r(SKFyxHkATAi9xckPZ<X}eC-Hl3Q=?sU=I<W`$IcEb3_a3pS4quH$4wR*eew5nFK+vU95taMtAS+}fivsJfSt!AxOv%3|i>Q-9SE^k*jHrnFVu2pNK+<pvfV%M<jy4$tdW}{tkTb;VosMb2Qy4z{n4zDyIye_Xf9k*3!v>V)ZOsnFU-FnM*A$y1+VRuSJh`w!_AZs>V$8DG$Ua5l@ueEA*NV49pRO+2pwP96>kyERfR-;pII#$iC+HH<?IM3;4l}*rZ*mk?qu5*%4wN~#myEqEFWtwKguHf*kTC-ZOa-2!G<=C#>tXkZ3tY*XMG`ijA>pxIiqF-xw+)5YFtAbe9!i&jq^6h5DwH;u<?V6Qpt>!je(CsuDIDDt;@Gg$8(zLsD9Dn6zgW-q4)d-N+>|m|m0|+_*w}$l(;UsirMWwlh2raHL_J&RPw<7Fh0GCB}6PDFmb8=lA_+{6F^GZw4;g5kMHfDnx(kXH7rJK)_#rx4>JS?HBRIAilB`9L)W;C3S7C&iX(qKM(KmIg&Y2rE7d^<ZaH)pTlu-Hu;Z1ST=n{UW=kqO5Sxw2f&;Vx{AnJ1&9I+oy|%$Sa@TC<fehz{Wf$y~|NdH_e7*FsAxFf(GVoJ~J&5Hf4)!r3wpZYsYr*Op`Un5)B1IC-dhy;UeOOVbMbNrJU5?N1)FCC`vU1$=ZY`J?0ABeK9^#Ht;>hO^Auf$w;<ts=7nhbw}fi|8O`Y3H5|LWGD*iHPx%nCI_;2cCyD-xb;0B144KpCAyylk$>A@X%j`+k`>LqwOk&r1qv+N63)>f_NkUSP&w3Bmoe~JFLyz2wxIx<IOe}l;HjOWAaE0@xPF)KEqbT1d^XF#X$>aKlNE<zpXbET}83O!?4G82ynnZrkDXfd=2-%MmWOlWspWNC2|+S7e#Ofo6y^l-G{(vQHV57$V*#Hr`N{iV0?W$9~l~ZC&55Frd@ui+!YGCZ>~8`5%EaAP{^Lek9X8R*in}8c=Bm*J-#q*##fWUg1FyKMt{sk!^P<0`m-?@4o5RQY6qB+4CMKeD2z?W-IaI0jPptOWy%=KfB{kGO6LZ>Cuq^><uze^i%k5r=>f)osL`W|L#@#Ryf3`ry)PO!50P*cS#T?`O0TYeTYB~~uh>8lw2$MPoAKnzz~)HJr*q@?iw}knH;Gw|JQS-Unc0HwMFyQ}K1*^ixtLEOy4m$$fl&OT@%vz|9Z-<MpvjIG9?XUBpNt^&>Fs<tGUn6iLd_&8g?zQw4w4l`3Oe+C9py7S-;j<74rR=EE|ATB%>onz6wwwvtyiA^pqhn+DiA;thQ$NBL0;i-u_VI5+`vvg4i>}rd$eK^5~TZ`(3?E$SGfJ+>)iG6*(*7h1@9BvKI%_JkU5d_`S{{$lx&hVwcm<@J=qfpdKbx#v4KazCf5XzJfycm))w!rWYUt+J4r?eD;=-n2@6G51B5_l;plc;xrHzYka+aj7kEmTFfT;1b<g9xmO$_Q^y5gwE?(-t0oEnBo}DUL7FvhCgbm9V%9;XuDRLf&;88yvO8MGbos+jVaFSQt*9v!g%wnl@(hxoQC28Ts`kx_ILIoX%J3sJnHkv&VEfaP&Wi1hPR8H1eZzhi-Mk%t>qZ)^!o<lqHvq@#JCkSDbf5`foqs7Um%im+Mcf?tNVL$fS(PyxtmDgSrAv8MVE1{_Ti$TssL=Q#jYWxI>t^=t9AR?xa1MoIA5XcM`?0@9T=#Sxb^88=(>E!xzkyV0LrILwH(CIpYit9jezG>uJ;a;$?zP63sQb&d>zz#Rp`yI=7{aXkNmRD<gr+xL49UzSJ+$SUCly1R`sW{NEc^D%PvMFkj&K-v$GBCBXH*D-vJQ&NweRg|(Jsyf`Nt%%FNiZ4XARn8Ez!BEUL>NKk3NL;VgfT;UXS9VLkNPk<r0M2rl@GQ2Z{E7_kFU{NX}7*c@80CUI`0a2$gsiN&HF(Kp&gziOHAqEfBuVEatEc$N~znsqiJvd0}_-QJMbD7d|+NJfh-g@MBaHcH{=eD;b^`XUyg@^1zg8yHk~ivw5cXEIKLhpdLZPQDXD(HDomn!M^J%({k~S!4wxj~9}k1!0x`gJGCE)>$0<I61@+x=r=Ou(y#tt`H#W~}J*|jXR9^+(QY}|YBjIjWtF;-!V~5%o$OQtr`?J;fODiU13sfN?8!ipX_hms&c(5>3NOLHNbe(+(A)+;0+zzf&H@=U6vNYlQQdg(F;0=5;_IA)fDp7qW0D48FM3}xby%n=KYz~4(%Kiz+gUM%634?Jo32UYuOQ?#HlkgFDxinfuEE9PV=^4Bb%rO<pB+z;cV1A*xRwUJt<+pt?ZfE*lwAA-jASsXN3r_VBGkm)6Lg-)+KILh1-eX^*)UM=+azZH$+Da+c5&(yQNTdP6VmJwfz0shOWM5dnw6k!~soTqS;N&YoJ26s19F&!Dk_U|`YwBJ5IqA{Y4-|`GD(^p=YuSAjD2O~*+Y{YHeR7D3MByDQp$PB!<{h<Lc3FF??Fo54Bpvm?B-CD0+BtSj$FpBksd<^sYa+0hC%+;vyUPeb<a}R}&|WJgjsnlOi%WP4wAmZ2m=PaZ9IdEiTzo5qc$Ya^fpp#6P?0&Wr4?XR{FNbzK(8wJBDUWEs7~f&T)E!<!2*-D;Fyc2D-++}y;dZwWmYOont_uxg$s$e8445k4`s7pod!4kywDOjg@42HmEaNJ4%GT|q?^#!BAz}zCyRjnBvCS223!w3PhYqiP!-1Xhjg=UC$n@R%9JNLBJBQZG%?cZNMeKMqv2>gTNo;o&d6I35?;HXp{(DB!FH3c7K$nPv?-m6c$TjaZS<ug?~MnE4Tn?J)r0nYBgxEzr0r<!qsgby^>j8mvFewQrXU6l;-M%;@kEhMUFBp5VwGf3)mBu*RwC<|7+M%8I#0Nf69ZMxe(*k^&IW&qOEFsuE1Vvh;Z=NI1<OpS*3y-zdy7&OoA+Etk9JzyU!hFjvqL9LkS17a#pGCv5>&ucG1+l;J6PJ?5w_9zEH9)M5RQ>^MX^Ed;6LFG+HFxPp}-fIna#(aM8LBcATxYFy}o!EB=V|BT{S3!EiRFid6GVm@|mO{MB5^Zm{oA!a}h8qp{r}EkE&IFT(7jFu`;Zdr>be%FTY_FMbwcO`2Dl0UOC$b>1QHHKl|<1+%L&=hT(qHQ!z;YY#GO!Ub!4$cWWqWl5gN3%W&jn<S0oFa+X7sU_an!`e$JLPE~i`;rT3yX?kiQL-Mv~)uZ+aGVK0YMX%`9(#3Q_Ra#0t&VJ3YU+9{Tve9(T+VgLmhfm4YYMni~*bI^OKI<(L6&%ls;&QsiOhyBQeASnCv+A-Y$rnV`nU$Cmh@ey5mF^iW%}DOWHCGWQ7Qd7eQT~dIMkAO$ONr7W+xh|ojym4t6%cwjp-id*rct4Slq%4Q$qc-e60TY?c|z-0D`uj}6RL!Ho=;LOsS^O@nsCM?DZ}HwV`WMgp0%%o!E8}85I`D}>B2a_9bYdpTUSUiEYl&(_m6hzY}YUvn(E(g^{$|N*7HT2QFW%Tou#-t1MEn<4mk;3Kg+@p>CUNv$5k&%gRhK>@eOc7iIv#g_&X*by|)*eVid=$;Shv#KoE~KRcUk=;3|o_tjJZ>jmDwd%m78by?~Q_fmAEG^o!)!$bdyn&z$2MHd56m0G^j<oJrw<+)xh&%!T%)N@4m>@lrgj=#oKd3)YiyEnFdcf39h%wy4ScUV!X0`jQnEvo`{lq+u`0T11CJd`pvxe9W}z4n{a&7}!95{vdXhk?Vo}eP8=B>yMOlOAnDo?nOS9;-?L~k~aG=yn#17scaY}QXq0zn(|w+nOqenllt^Dkwhq8Ryav$S1qa2KqO6@M5L_6NI=E9cC{CKPZF#Dt>G_P3}__+_?JMIl)#To#q<)n^%$AA%H$_gV|u%o-7a3ETFJSnvlK2iRV%`SNK*GMIQ_7OBE>?c6iYW4|3|zE^ZR(B<E8Q<37v;l5XtibK>fHxMWZMY;IW;1O;t?pLd4hmt?g<D`N1cmgN&1Hse*`JCY(EGU-Klcn^gI4Wb>}}wLs-62?)gj1jiW;_3v`1|A<5Vha9pg304es-qnSdk+qtx@u^1l5TEM8+YG0Z%kli<=sUJK^KlY80j6EDg%nB&R~anI7>-1rP4iv!9~O519#>enV9$D2KkxuC!B?58*j#Vu_0U)eq^qw}^#ArYm!x14PNJ%!qT=Gw7)89OeUk-S!0vDxRD)l`dC7oP(a}BM4OSjq6CYQzRav*6j1{-hl7vpY_jf7JYUR(y^!q2n-rh;gN|+`!WlLKOKF&sS0O4pn_9#PTvbB<FF{zX9%LAsjIw%kP|Cj|O@4FZ6!*~3i(gd}#%$@E}{Yp{o7YX?9qv2vaoro*szpV$!_ize|p$Y(CTovvTV+(aYu%V(3`X@=o@$6XZX_P-=(@BXEEt&WUc78a$7^Okte6$#hCs^&NoX<w4hv}zuHPOt$Y+UR7oP0^AiasI_`<YFqY&=2Uc71({dd7wt@;eM;pTHZNt%cx7>rsYzJa<<!5|!0@%0Lx>j`~q^{gf}4=b`oF-=cgs>|pCdT2!r<9jB%y89aT^X#}AGk-$B~^kF7=3fvU6`w(zhn?~|gq3ZZcR;t$+oTx9-@-1?_hkPZdwA%&s<w_Xwu%CQ-rw_vWEke_HCff53kL=JBpStul`L$(QNtVTtQXK3nzI$tmyee>$Pj*yR6=_+Xy6HHEso3SAO7d7sbW=!9;$K^j?4kIiW64*WzBWp}zDtX$>U&QGh<AzEMk@3JUdhd#xcHOQXX@IIWv<-BHytb=2mt_-Fkjh=SQhcPpcsLA)K}cZAL19O3y?Tl=oZ01p1x+(DG7@52e%2L0!~wPxhv!N=5&8?_?_#`;|ps+G<)|@D0;#!^lR!f2rfQr65olCm!R)oUS4(93W!QcQG*Xazt$s*i^)(DKQN-LO<(jF_R2)k19;Mj{#7`#DvfIPuBDR8LD+^tF2XS2Bn*R~Y#7Qjs4rTcqL{CNi#RWVUda6~wBF$Gn=JqU'}}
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
