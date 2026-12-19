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

EMBEDDED = {'recovered_qualified/KeyCreator.java': {'sha256': '57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd', 'body': 'ABzY8000000{^{Qad+Fc5&z$x0@2%6DwY`8O|rGF+ovd6>czJFtR!8Qm-fLVBq63qjsR^dslWT~0FVShQn5R4dM}PdfOm(x!`<%=NNI3Mmy86-+Fz!L@GseBO)ps%(Tjtf9llPJOp+v9`WHza2b+Kj88M%Vc+bCiHX8Z=gg>Wr%?>)}1}u~Qr+|J6nE#J}!VBL`;1OT&fJ!z=;w$*YvU?G@`qm=xBIi-KjX;vJjLIbQfth5nobzRTr}-7r+M6ZAg2E?yMSY(5FE)~mvy5(z;xw0YnK8OP=$tgmWyh>Fl`H=RUmgL|r6s8v6fDRyE;s&bwmGBxE2FPitQXTgZ4RTXWB7y#0sirlFPV@XbLRMkozpl>)*Vxn2`!Uto8~x3eQGXw<SXromVpV4SRB%<W$0x)spBMocUlJC@HP8a62s8Wg2yx>K}3Zhpsoqn3p7T)>=5_}NhJ@6J?ET>Jd$P{KYH*2?Ec{+VR4XcQpv)z%RubyA2_qX9eBJXG~!frj0Kf)<}14Y?0Gd$v-S)t{7(#OB+Fkw5j-n}@3L=+iXXY+!gs_Zhnm_!bEcvT<BrJXctc#6YjLmMxZTlzZM_ytju?%{$iORBlco{U<VlR-$6f<p5YHJVhleE2qo@xeWyv*(*)=(eBDSQ_I9ujx*xJ*ZfTcL!>rG+XWiXT3Tu2Ob{9eD3*GQt)UT5dS$lB}sGC5AJSvH}9dD_$b^V#f8zosPo_!&zh8nAH`dA$$6(&6XP@Vk$@y#eVBd;QwzufyHnhr55mAzK(+wD7_GmvZIx$&cjesINp5zQ`|x64e_G@NtdY*Gc_A_V1>)w*nL<37ASqBCiwpCP9$`0xSvnl1o7r$sP2XF_~vE>0v$^_Q)<VUS&Mv$>Ya*>SHob@+@G4W0=e|wSog|(g=4eIl*l94Y1CEDkBiu*E9yf$s$Uw{ese2`S|V8fTURx=7FLY<U%IlW<b~ttOa-BHH0cA2!uOef{SHDKw40)AnB%{IQ!*vdj8wbv*VXOc>@9^akMc@W1-$mgn~dcu0jHNbvB#7p1$9MM^`L@JX8qyq$}8zg1>-Fo~K`pI<G*fpq9OdjXRDMcL_j3k=P!43Sl2O`Upq*w!mY8IAWnU43h)RHXuqz_!*F3MKf4&3N}es890U6GlG;m#9FFxaioq!8`LT?1F}CLd+@J^zCn)1FN&>Fm)G?JBwaq6778`ysj2BJE4oA+A;fi(h2^sgMW%SXb)^_gED}W^Ccpn~Q#R2CW6e_-YQ)DnLz_r_#HQ1CoZ;&MtO^1kn%dwz4p|D20-tG4$~4GIkTrw`!f3D}7Yz9AD(%n!L!R%(Qw>>s_V1iV!mH`jQRe-{#<*(>S_tn7TocOpcalM1#yzez+8EDRkN`f1(Bw{V150Cq%r?&EwwQH#eoZysLc-dATKN9i^!#LeIz4?uAVk`0!H+G+%OnOej?)9mq>)#M;NqKx8S2z+HJI;i$SVoDr0Q#GxVEhr--O8WcO!Z^a=E)c(^flF9<xP4hv9aiz9vM&1;~>pB;e@^>$)58v1=$n#ENTIgtR9Um7)O;MJ#jltm2|xh83W7B8psx!ktw*)uRI9nZ35)(KdUl9MvZyXE8{!vUV%Ya`;|ED=oDWwT#n3<hBC<jV;d<sx~DYU`2qj0UpgxkKYrzq&!AM1}dMSDTXPJ5rgQ|36Y|pW*M5ye;yCP)P4~N0w{oyP8m*y0FopNkj>fa$s9@q4hfB|lWcQP5Ui}MgXL$IB?NIGt`N`<EMG+`H5fBk2cfx4h6-XKY|PUrp%8{;D-Np1s16KLAgPYzRrme2oM-Z*R@%6RVf3>}V}CS5cz1HN=-PShk@Xz=0l|t1PebAlx;z+u{IWlII=b!k+cIW{XcmjcD~~$fsn~lz@jh^0U~%&0`O^;8_e=L(`L5m>&~1!pZhl+Y?}Q6c*`nM9m<eGbIuYi>!fR_e(0E8%RJiSVBac<)sQjoiQ#3PP(On^zh*67Q{*uWf*pf637@!Wdd)$21q@`2~bs2034;9qbZ1VJ4`n8<nP`-sN3HBsj(U3ZtRlW&o<1FmAu)e=#UR!#HO}fYh*az%kLJ3$Yq-(l_I0_Z0VeE)n`&Bh(rZHe3UGV*&x8jdFnlV)KrKt+QV_V|zBQxf&s5k**Oe2PP3g-47V9lpVSqy>&eAlW)^CijSuqawUlo-;ak)uuIPKg_VLgUM$Wen3)*FkY=-KA>BgQ_@ISkoB%%}jm>HT-fuJAFl7&SvM|7dujCn>80Inlv=i=t@En&aWT_;a6o-*ffY3m5|%~+lpVcj8+h_#?6XboW!%ZbF)>Gg(KxzIj390o-Kk!$?0<5jR1;&mR|s3Mosj)CBu$Lwx9tx&G~#>zVaZpeH)8B#crvIw&>7BxNVr#S*9`wSi);8Kd?K#HFH2klL`6)VFSGA-EE<Yo};dQtAcUTNfPE!4jan9;PTiszUpECq&=TbX78rw?-j&SQH;kq<`_th!R3I&iG=410I#bdB&8fJLzZYZm(nSyyJ|!k<#E#x!dF4H*vR^JL^h0Oh?lk&^bH2*5D2&mHT%yDiN_gRL)3+5j|m`iMy``Qf+8_Wf=dt^#908E1BiVEJJo?jK(U4#*$o#`HF5Ob&XRn&f>#&(iWzovfj!g!d*$FYeiLIGll}mU{Oi67WIe!~05`6=T!Afn&0tp8bk3LKXo>YA81*4sS|95Gtjshnfqj)Pz!^EHy5Z7Fy_n2E4JilY{R9j@+%P#*nzKDw92iuK%|nRz5nnLL*N#J|WhozehXg=0*ZI^8pu-m%ug$Tyg;HD_Rjp4n7Hpx8;W{X(o5Ep$gka}!bsXmININK2L9~rRo`x8Mb#Y&|YKx95Hen&IUG4QyG6Xw9bBY17AWj!d`g0IBq**x8zlHyH{@ZvyIXZH6Qb0XL^HB50Ki-{SSC>Y$NghO}_|fE)X5Zb_*w%ahPkok&((pFUsd#h*+WT)y<4Ov^2Q<d`3Jf5`lpTe}=IrVe;Kwevm7tyV`fV#{tIn*z;?^$zdo`d8)`ll)=cs_WrWo72Ry|pK{*a~GyE$F8-JOr9+?;uT5BeVgOB-Ny!b{UC2$PtZ?wC0$O-<*<z)JgAv`(R{66;+~t7{di<KnyYtPHKzMo`+_N~(2%Ol)mAuejGS#h?MURQ?{QuWJZJ>wH}RZH<h|?nja>Y0N(>>RZnM?DHSoI@MvWdx~3cnpaZVeT3?1)kbI)^bZ^W6xFI~NSQjdI@9ct-PUc<%AM@OeCI@<(uj3sf@JzX?Uwe4ot)h39AsI3J8TTr^Ny2k$`@6l;b4`|%tH`1Fp@O6g3dYeSy~L#H)bYy_Tq|L7})xQmx`Y?p^EDj_^|j6rNx^`&(1V2je}=JOB)|}^No;f?Sq~GuBo?AVB>JChlk|(=$Je<fA>bC(XmA?z=n4idZk3~r{nX1c6gU7Qw2J{VI;JTQCxabXV*rw;+fZ*oF3w-wRU&#g27DvwzrFVJUN`y3{zeBAp+8=K9s>mPx;*2+y7f>CAE}l%%7c3En-_PN|6imzb3zBW-~#>DvD_F2HG?O)YZU@prcfPrG{2&SE!2MU5e0l!Kwk7n)fEuQoNF@j)^t49Tljx^0wP(UJEa$cVM(=M9}N88E=R6Hl%M++RlI1K`i@(5Hs!5<oXn$Ix4#NV@{qLnyjBiqt+}PeE9eU*Kuo+h3cp*PK$#9s1+e}mnR5<#R3A)RdsIya<=j)pNy{(9@@kp@?NP9gTxns1{7FHx*->A#nk~VX}wSPjesJTrr_#}1=z@K`6g;=CG{^nW%MFqnuNKXp`D~Y<ZW&DqE68~p1JtYs(5v_rump_4FJN*Mc53wAcTJD8U(A&-m&#|rhqaYz*GlMfG-$<bd)Qa85<@km;zL}KnIfyf+%RZJSPI36Ub+mEcEZv;x3D!`?R@D`LMmIt+mzPqEEXNu^O7nsa2QMjF}!{>Fm{IjpBmX7L00e10Y<<Y|x;cJY%TMCs3;l88Qcb0%TZF(0TpTq3pj`P>Hz>_u3JrT774&qUB>QO0;mPg?0;CMgiN3nDUlM3)r+TAURt{cRED-uC!K(`<!SO-m-SszMTut7{o8{j_|m7g~?uUTaMU@XiXRiRXGPPUoY?6svi$hdwpNeE^B%SlS#<JTC&n&7I}KbZVFUrKlh$LwO+wKq0$gG?s7)HH&WF-8A$m6w!t)}H1Od)2)lO8Hz2(~kM?hR14HRAWOTDw^qV*HkeEy~9k2A0+nxUa0wyZ8O)dZc'}, 'recovered_original/DonkeyEncryptedBackup.java': {'sha256': '349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc', 'body': 'ABzY8000000{_)m|8v?l6#t#S;w?XHrUi%O+TLzic4xp%SQ}u0Ztd-QoMH>mY9v>Zldv}b`<^U=zhFw%+wC^rC4lwxzJByRl425kAPWkCSh<T>DE9+hugC`~BXV=rXs}f*q=rApEpa&$Zg;I|H<{0=JgXfW$*^uHSQ4qIb|;$fkjSuSf2*>jqCp~=Ub`2RQ%Ryp_S?S?Xsnswd&IA(QW!&@EvV9aWKv!98qJGUStQXcay==@y6n!q8_0F6h1+BCvJ%vG4An}iU(xkT5@;dU^-?OPfqT)r8WTxYR8u*@7hez^cYRcOKxk{)$~BIkJZZoa=#Pf4{CDu$>q0Dr7J401m<tI6f{0PB+lqy>O?j$|hH!%jNMZy4*Mwo-UDRR}4aFTunkXZ(2DH<YlwgeCDTt|D5stb*i9`kzVxpIDLzj$)KseC*IAQ_Q5Hdw>A{rWfqdQa%Zw9a+nz}F?O@YMd;w>65{^8d!2~3#*f1x{^2F5=vpf5#yBkm!IBSAtJ20WxO#ee95P02!%c*%m}O}*h451s#*FiArb5KNcoWrP80dar>g<0gqPqHx`giBfk$hHaBDYjpgoH#s>q{^Oc3A%Mv_TTyP5F%BA`rd;TeD8i`39aqOeL=n|+BQO_?$B8Z&MBIT$bm`?L(Owi4qgVsxTp2NqX<5O~J?{tb{7L)t`HMD!DAhIYzUsd`ZC_q_z4qkN!=W@vFVRa(3JXY@#{iRy9^pG!Vx;IOQQ&!f7hX!LmY_&vUE_kADx!cQx74-e&pmB{O2MW~Wj5Ku6iNzrm~BnDsggo);4(ap#6lSr$BjAT1Y?VE2J{8T*5Yqq*R`no)Bt>9$!-x8^)gNqKEXqyB&ak77=YD(gMH`s_i*K140>=5M;GJK1ed_ck-MPUG$rL!`;Pl&GV><A!Jv7zUoXZEzxvmc!DxtTPYy`hip&O6|Js}4lnKsx(do=Ooz8)o6YuqO)_phi&6JZD2c(CiVb9OSPY;MAU}jVAV%8l@t^D@~CZxiTb>_-@I~%|D2E(cUwh%+-^cf<^d>ooT7|zDtWHP?I_9p(Ucj;Xl1qbI{`d;6^-Wp6x??#j_aOpjT6a0IIe}%+8E#~daf+^FQ!ADUNIobDZ9~gfK)X8ZJ41eK!B7-HnrDMc%yp%-IW~ylO=%o~Q3ih#A26pqXIXD#~aDEOv!B+73bJhMPGL-1xaLJ}kQ?2+<b>*q?7&yIy0rs&4i9ESTu*vDI)6UTwu9Dbr5Vpmv-7EGdb&s;OW1d?Qu@EbjXU5shRhD-1Y;tb;&v|M;eUlgL{aIDkwy1(|p`ZonBF}@gA9hl4#3}f0g<Ot(&Nd6<)tAOoPntUpW*zn%@;#D^>>#igQ>O^nrYp=Y$=U9g-0t9F<`4S=Z`j-^u8W-EqyTTGUsH@WH;pNMH{jaYX+L{3rNO1&Y#1&vJ0E8^9BjlG3wnn|MDpLQXA3Hc(sEsZxOwc(2?G0Zp8Ym$dBAb?p?&8Fne7;x)bUV^Nf<J|DB{XIcDBnn(@v(qANH=_ji<A#QQvQEikokS9Q3^fM)Og#wUY+(m?_o$m{V+(EsM8iy)Q{@z>Y-f*rHdYvJ6^b!=D}xr(}T%$mWOQrD<i=7ErGSnK~&i6Kgc@cU42#$osOo$y#Z;vh@x`yv}@YL8q13NWYepHxH<&S}rLoX{xWo9?vUg?dIH_vnZ;um@SA-WfH<6kvwxIA9}DX5>=sEw2{JRkJ_S~!T+NKQ!Ld=J~ZtA8bV5Vk&?Fi^=>3?{&_-rWCJhqSIMISd+ijuB)CECk7W*jTG)3O0)MQUpQ>u=b|eMm`{-|9ikzbXPjds+15=6rsuYkF->i|*94Ti(ok{_5os>A?>|fx<oR|Q+9w}4R9iBZl?d(egwPSom76{sc@#1c*VBMHBt=~x}6v2cWI&)4jh&<25n(!@j?&tHeAj58*9&S`Y)(~I?o!^u$1ze{5j|r}()OO2m7@Kt{+c@&g`F8J*8?u5`95}$Wk3rQNE@>bZ95+&-IaFb>smu@KS?er9Y@3$~>u%rg*_Qm5dA#rcA9y@J#qSV!ty7hiUR>s_`YzVq*9*31h3%cewtb$Y2ZieU`aOT8oK<=%ob&gP+23uJ$huk>Jeyl3JWjY(Fg(<8_12I72VGZAr?&zFui?>*s^gqTs|UgDNa+l?eVf<3?zsFF2RbxFG(?mrjYsWtFF|k@Dph(9XKsu3l3ji1*+R*i%udX$BCUPxCMCZXO>g5e&dJ|8aiyuXc3X7|PM^Q{VzbM@SiRXTcRQ>1H>Q`DD-zfnxT9umJHUx1GEJ>U$GF}!+I${}kcLI(+6VXa!Z*EN9A~$0P7Nv_8h-&o`gPCF7XSb'}, 'GposKeygenEncryptedSignerPort.java': {'sha256': 'b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24', 'body': 'ABzY8000000{^X9?{nHX6aJpRLgmB7^uQr`)AX*nwnM;8nWn%1xwO;EFp3eNH%9g=$w_H1|NFZu{|1}1xnnv_u%*@R>e*)>DFJnF>4Fj0U)hVmSN1Jiujnn49=$o;+vBUimzw;S-ceg{-#%Mwb{5X(OrCDN>ny3PdgsDB#kAe=XIv~CDSg>?HTOmJ(6OdsM&+y%eOKEf=iFoVJNU2a-31r7gP?pFGhj&dvf@>;{2*XrrwyvL<Ts%PYrf)N(VrocE3OpGQBRpvoD*v9*<+@QPZe`R$@SVkXM#!UjpOgmSC^G|YmBs|q-$03;=*^S$6&h;o<H9s&&m04FeV?^8f=s18{&NGjVHbSIX;?6%3;BS3+|CK#0erNpqk%s50)or*+v`V!R4sqGza~Q&!p4tcYEFT#5pCx*Ca?ICE6#hWK^>TVPB0`z9gYyB#{0rGzcMpNM%fp7@a8?z!zLl&v^O4`FsfD0aHXT8Q7pM*ylp98G746+h7s45)E{H0mdBR%5|XG><q9U2B$=_|AkyKWlRk2A-sJB4zN4!hss+g_JZ)n<1V2drwXlsQQ|VG`JB5D0U5t<H;-PN*rd<yATNq9gn~h&J^X-C1(FMmcKIESUcrBoQx79UYc-g|=j+-lND-N_*hMn@&>0^d5d;n4irm8<YbH!OYDz=p!h|S;DvBQb^#vn+=c++g{){zSC#_b41XQVeU(TA4Sk2tbG+N@qgbpC^Fq3|og2+|P5HM7($qdruLPFOz>A+x!^5f-r0`7VY#_?$9CrfY?{wXFD*ZdB)CCNDMWg2;d^am3{iJ}6AeS^0YlL;}PnS;GJ-*dCst_J~-b6_ag)&&#kCXOM^Ob!t`-}eZ760adUI-L%wCm-9NrcVD)=VCB)$ZK-gIywe#&5vKn;n8oWh3Pw&vg+jf!(Q2PcRrsbfHF`T2ybm6&%hSwWrN)KzQ+I+X)5cGd+FaRl9p~92!8mSScc(juEy)tjSm??R<qDpo&5cGIx_iKsbTV#JWJ+wlZRI1MaGPFfADT_aWS}>UiA7O#`P_OxzDT2;D{|kk4pUdsL6WKs0o({c2BCf%c>3ItRn8!S^)xy2P9>(BiS4nVrJLsr>Wh81M-e?gozKYpaOC;p=y>)vUI0_HhQ0OB%}cN0(t3%5mSU5jOQ))1neC^)5VAzWab+dGu3CR9BT$i3hPKgw?eL1Vi79HI1I{+0geArLile?r2;0S>@JutYbB57IZMYJ_{J)+k*D5QX3=^MYzg49LAIbPX4P$oRcdv`_0p=Hj|P{+X$`?gc8?rP-aDf)4BZCR6ETqAv@#ex6bk1V257s!(9p9~Sw8H+Ro@v+M^3x@STX(b3;AJt&L^jHIdT3a;8WLSYCGO?{z3Kh<r)Ul*)XR3jD2=e%@%1zaGO(4v0RF8Kmo!6_(P?L#pT+bhw3nbX>Njs<ZWZj%(p!z7U0_-<md&$sqpX(Id1)a^3R}?bUi53Z>$tC_{oH;Ngsx_DL(DX$-C)qHmurZE}%eK<wR-w;v@B-{8nt%6G5o0EyZh(oZ(<Jshoc)Rx}9cjmL0t=!US^Pa2sSAFWKR+xL<NQO@fd!N-8XOhMe3R`bLp0`_$UP=}?h`t|lS!&DZ|+^`9p*-n5t#rKG2=$Wy4fqe$8!j(qi%rqsTGmv+KzJp$X5Xtdo%1mG@!$%8?5+8lZKW~!5Yx4Rv+5b!IZ?ao1V6}ukK8&J{gfUchupZ3KB9UOqncRpFKk+Px&5P&k|JB+r85rj_U9mXgVP}+38pnod3z3`3D2eTdU3yXx#miTfQ85tHf-u*_ePvA4O>AzoHLZOND*ht#U&=S_Uk$7$?m)!PQtC_tbd!R6BsR%(D217q>phXw^fuWp@4BhLM#O$~(%R}=F{kIXB(yxF6Kf0yMkp6-K@DOUJyq31L)7sAb394EflCV}&C#P#sqBn35HN^M<n!46jX54|JT$6jHoSG!;nAbY^;vSLv7xs>AF(3Efvq$?ycAyie7C$5w*pQpCM$(KGpn0a*l^r%m(Z4Kc)ij5LYv=O&EK2X-;Wx{t%q7^+kcizTQ=W%%j+<G4%4r{pBz8bp5X9D)CsUJrpq>q2TNs+7lhB4(0H=njHmP*Pyj)BFlCZ`13T54vdm&+5L@cz@^1=<te;O$den-+M?yjGK-Xh8+{#BOgi54F9<s<WBJ?~Yocwd6xk0%LJlbVrN=qgR-!w2)FuwB)^p7YQS21@SRDz?G47?@bszPjlDhpYqaIP%dLMop{Y5MtH{?k||t59ikl0sR)2sM`j=5`F@+7z5j+%eA&@RWqBX0FHmJm#;e*BO~@jmYka>=9F;hxv7VNCCibb8K>YkFH$sz0t?J)NbZjL6qnCc4HR{t`_DL8F^zGZd}}J;%$qUXyhzD5r<tP*6?aAc10yv+Xi87qe>13MZ(yGZ<hAlro@l&ltl%=H@dd7l6CUoHIi(XH@mnu=Gk5Q7ydny9jcfWU4z=A!C+D^N$!vEO{{)9aH5<z)4p>R*Qz2If&sd+N$yZjpdyJ1gTUi>0j6VQ5zSW{`ZuGVXo%tQ0{v7s_>$WMn;H<clZ$9;*Tqk@mAUj+k=C$k^1c~;pfi?8v#e&2d`>HZGdbFz)f5<Z2A@Yl-oC!KuSPvMlUM1w2jXI*CsrnASn^w0S4pC&V#PR|=xVe#cedNbhAUAWvh4o;F=2^bWF?cXo7bDwi7V5fiP5xzOKoO#x5Gq2dZiXpUMkV>=58P(z|#5odfzZnkkN^*%Bg8Q&c;$2ngVoFmEYU)s|p;I9mh^kI^-X{Aupdss%^OlSHNe)^+QqJ)X{~lj*Jd`X<eJ9oOcHDbyBYqE}IOt!^q1gHj0lxiU%|a3|PXb=dGBMLrv^KbhfbldGz4$8U%{@?dUrG<v-WurCykKjPnXlUci&`PLK;1<lam2wm9(wvhpf|UeWWhxs$W~P}`<~co1~*hp6eW*Y7*sX|L<_C%wt%>99Q>Piy2?62}SM<}wI&cbgI(f&&3GhfNZ~OO_kud%)d54Z_c;114w?&E^tAFID!(pZL#EMp8z1ZDp}BDNABI8}+*9&h-7@qFXD^2`FN19Uqod<HO$n0m$X0!)G1<00'}, 'GPOS_GPOSKEY1_JvmBridgeFixture.java': {'sha256': '4bc3f9b7a470f683d412823f87cde04fbc9e2d8f60474ecdab0da936cfd656a3', 'body': 'ABzY8000000{@Lv-*ehH5Ps*c*zi)53u=;?>%(PuaKKH{P+($unM|+42zxPVWXY9eQeT_@{Z=**^6MsgFvi;b_S@ZWx8TVw&kz!wv#ijT-C~vVTQri-Pg*UJ7uq=Z&R3i%q1i%6WFP5aPhP&8aJPKrDt26@+@#|I)wpm%tH*{GlhO!RvCn8NaT<sWt$S=!Iw4tT46p197ek$JiA4MT{(cMg;cPOFVW1V|1VcX8hC6Mlzra??Ezyd95yqnkrsr4V>+m|fflI8;P}P2y(ajN{TA|bhGLJUUXhCTQi9zlVxPtMWLIVWPV60>Xcf_BJgt8)~nsO=8bZuD_QeX<HuvB3_m+0XfdivZ{^xa_MnVqa%ATO<h6eUs^;ean3eI#TjROY$7Zx!WSiUbxyaS4g!*4C_N8|t%9tNhf6G{cYLrz;J@uNKf*`&q{w{j9V|A?HE`u``7I^&4=L*$%j+(RUW2p9$8TT6_B=77%zNCQ)T>341*_T04NkJGh_>GA=`tl{qT6g$UY~B1qgR!$am^@JC61(st)$8_8?Qn?SFAWqMHu{(AUr$H>#!s};$F9c=Ida_hkF->|uft9-60^Py0;^<`&^;Lls=7e=gn-yidTk$JM@hH6Q|nE1~0pzZt8jc-QN^Jsd}?^27p$A`xsx})*58%O=CXu8*CPWQ>NmUr+RZBC<F7Ow!FhW*Pglec4%()(V<+OP?loGZ%pv<^UeAno=*l~O*~JL=J|M<rXE?Ev|`u?34%VyePn+Mot)GR$bUVv#A*fuG0r!KOk7JIU>k+=@V#t|%Qvqk=PoR?8KVp6W3s9e4faBB&#_erZ1eX;e^8XV73B)chH4Se}t1F+4he=WB{lDZ^<r8%5VoaO29-7&C%oqz>gI$z<~7ba>I9g~N+5?zQ2MCJ>i`+qZl7qpRsGJ`a!o{P2L0pmAa$5)xs&<aG50ym~2YWipFKe@DadB$_oT4R#B4-)s~4w9$UT>SpgXqUb=gfc;jN!E0p<=9R+^96sT=>$+|JyMGSf{g2&)HlCT@x0>gD>py$iIcUiS000'}, '__native_runner.py': {'sha256': 'c00fca1b5d46c51be7c8421abda17a5af01e3b68f694608626fb77e78347ed2f', 'body': 'ABzY8000000{^XAdw1GMvj3k?(c|261rs6OFV8T0FvboO2RImKCpVL;qeshV4H7E}V(;vH_x)9OO9+D#&pnrO5=;H4s;+lc>&*|9Z5&l>KdA6v$2L#NG7K7pv$M17+4PoG*ku?z@F#X-*<oZQVf1v)rjrqK{dg0`mc8PP7QP>Ss<HAfEc86z@vRjb1a1`iE*s3=vt7NiYp{gJiBTxbM}tdtF}j-0N9^u)bj~Ir+eD$ebrL@eD$}n4k67&A2YztRfI0q&1y}*9IP-%zu~sXKR*K<(Ctt(p;im$gul?lR)|RU?c<eoYawE$ppw2c<LidS9{N9g~NI)^zV(G^K?D7rAe?hW(V*lJ)E8p|ETUc3kISeqgw4#8=F^jfA%;IpxG4|C@mdvvrINMlp3_9GHS%J&qryyDK#CM2%wzd);fg=VRCxvayV-`mKy&r%__EW;k8$SrRE0_qt+sNTM!*+Hx{;k?zcI3PFT!3ALPL8h^TYu%27h$-Hjlz5zFhQo}0h!n?`MBZH+D~GP;E?>$auNk*Ph-kzXUUxh$Y=Dp;Z6dIBrz<BIA=x4)Z}0WAlIQQ7*#qifUQor;}LhwjDHnye;9F68{;3=&dM)JxloY`HVT~RX#?mNmh-UPsO8ttF~GRzK{kI2dU-Spqa<Ae&Y7tWn!oPW7lLP3{$sL@xLO49#ueMa8FuBG(XC=Q(zDSA|M7TqoA|42lnkQaMd6y6rne=)rpf&E24p}uL6`__iVNvbbic8pn5XYcD_*XAJAM5}90uug7)!VtE1@MR&>3FSB~b<^UJ_N=+t$W`9Oz{_lJND$^H<sWfBEvY@P^H#o>})6SrL>0Hb8P0ibu*;-y1um#QjYY8|-q*CesDmZd|A_bY&$h#3;<hlUvqje-s#g+ABn_oinY~@jTw`RC`tYT5glK8?M`KS$3z@snvUJyVvvD?M}Vdbse{DwOg%byXtf-&&Gc>*VXjr=w6{jgt*b{x!q33=AA~@vbt8M(`#FeZll(*c&poOw!3w=;W=Hq+VR|$W4U#&)9qon#qADvofPr+)se8-%~q@K)Ek|;+pgKIUXSx$tJ-b5R>QV?t#-p{w_Ejk-RV``npbVtdc0HRIB1*KdUm~;Vf(&f6S}7DG`ybOv6`K#*X}mlX06_>H@t4gae1`~=Jj~p?RxEMv(w~`YuQ!T>NVPq2i}7XDY{c8Lhv2S0$8i%xn9%i@@fOPc)eY3fRl|*wc6;mYfZaGh}?SBvYXvT%eCuX&FOH^;Xa3-H#Pyk={TKkr@@IowR)r5>OmAv+p?^tQ-$#DdaKr`amb|Cb{)@Y)ogCLcB|=jo4ww1`VY*O;MY4{uiAs^)c~w#<Hh2Te5Y0Q92Yv^^{i^GUiVra;C7o$2;c3wya(}BTTYL}@n>N+7``7|kD&6J6RwSWD1rfnTf_TD2oi?!qS9T1g*Mk1d&4IDs}4UIB4m-@glF~FoI)3e{<53FMYU}d@W+IR&Dr3VY)Z(zeEVs#csE*%hh<Ea>(zR@3_~p6j)wEm;s;G^8qA09#vey7ZM*=@ce4|F3(g7wi`^#SrZ{?Z_=bEJxp4d_lobjt_uy-+A~_{Bu>=O?#tcl=TkT>=Oo%W@?n<sULIl#H7TH>fSuykEZu)s)#O$qyV9R`jsp867+pcxaJOh5hEyCOz?UK%HO)Kp;3Dk!4KSk`8I3o@d2r#kakFI}@%mTy+s$ITDuq--Z;QDkdojIY)6+quZc95`aa*qZnLd+#c#Ci$L4|d@LFT$JeboQgpkRkOaNJQ|YqNEu<^cT@KMG*0LyGp>Ry=yj*G88`}-zYwo1PdOC0R-|3XtOpVmW116vrPmfM1TI6J`zIwE2Y%u(2ATu;xi;Wh;a5ppH=tAdPCV&oVYxS&e;wL4)7<GGa!bq5&qXmN4T>Lvkaz8;X=fs7~x<O`8)FaU>FgFOydN<w8eCKV_pr$H+S=qsj;_G8R*1x%Fop=rIHa?YYr(QA1Rhfd0Bk_ME!#k<q?l39|t$%OY?SoJsB(r``u*p+iWykj4p3JnS<eQG{d8IpfeJIlrOQu+(g`4`S;7Dn5JKr%&|;35G7ZV8|<D`i=<c7g!9#z`0LOEoB=_jM+-u&(*vR}qTziY1~(6}2o-tdR>~@)y76`CJIkU%14Gb0jBjtplWP-)BQu}Q&0jCyn}XfMX0`H=tqNrB2!<b<B-LUb<Y00+pMrI>o52F9_y_aX!CX6lAelj%T|YY5i`YLIf$P(|`EX>;r_+VnNnDEfYHuCHE6NlM*!wyz=1#sL8xa^P*zuepn?21!DM(SoSp2kJ`N4x479OfZ3X&q!5Bvs2g+pSAg@d_?lYAH~hVS;;3L>PE?oUE*QrNEu`}*s`^|9;~pDP0QiDMtlXDrA`<YGR)ydI^8q(kkGqST)JiBx(I#g4f_M8YB0q##9bZ-uHY*?Y-!BxiRLj9^x_-oO(GMO6b0fz2Y&?YIgHQ5d4|=(Ep=lyG5wgktNSCq*q)y?4_OBMql`Y5o?vE|u$<RLQdt9mWzqtXQgOO4-Y?`#=DX=1C}(8-H~{(b|M0uX&)AzU*}tq>`k;dWuWZ!wdSKX{=NgOdOv4Ai_Bq_C>Z#y0fWhDXZg3N@t^$K8hSgXQx*+4_7@`?c8sZ@n8=S%&2@9^|L?=$!Fy6b@BWNvr>lr+GnEA>55ia`*Doa=n$_|MHOF63N9jh&}FCzQdRU^a2*OFatgTsZ&MSA%wWO(Enh~z4R6xtzt5+Wn@>8chV5!Km!DwLa|IO7h2ebFD7GTJfUv%{O}uhfrYq1LZmstxmhZ;b2p+7cXnU*u9;7D-Q1|U{0IKl65kFoLXed};S^kRI93n%^rQ(SSw87+)Xe2<ltSIq46!9_+i;7*Cm{esE>=6oLRCXW}MhtDHK7-6I&Y87Zz0jP{sZS%j7yDku&I<f^Y3!MpR+q+tQ+a7cPnSMwF=`4G>2UsIU!%;p?22lvoW;CyhP4dFBc6yXN-*3_A?$fh9i6^Vo@}yoFlji;b?6qWVJDTbU<W0&ocKX&Dw=xNeoAMI^#g@6Y~}rDdu^w${H!P=v^~&G+$VpcK$PA>kwkXHH*aa&b}HJB+8&S}fYWjRa|-P>mGQA<AMbumq5CqN*95SaH@_mTeaSIEq|Bew%t$Mzc82G>#T5(<W6nm?bL_(i%0$Iu{YS~fFFDZ)O*gC!_2`OP)<9FeGwIQV_NsmvQlkwN)y+x9ll1lv2ux{#nDx_z-M3G#>7;8pN?}mW(uAa~xDV#U+=`IXMcV()?k;Y|LlgPx;I>~BR`S^@|EpT=mA||#{g<XI`V3_2uvZ;VAD)9nzH<`ja5P_-x9<k1$@)b=^#JwDAMNI!--WA^5F75Pm?K@VGQ&xk22OuHnwVK}X)4t7(Qq`LElib(<oGQB=_I0l4zh6{h1*TBR?;)@*-*9>=>T8BS@)$O@0|y+4Z^7z>Op&ckaXuk&U-}rX!3D%Go6i2Q2mmoDHVeS@krG2JT;_Ko$wq$P)QzD9YqDaGI__;(ZWHIJP}4tEL1c5#ru3DA3GHmJ>N<wonD&5r9W>X<hIo686~RiTaFX!o*S6aPFwpcjOkl`=!6T>1WHX$#i~oCf==n_iSx$+X<v?X8-vf%Y8nCH1SxBrm=q5F8{weS5tSz84bYj{eEe~+KuWzBAhCWoy}5i@No1#9b!wHv7Cm_7o@5N9bTF-_=~(0u^9COH9*+~nbk*hmphk_y^-4QhE3*<QRZY`={u@@I$VdDSgZ^2~sGjX}oHLQ*oc-;W!q4e;hUGzgu5yt6*)mBs=aou~)2(5sX}ShMRuIThre#^=Spivs^8nHG&w%)?YL30d^I4kHoGU_x6m8FHN8=L|DE+glQ8jAi%jtxgT$H(;{Ze2*(=7=l^Vy!YAKbbRAJe1NyL)hn6`^W)Hd`Sm5D%&p(U;FwLkan+FR!*#uRFc}5KTK)W^O3zE_KzkN3^tJc^1!F#hg(5TuE8^3lc(&)bv?KnTc#02qkcpc+*#?(8CF1QVj%+>O3;4P}9>Lcq^w^H9dX8=vdQp+2jdR!ahGBu9lSq0J$!Laar>4c<$JkGQ#uzbugGM>LwCMb243+7kA^EMegWIQ%u`(N$2}Vr*yY#I1NqB?~nSWq+-@{BF?C|?Q3V5-km}1$hr<O30ptQtD#mqx$wAYKvl%Gc{#p?o(wK-M&fYeZ@7T$+EW~gQ695KKoG$JNxYM!_jWxfS6Q^R=wdW&2p@*coT8|=7xZM`U((7R{YQLk=9EQk&&lx(8>!+Q3eU^5&Z6`{9_Snn%!Bo1Mqvd{$x=M5s7EWU1@z=X3s;)GmuuGP(lv13_nw53oz}jTLOtJ5y&?;Hk=G(S6zp4C)FWY*LoI9(fZ<?6d3!8QmE-Gy{e9c|a`eZFyXA*iqwpdh%gNIQQAwM<AKoGwo-{VB5+x7?EKS8NIZUAno5_66HBm&USXMd-XjdyMX&{rPLn2ewl4#2XUAy{=vnPQy{?hUnJqD~23H(b+mUa-2UB&e3YCIedZbZv=G>5}5r+16l-QqQ-mC8lQQiRydtVkb3k-87T*>?$)DVB1bENTG%AN5tZ-^UXZFLh^#={&N-Sjr0u8YE?hM@gJA@Yv7M^g*I8lO*=0CZ<qDI+R5q<1ZuSXYvB%{P*}rk^B$JS6TkA>GHHkvLQHhflr~1YH{H#X)w#ijaB%Snp^!orCadw!^Is0mv!f|p1X9GV04bhyZQnBABn9fec6^eL6~JC%i!$yBFXJG^Fp_Bcvt_uMCXy3DUU#v%Q%Oj@l6bk?_p?s7el@_0>$tvyM_pNk^?>SW1afR9~&a<4X2Z<@%+Q+8$lxXkqJAY)w}cvnNFuzW!5T_Ns>{%-{4{XutE3Nu)@`bd(^weK`2Vdj+D<#to4Ro551-^IrWu+@jw3NiY#5~wP^3C^jtq$qk!w$SJ`-j{vRHLdZ}wfQJFa_IEEj1;mW7$zT>W>YR~o4wc=J$f-ng8z9;^y=lN_+zkf3SK0j&VDblnzXlskXhuLTjML1fIGs>KuoW4Y=r~S@-pThE22YrhFAOEEI{pCeR^^E|mEJ0D0yPNx=U)9xl&H3op(Qq-IPQ+E<U$%qvyC$WIk;+8i<(1y0ULWRs;LJs<`48fZ>pO{du2CV2L#Mq`jN}qI1f1dYa+GDO^U-23o`Bj@#ixUk6WdSOYHFE-*|^^QDg7c!b)Q5*_!FB<*?58i^5*6g^qeO*<$b!j?<AO;t&J>AJ15_JymwbOQ<K%sm4hllI~qsBjZ;a5l!taM|LXGHbi!=_ZovkMa^lq1w3R>~=9yt+f+Z$oKp)rvr_dW+yN{qQYs*Z(4pS3<%9i;Wi&OIrV`GbA^PyM`tDR0seSr|gJnE;PP#J^hev2GAnTheD%VQ_<#U~4WO@1|(wX|iIrksTP*7M$*qQDEi^wSGf-o;uTr(wCSX(@C?n35E0nQnY2Nc?l_lRp$!^Gm+k^tDm?6;;;VRp0F?g?O8~ZPaAn!Ij?7hzlGEeWtE&SnldX+|9FMC>Q{pg!{^0sIizQC4~sk<G#Ws{t&)c-O(iZj=RW8iu6^QLDg7XJh;{nt$5mM$WxieH(>h<pl@7L9bY^Op!rLXlI{z?(66iOY%V@e5%>KRCFnbbm#NNs0nxJ2HN*hSYv<%~u^C1Zgl4>T=*tY#Sy`yQpq?brKTAhmrCG~gXH^RYFxxaKM3^RmglUp0o2H5k>dS<uIN@vPMN*WCUMl<tMf^{qV=Djv'}}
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
