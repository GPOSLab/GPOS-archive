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

EMBEDDED = {'recovered_qualified/KeyCreator.java': {'sha256': '57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd', 'body': 'ABzY8000000{^{Qad+Fc5&z$x0@2%6DwY`8O|rGF+ovd6>czJFtR!8Qm-fLVBq63qjsR^dslWT~0FVShQn5R4dM}PdfOm(x!`<%=NNI3Mmy86-+Fz!L@GseBO)ps%(Tjtf9llPJOp+v9`WHza2b+Kj88M%Vc+bCiHX8Z=gg>Wr%?>)}1}u~Qr+|J6nE#J}!VBL`;1OT&fJ!z=;w$*YvU?G@`qm=xBIi-KjX;vJjLIbQfth5nobzRTr}-7r+M6ZAg2E?yMSY(5FE)~mvy5(z;xw0YnK8OP=$tgmWyh>Fl`H=RUmgL|r6s8v6fDRyE;s&bwmGBxE2FPitQXTgZ4RTXWB7y#0sirlFPV@XbLRMkozpl>)*Vxn2`!Uto8~x3eQGXw<SXromVpV4SRB%<W$0x)spBMocUlJC@HP8a62s8Wg2yx>K}3Zhpsoqn3p7T)>=5_}NhJ@6J?ET>Jd$P{KYH*2?Ec{+VR4XcQpv)z%RubyA2_qX9eBJXG~!frj0Kf)<}14Y?0Gd$v-S)t{7(#OB+Fkw5j-n}@3L=+iXXY+!gs_Zhnm_!bEcvT<BrJXctc#6YjLmMxZTlzZM_ytju?%{$iORBlco{U<VlR-$6f<p5YHJVhleE2qo@xeWyv*(*)=(eBDSQ_I9ujx*xJ*ZfTcL!>rG+XWiXT3Tu2Ob{9eD3*GQt)UT5dS$lB}sGC5AJSvH}9dD_$b^V#f8zosPo_!&zh8nAH`dA$$6(&6XP@Vk$@y#eVBd;QwzufyHnhr55mAzK(+wD7_GmvZIx$&cjesINp5zQ`|x64e_G@NtdY*Gc_A_V1>)w*nL<37ASqBCiwpCP9$`0xSvnl1o7r$sP2XF_~vE>0v$^_Q)<VUS&Mv$>Ya*>SHob@+@G4W0=e|wSog|(g=4eIl*l94Y1CEDkBiu*E9yf$s$Uw{ese2`S|V8fTURx=7FLY<U%IlW<b~ttOa-BHH0cA2!uOef{SHDKw40)AnB%{IQ!*vdj8wbv*VXOc>@9^akMc@W1-$mgn~dcu0jHNbvB#7p1$9MM^`L@JX8qyq$}8zg1>-Fo~K`pI<G*fpq9OdjXRDMcL_j3k=P!43Sl2O`Upq*w!mY8IAWnU43h)RHXuqz_!*F3MKf4&3N}es890U6GlG;m#9FFxaioq!8`LT?1F}CLd+@J^zCn)1FN&>Fm)G?JBwaq6778`ysj2BJE4oA+A;fi(h2^sgMW%SXb)^_gED}W^Ccpn~Q#R2CW6e_-YQ)DnLz_r_#HQ1CoZ;&MtO^1kn%dwz4p|D20-tG4$~4GIkTrw`!f3D}7Yz9AD(%n!L!R%(Qw>>s_V1iV!mH`jQRe-{#<*(>S_tn7TocOpcalM1#yzez+8EDRkN`f1(Bw{V150Cq%r?&EwwQH#eoZysLc-dATKN9i^!#LeIz4?uAVk`0!H+G+%OnOej?)9mq>)#M;NqKx8S2z+HJI;i$SVoDr0Q#GxVEhr--O8WcO!Z^a=E)c(^flF9<xP4hv9aiz9vM&1;~>pB;e@^>$)58v1=$n#ENTIgtR9Um7)O;MJ#jltm2|xh83W7B8psx!ktw*)uRI9nZ35)(KdUl9MvZyXE8{!vUV%Ya`;|ED=oDWwT#n3<hBC<jV;d<sx~DYU`2qj0UpgxkKYrzq&!AM1}dMSDTXPJ5rgQ|36Y|pW*M5ye;yCP)P4~N0w{oyP8m*y0FopNkj>fa$s9@q4hfB|lWcQP5Ui}MgXL$IB?NIGt`N`<EMG+`H5fBk2cfx4h6-XKY|PUrp%8{;D-Np1s16KLAgPYzRrme2oM-Z*R@%6RVf3>}V}CS5cz1HN=-PShk@Xz=0l|t1PebAlx;z+u{IWlII=b!k+cIW{XcmjcD~~$fsn~lz@jh^0U~%&0`O^;8_e=L(`L5m>&~1!pZhl+Y?}Q6c*`nM9m<eGbIuYi>!fR_e(0E8%RJiSVBac<)sQjoiQ#3PP(On^zh*67Q{*uWf*pf637@!Wdd)$21q@`2~bs2034;9qbZ1VJ4`n8<nP`-sN3HBsj(U3ZtRlW&o<1FmAu)e=#UR!#HO}fYh*az%kLJ3$Yq-(l_I0_Z0VeE)n`&Bh(rZHe3UGV*&x8jdFnlV)KrKt+QV_V|zBQxf&s5k**Oe2PP3g-47V9lpVSqy>&eAlW)^CijSuqawUlo-;ak)uuIPKg_VLgUM$Wen3)*FkY=-KA>BgQ_@ISkoB%%}jm>HT-fuJAFl7&SvM|7dujCn>80Inlv=i=t@En&aWT_;a6o-*ffY3m5|%~+lpVcj8+h_#?6XboW!%ZbF)>Gg(KxzIj390o-Kk!$?0<5jR1;&mR|s3Mosj)CBu$Lwx9tx&G~#>zVaZpeH)8B#crvIw&>7BxNVr#S*9`wSi);8Kd?K#HFH2klL`6)VFSGA-EE<Yo};dQtAcUTNfPE!4jan9;PTiszUpECq&=TbX78rw?-j&SQH;kq<`_th!R3I&iG=410I#bdB&8fJLzZYZm(nSyyJ|!k<#E#x!dF4H*vR^JL^h0Oh?lk&^bH2*5D2&mHT%yDiN_gRL)3+5j|m`iMy``Qf+8_Wf=dt^#908E1BiVEJJo?jK(U4#*$o#`HF5Ob&XRn&f>#&(iWzovfj!g!d*$FYeiLIGll}mU{Oi67WIe!~05`6=T!Afn&0tp8bk3LKXo>YA81*4sS|95Gtjshnfqj)Pz!^EHy5Z7Fy_n2E4JilY{R9j@+%P#*nzKDw92iuK%|nRz5nnLL*N#J|WhozehXg=0*ZI^8pu-m%ug$Tyg;HD_Rjp4n7Hpx8;W{X(o5Ep$gka}!bsXmININK2L9~rRo`x8Mb#Y&|YKx95Hen&IUG4QyG6Xw9bBY17AWj!d`g0IBq**x8zlHyH{@ZvyIXZH6Qb0XL^HB50Ki-{SSC>Y$NghO}_|fE)X5Zb_*w%ahPkok&((pFUsd#h*+WT)y<4Ov^2Q<d`3Jf5`lpTe}=IrVe;Kwevm7tyV`fV#{tIn*z;?^$zdo`d8)`ll)=cs_WrWo72Ry|pK{*a~GyE$F8-JOr9+?;uT5BeVgOB-Ny!b{UC2$PtZ?wC0$O-<*<z)JgAv`(R{66;+~t7{di<KnyYtPHKzMo`+_N~(2%Ol)mAuejGS#h?MURQ?{QuWJZJ>wH}RZH<h|?nja>Y0N(>>RZnM?DHSoI@MvWdx~3cnpaZVeT3?1)kbI)^bZ^W6xFI~NSQjdI@9ct-PUc<%AM@OeCI@<(uj3sf@JzX?Uwe4ot)h39AsI3J8TTr^Ny2k$`@6l;b4`|%tH`1Fp@O6g3dYeSy~L#H)bYy_Tq|L7})xQmx`Y?p^EDj_^|j6rNx^`&(1V2je}=JOB)|}^No;f?Sq~GuBo?AVB>JChlk|(=$Je<fA>bC(XmA?z=n4idZk3~r{nX1c6gU7Qw2J{VI;JTQCxabXV*rw;+fZ*oF3w-wRU&#g27DvwzrFVJUN`y3{zeBAp+8=K9s>mPx;*2+y7f>CAE}l%%7c3En-_PN|6imzb3zBW-~#>DvD_F2HG?O)YZU@prcfPrG{2&SE!2MU5e0l!Kwk7n)fEuQoNF@j)^t49Tljx^0wP(UJEa$cVM(=M9}N88E=R6Hl%M++RlI1K`i@(5Hs!5<oXn$Ix4#NV@{qLnyjBiqt+}PeE9eU*Kuo+h3cp*PK$#9s1+e}mnR5<#R3A)RdsIya<=j)pNy{(9@@kp@?NP9gTxns1{7FHx*->A#nk~VX}wSPjesJTrr_#}1=z@K`6g;=CG{^nW%MFqnuNKXp`D~Y<ZW&DqE68~p1JtYs(5v_rump_4FJN*Mc53wAcTJD8U(A&-m&#|rhqaYz*GlMfG-$<bd)Qa85<@km;zL}KnIfyf+%RZJSPI36Ub+mEcEZv;x3D!`?R@D`LMmIt+mzPqEEXNu^O7nsa2QMjF}!{>Fm{IjpBmX7L00e10Y<<Y|x;cJY%TMCs3;l88Qcb0%TZF(0TpTq3pj`P>Hz>_u3JrT774&qUB>QO0;mPg?0;CMgiN3nDUlM3)r+TAURt{cRED-uC!K(`<!SO-m-SszMTut7{o8{j_|m7g~?uUTaMU@XiXRiRXGPPUoY?6svi$hdwpNeE^B%SlS#<JTC&n&7I}KbZVFUrKlh$LwO+wKq0$gG?s7)HH&WF-8A$m6w!t)}H1Od)2)lO8Hz2(~kM?hR14HRAWOTDw^qV*HkeEy~9k2A0+nxUa0wyZ8O)dZc'}, 'recovered_original/DonkeyEncryptedBackup.java': {'sha256': '349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc', 'body': 'ABzY8000000{_)m|8v?l6#t#S;w?XHrUi%O+TLzic4xp%SQ}u0Ztd-QoMH>mY9v>Zldv}b`<^U=zhFw%+wC^rC4lwxzJByRl425kAPWkCSh<T>DE9+hugC`~BXV=rXs}f*q=rApEpa&$Zg;I|H<{0=JgXfW$*^uHSQ4qIb|;$fkjSuSf2*>jqCp~=Ub`2RQ%Ryp_S?S?Xsnswd&IA(QW!&@EvV9aWKv!98qJGUStQXcay==@y6n!q8_0F6h1+BCvJ%vG4An}iU(xkT5@;dU^-?OPfqT)r8WTxYR8u*@7hez^cYRcOKxk{)$~BIkJZZoa=#Pf4{CDu$>q0Dr7J401m<tI6f{0PB+lqy>O?j$|hH!%jNMZy4*Mwo-UDRR}4aFTunkXZ(2DH<YlwgeCDTt|D5stb*i9`kzVxpIDLzj$)KseC*IAQ_Q5Hdw>A{rWfqdQa%Zw9a+nz}F?O@YMd;w>65{^8d!2~3#*f1x{^2F5=vpf5#yBkm!IBSAtJ20WxO#ee95P02!%c*%m}O}*h451s#*FiArb5KNcoWrP80dar>g<0gqPqHx`giBfk$hHaBDYjpgoH#s>q{^Oc3A%Mv_TTyP5F%BA`rd;TeD8i`39aqOeL=n|+BQO_?$B8Z&MBIT$bm`?L(Owi4qgVsxTp2NqX<5O~J?{tb{7L)t`HMD!DAhIYzUsd`ZC_q_z4qkN!=W@vFVRa(3JXY@#{iRy9^pG!Vx;IOQQ&!f7hX!LmY_&vUE_kADx!cQx74-e&pmB{O2MW~Wj5Ku6iNzrm~BnDsggo);4(ap#6lSr$BjAT1Y?VE2J{8T*5Yqq*R`no)Bt>9$!-x8^)gNqKEXqyB&ak77=YD(gMH`s_i*K140>=5M;GJK1ed_ck-MPUG$rL!`;Pl&GV><A!Jv7zUoXZEzxvmc!DxtTPYy`hip&O6|Js}4lnKsx(do=Ooz8)o6YuqO)_phi&6JZD2c(CiVb9OSPY;MAU}jVAV%8l@t^D@~CZxiTb>_-@I~%|D2E(cUwh%+-^cf<^d>ooT7|zDtWHP?I_9p(Ucj;Xl1qbI{`d;6^-Wp6x??#j_aOpjT6a0IIe}%+8E#~daf+^FQ!ADUNIobDZ9~gfK)X8ZJ41eK!B7-HnrDMc%yp%-IW~ylO=%o~Q3ih#A26pqXIXD#~aDEOv!B+73bJhMPGL-1xaLJ}kQ?2+<b>*q?7&yIy0rs&4i9ESTu*vDI)6UTwu9Dbr5Vpmv-7EGdb&s;OW1d?Qu@EbjXU5shRhD-1Y;tb;&v|M;eUlgL{aIDkwy1(|p`ZonBF}@gA9hl4#3}f0g<Ot(&Nd6<)tAOoPntUpW*zn%@;#D^>>#igQ>O^nrYp=Y$=U9g-0t9F<`4S=Z`j-^u8W-EqyTTGUsH@WH;pNMH{jaYX+L{3rNO1&Y#1&vJ0E8^9BjlG3wnn|MDpLQXA3Hc(sEsZxOwc(2?G0Zp8Ym$dBAb?p?&8Fne7;x)bUV^Nf<J|DB{XIcDBnn(@v(qANH=_ji<A#QQvQEikokS9Q3^fM)Og#wUY+(m?_o$m{V+(EsM8iy)Q{@z>Y-f*rHdYvJ6^b!=D}xr(}T%$mWOQrD<i=7ErGSnK~&i6Kgc@cU42#$osOo$y#Z;vh@x`yv}@YL8q13NWYepHxH<&S}rLoX{xWo9?vUg?dIH_vnZ;um@SA-WfH<6kvwxIA9}DX5>=sEw2{JRkJ_S~!T+NKQ!Ld=J~ZtA8bV5Vk&?Fi^=>3?{&_-rWCJhqSIMISd+ijuB)CECk7W*jTG)3O0)MQUpQ>u=b|eMm`{-|9ikzbXPjds+15=6rsuYkF->i|*94Ti(ok{_5os>A?>|fx<oR|Q+9w}4R9iBZl?d(egwPSom76{sc@#1c*VBMHBt=~x}6v2cWI&)4jh&<25n(!@j?&tHeAj58*9&S`Y)(~I?o!^u$1ze{5j|r}()OO2m7@Kt{+c@&g`F8J*8?u5`95}$Wk3rQNE@>bZ95+&-IaFb>smu@KS?er9Y@3$~>u%rg*_Qm5dA#rcA9y@J#qSV!ty7hiUR>s_`YzVq*9*31h3%cewtb$Y2ZieU`aOT8oK<=%ob&gP+23uJ$huk>Jeyl3JWjY(Fg(<8_12I72VGZAr?&zFui?>*s^gqTs|UgDNa+l?eVf<3?zsFF2RbxFG(?mrjYsWtFF|k@Dph(9XKsu3l3ji1*+R*i%udX$BCUPxCMCZXO>g5e&dJ|8aiyuXc3X7|PM^Q{VzbM@SiRXTcRQ>1H>Q`DD-zfnxT9umJHUx1GEJ>U$GF}!+I${}kcLI(+6VXa!Z*EN9A~$0P7Nv_8h-&o`gPCF7XSb'}, 'GposKeygenEncryptedSignerPort.java': {'sha256': 'a31d6b11282526ff7a95c685e83e7f0b61cdc9e95e2fffa68c0f2cc3673e0939', 'body': 'ABzY8000000{^X8ZByIE7XHq!Sp1>LsVxj8qzz3v##X2YV|#4VG(#EBBCX9{WJz~-1#v0=z2~gnWr-A8O(uz@J!j8zUZ357+IMuti0!Y<Rp3kWj&0WTjtQ6Eob2rIb>Is{{zvbr>2cpY-6(b%E|*N4Y<=t9Qc?HKhHsK7v*$b9TUkQ*qH8Ped-Y3aih2$ePA~c`w^uH?%gj&kSKYTE_wL3)^)`CJgsR(`Ps#S<fO*gAph^jT6DrW=Oa2w@nJ}^DQi4p$GRf>vaJ4bdn8yTlXYp_AtIaC*2o-nDt`Kx1D?SW;o4O2wwEyPK4tYb)CgT}7XB*H>+8>Ga`(QR7jLz_tBPfRr_lMjirx;y~cR&@t;Vx`XP_v0TX5-6g&uWiH!!M-Q9rXwO?%X;dp07xdf+ET%wqR7T7GYntRlXphWF!#26Y97U$Rnv$P8oG1EZ{5dQCC}eZhbj`^^gff-7?TYZP3p>k2z><4|Rh^2mmVR`yME>JX>r6#hg>f*f2ODg8e__f=R7n`~dLwBpAT%xgSb*ljsY=8<*RJx|~YX21<#|gyKtX0|GMpwc9>?du);sy9d8WzVak2BHhV3q6!4}6zb*oxOxqL2~J%^hT0k+!<U=JdvFnPSZpGhocCr2hXnJ3a7i8@#)^5`9Sy0V-asJopp4Liy}rlD$okwOYu{n*&T*&HA_0~1!52;&9IKd}sYXrQ)6gLaT=b-$x*#%DF-#aLHpBrp+2GKPNqVptP+nZl=3uVNU>%PlKfeV-;g4jV<ci-zSQ3w8EK}qyG8)ebC6aou>`(Yg(V2h&)$H%Y{$A=}+b#egXV6z5tSjcFL7ah`nV4YeJnj&9605;GDisIUlZ)=}3v2Y7H5^YY@_`(54v)ZE{m=L0;PA(jg7~vr8BOx|v{SVm_MEG0NGa+}VwW4(8z2Dcwh3+){(~fGmBu#X!<WR+Ey(0@wpri!03O?p5lQ~_7uiidPuVJTslcE5Yl~$4$sCP8jfcbW=f!X^I-fP0=?3`d{fWmONL}AB8j~1Nk}}}DAXFsupkHuk=Fq7c&68B^4K#8<jQ>b*Yh)wh@47BFc^Lu71QaCFW5FtfuH{Xac`I<%&*bneA}+lANRB!`9T)Mu8k2;CgD5Sb*Ej_@_+;}(#}i?dXNY+@|FrnggkAg0hB6bzwqf{~zIQ?0r7zaZ8K57Ht-)nZt;u*gua&>_)-(vv@3=XX2W<92C62by$Y!qjAZQTzyjcPtXE1sSaHCuG8|?^)>l*q$Y;82Jx5cEnV#+|tlFt2o(oHI5f#0#8K@r964B`yUi%W&wCmS+^I?(UOBMYs7&cw{EtU+B_essup-)Y0I^6%T^;F^5+K=%Id_L`;4%K?_RP}q|Qbu=kW+YdJ5rQRg!pgEN#g!sf#fX$6%_WtPXRV<8so9<X#@$@W8D2*d5jUsYg85P+6u}QBgqImndGAaUr8XyMxn%M8Pil)Y9N1^HLA*lF=$p5Gg+J6dc;N8PichX*-0<@EY`vx|_R46<xmo0mWW{+F$c6rlv1-7E@*Cd_XCea4*kco%Oy^lsRf$hYY0a=7{!5QBodc>q-cA{rOyg>7n^cR@4VnTC~R%NfiM{9#ojk$^aJl21s`BLenCLzw`&Xxy<-<)r|3Cl5oa#2?rXnhl_b~k1-g%2;EU6<aS2lPdIr4Tc{yLN>M{KLM5vDCm*O8bho|LnAXYF|GdwvIYa4V<)Fj@iw*Et5BX;Y|=<g8230@e#<r+~5l&!VnitJKII3DK+09++m(Vs$a%a$rcJpPz|PvMwD`=o=;S1j1=NXEpPv^z`9=Uo|JpV$ydul&>vMPgt=wpa}=A37rJge4n2uvLFlCpNnPAe2y;Olj>!oX5LTnv{1*%jb?T!J6`--Q4{N{F6<xtEyOCdBZq096J6VTP>Ej&^bq2g1xxPNvqCI80$h>>z`T--+u9?B{G>*GZ-RG<oZLP?Tedd(O&_%!4KDYpqsJ!;Z_gw}@wCDtd-<RMZ_8eEu3@dQ_T(>Muih`*HnPNXJiDBU4NfC!F-lCP$*nAxu?rW-rC*{}_nVf;Qhj=bf71X|1?kA<8n7KU{l=wB?Y)}tMAUcH`$v$~_t;E~aqbi<k`QEJjq5r@{k4k1lw;JYjJf1fzoLf0?Dwqav*WT3X&aDNUspA@x1R>}|mnO+w(!dcG$}$WBm*aU>#hFDEUzgZx)^DOEx(gS2PW^bUxE(U7PNHsdg=Ex9KdWUa{B^_>jD~n<M-R-k3SyPjj1nO`sR5^bRO+Q^VwhR_d;{|K9h&)hI+$Cvtn7){IHrk_Q4yB>uUT>YOwiPI#TZU>(=k|D+cTnMN>qm|yN>%7EkrA_l1cZ?v&DMHRWZm!X<EURI<vZaMn%%}DmA2ise*y)lYQ0zE9LX`UQ$sY!3itMabY}+#zYu~0!%@fk8Slu1Fp&rQ^$DH$iMnX-o37=cEu`OLq8+7A9||xP=qFIO=L9Ss&lP}a^4v5*KsAmz^B~7o>B7dm4o5}n&Li9fI*kg+;<C8awLf@h)xEkzl>fSTsK?VpsT~{_&+~fSC@K0?g-@yZ{EV2>Pe7;3;gaK`K2g$3|@I3rC!nU*+we1HvLeUdVsh9I=NR~Oa`No)n5$y)@VMMe_2erv)Q6Sz9%tGm^PO|@cgu?=tDr~VK|hV5MGhoNZ*Ct4XwfRv(^Cu3Mj9>f>5_IyUUGll{FQNZpx~#F(E3jolXb+Gi&kdc-U`L`vhpPGL8-^s_|*(Z@boVXY3gO00'}, 'GPOS_GPOSKEY1_JvmBridgeFixture.java': {'sha256': '4bc3f9b7a470f683d412823f87cde04fbc9e2d8f60474ecdab0da936cfd656a3', 'body': 'ABzY8000000{@Lv-*ehH5Ps*c*zi)53u=;?>%(PuaKKH{P+($unM|+42zxPVWXY9eQeT_@{Z=**^6MsgFvi;b_S@ZWx8TVw&kz!wv#ijT-C~vVTQri-Pg*UJ7uq=Z&R3i%q1i%6WFP5aPhP&8aJPKrDt26@+@#|I)wpm%tH*{GlhO!RvCn8NaT<sWt$S=!Iw4tT46p197ek$JiA4MT{(cMg;cPOFVW1V|1VcX8hC6Mlzra??Ezyd95yqnkrsr4V>+m|fflI8;P}P2y(ajN{TA|bhGLJUUXhCTQi9zlVxPtMWLIVWPV60>Xcf_BJgt8)~nsO=8bZuD_QeX<HuvB3_m+0XfdivZ{^xa_MnVqa%ATO<h6eUs^;ean3eI#TjROY$7Zx!WSiUbxyaS4g!*4C_N8|t%9tNhf6G{cYLrz;J@uNKf*`&q{w{j9V|A?HE`u``7I^&4=L*$%j+(RUW2p9$8TT6_B=77%zNCQ)T>341*_T04NkJGh_>GA=`tl{qT6g$UY~B1qgR!$am^@JC61(st)$8_8?Qn?SFAWqMHu{(AUr$H>#!s};$F9c=Ida_hkF->|uft9-60^Py0;^<`&^;Lls=7e=gn-yidTk$JM@hH6Q|nE1~0pzZt8jc-QN^Jsd}?^27p$A`xsx})*58%O=CXu8*CPWQ>NmUr+RZBC<F7Ow!FhW*Pglec4%()(V<+OP?loGZ%pv<^UeAno=*l~O*~JL=J|M<rXE?Ev|`u?34%VyePn+Mot)GR$bUVv#A*fuG0r!KOk7JIU>k+=@V#t|%Qvqk=PoR?8KVp6W3s9e4faBB&#_erZ1eX;e^8XV73B)chH4Se}t1F+4he=WB{lDZ^<r8%5VoaO29-7&C%oqz>gI$z<~7ba>I9g~N+5?zQ2MCJ>i`+qZl7qpRsGJ`a!o{P2L0pmAa$5)xs&<aG50ym~2YWipFKe@DadB$_oT4R#B4-)s~4w9$UT>SpgXqUb=gfc;jN!E0p<=9R+^96sT=>$+|JyMGSf{g2&)HlCT@x0>gD>py$iIcUiS000'}, '__native_runner.py': {'sha256': '57c228664a5e00cd154add54c4540dc336d35d26a9e970e105f70a66f19cf8b6', 'body': 'ABzY8000000{^XAdw1H%lK-Di(c|n{!9<An%QMV97~_PA0~{M??`$Tk(?~6&Ymm5-AoiU*-+h18-4ep!#It8PC$ZFzs_J@Iwch+t*~U?2;Rh8F?AYchS%yKQaCUa~ZZ^GT6?Pd058{bk^F<i(B#fTU*>o~ut{-p0m@ig>(ZUa--)gM<3kyBZcYMBLgTReK-(`c@2ezwMb`6$@II#+ao6+EsU5u`#HzRg;J342RkZq#S-8zXM29@d8KtwF|?*l)$XTTi)!~(1URf73Jobc6((@HrUh~#S+J^WO_^E*Fzzg?)+89equJh>6~38=G;lhA!)k+}EcB$7}pHedQN0J~x%@L!Oup4dOPeC2z-a0@HGD2D-tmOKhX9J6Q}#4HY10%KqOWXU}KAlQb-G3an(#sindPeHO2iSH2kY|Rr9fg=_hCxvY+VirdJy&r%_i>E}CH+~QZS27WRw~-@EhVATX{P${|Eh68&7ZU6$baH&X*!nBCJP*TFY!z;{0h45M56I+p#m9|^)_xLW1cwxl+(|T;J&h@=ouzOdAfM6WMmPy5QpB(%5`q;KQ<H-kfLw>JWK`+A0Jb{ePDH}BGyYY;{b3|XZLELr9nUXHxlmCGHVT~RX#?mN+<Dk;^zwJmF~GPNK{kI2dPOt~qa<Ae&e^FB+Q07B7m{aJ{$sL@gkA*k#+8MGGwjMWt6RlzWM-oe{^RlJHt|>4C>cb-i^4UtZEs6}ZJYV)4ak6Sf-sTV6c^H==zhbaSfuYu9xqq^B7OZw90uug7%R9Np3ssM=nSvvk|=`{FNvz`ZM(pM9Oz{_l8E)j^H<sWfBEXQ@P^Hlp7DE5Rs>~$4UpWW;wfdzj2%)E{w9enb~$B}>6~phF4P#hvXT~J6=vhfE$g#C3JgEv6{0uJnbGQap6GU}y()e!w<+2U*KN1>qSNZs>b>@&*Yn!#PQBN49k<QftyZ&LbvoQz;J=#d8s>9!uTUaF+-UaPZl|*loko}QF7I@DZQkfMY8@_G-EOnpt-B4+=`N}r&uux}t$Uqr55q07=m^(I5r1DD2^(+J-1eeYt9R?IdfW3lyw`FFR<|KKUUku~Ij++ay_TqZp2yo=r|Q)mr_t^-M77uGW!S#2*o3aRa2j53(c#Tb)oXVfZj&%Kyl%&FMYRd$^+et6dhKen(-e-&7gd+{8g0h|@4<!?-6<0x_zvd)%Uho7HF;N58^9&%?Ro>8Y;>yCMz>vSE^36xtylS?*=@AkMcu189RWJr=kW8!CgC?7r_;sRUEWyK>Wyxz2T?d}&Uw?RLime%tJbK2S&*9RcuuRf5Zqm~nr^q*>piFcz-$SAz0>uoJ*Zv{z<LY3Z~@78T2;?+p#xrzS8MgU*YW_j+iXJkZqF6HPTj4xoL&>~|18V~!w-XZBdEOLglp>_ieN$E*6{ujf`p~LsB+g};X)XUy<rpa)r6l65wgf{!n68oL7_`Pf7$imqT03!_+vxF_H1xVHYMd=zWr@7e?OX!hh<Ea>(zR@3_~p6j)pg*`45KNG`JbQAAcIXwDAHo-_1_!EjTL#EOwiOo8suv5gYPd<ihczP*y0o!h^5jMRH1dVhIe|jaitgx7x*$oRDFV+?85wg$SfYBU%_G#$)EG-SqRqh%L4rf-UnAriv@RUby_6c^3SHTZFkc+9i`M45PH)BvD(+{}i!X;fw@KAi%^@Ji7ipG7AtRsdmL0!LsOtf$P(;Oy-2H&;Wf8*+Igx$vqmR2(eHck?R#OKiGv2q6lxkGue+OLx$9!AQ8cnj*@ox(4R-!6hS27?J5DM_O97N%251_e53eSk}P;61`x<Epp9>2ED5*CW}8Szi2mX+eI$hVS4yeRp_Ms-!e=RV5aH~HKCAAJ^@g&mIB`W3owFSh9N<qVXFv>JBmA$CjtFNNW*JPG!i9`QF~Y$n@^|F-!7w5UnZ^lz8T0A%+P)f$ukUU~w!z*iWuOz&DL+@gluA~>*8);RK2j`|^0N5;iTVd8$|D|6J`JwNm-g-W-DEH)?01vV-)E!Yd~|vJn>`o~M>9Mc2Rfq=DESgA>`f%Rm4ClXifQ`ARgPuDfoQps++g>lS|q)qA)T+u<X?v#;0y>FJ#q-OP7jE_h=%up9Nav_GF0T1TPv%I>ekn#?<|WN4Gh8fIKI6dPu|%$9GUs_#{Tv4gDu%jY}P9e*{VV2j$rw*O;Ro9K@KLDH&d`~c0HIQ75`}eI=C?oASh<gX4j7n_9FIAM&SDN?q)c$Z>H0^-bq}F#A<IH#4E}aEZF-xF6K_YAsdkxD%kOyA)7tTQYlDL<XHT)Uira;9+n=eL<*83G!Og+MTJ9RiG_n38z=cVm=E9YwG~7tCEcHd-juLk5%$g3h3jM4Yd%*b?i0s8n$K8}lgP!*`10K-JtQ4!e-y3u<WH2+dnk774I&Z_xh4fEf_p1eZOPtCrXxAKQ(z>svh^08Kq#sjXb5Z;fo>;sSct+9g-4%#Mx=xb^CJ{n_aZ48sp`F-ejFJ%#Y^+I&~>F;&!kG8h3K%B@L|PL#n8%Lj@<_Wcr;H!sa*T33yRh@B>7GRM(N95XF)1S8my<dq&&Q&|Cz=rRl&sJ$qyo&gJEB0%cMJ-ijlH9uB3D}TIr+AQA~DvRr7GwbJfoMHW?500KtsPcTqnJw2*v8{$3Z)k1%Ux*spyi`kby9m9-zoNR1BhDpl0+#irmQvj<a!njlq0&jr_^ATp;=3-C6zk;n|@?BD8T^!MR)`utxv)5-O3CaZ?+YBiUiVA69X6wig>d^ISxBD{dGzOhZba#y7*&>g|o`xC2o>uUrLR@Ah;HGU7$69lOHb~pf4_}_>huLv|0tgpDgVhaJ0A?8x?L<QPl@|$cVK(~05_#TRQ6^CWTE=^3SvJCbJ1u-f+kO?D(HdCKLWf$j+uU0QKCrs+osP4tSm$Bo4A1|#v6VvL_nhPo~dGvJYqZXs4P>~MjKlTmEjLWX9#>!dDD`!~CU_9c9%%UX2-4w!}=hV^ZOXbNXO9zvdvs{O6u^M(#8B2ChQY(lbw5DR{cjKpY##%p6D8p9Kf3|nw^tGRrWrVQ@x{3SbPc(?qTPTvuj>P6IjW3*v@uRT^<Okq%-2a?Hdrf70Y}v=VUsLG54Cgfg?B&g`h-+VR43H`F=QJ}i%Bh{<`EGs%L&KP}G0YtMFoH5s^Vs}RG4V@Iv{KV8zM&pn(a0KTx_72Ly3}6XFGFgyfug!O$#{z1{sDn0EfBMLy0H89=?#-~Ek`K~%30cwG>`jWPAqtYoGvo{XLfgSJs#S~R|mKKqO_9Fy!@|fxmW)3w)7u{sp+$jt;1eTJbio)7WvLepu^G4+`fH3Kuy*!0;&h7U;bz}|NJgoorEmlo{BlrB`Y(Wlxg7f??w|lD=uw~`erm7jc0RPXCgU%OF$-xsGoyu-ACbeQ>>ND416|}ZACgDR&dsRWypKyL2QF?YL<R5o*yLLd64rS(LS1d8eLCkqZ3rWq-k2kU_m01wY*3T=~O2?2M|<}N7YBs0k2HnF?F<XP$W-;krNB`%zp7cAIZl~jm6Bj5=y6+=5U$Mn+UlrwR%R0Zu^$wgx?DbGsbCae}yr9%MYD!L54(Wn5kGzrBu)<Gd*$sI3VrIk#1w~Sz1ja0GuFYjT4)~!G9tgbUL!qq`Uz-GrJjo8qASW&j(1X-%qbEUse*;Jk_0A?XYDJUb`n111TL$>uEX`dBnVd2fiobL^EA?`9JDW>v6p@j@GKIL`l^!jGzC8RVeZi|HGhvR<o*S`yA&?<~V16`=#)6x}9Np5TENDq<^+dlFfOg6617h7;2iXL68*$a+GOV7I{`cmf$=<H2pImeyf{fZ}EJV<}~M;kRe6ev)a-41O-a}tZG%QTKRH1p(Yn)ZfCy~*w1uJLdkr#XYB{K?!%|_X!Y(MT*4z%4bNsP1O?(jl_LA{*=i`ESoPJ_mhN?@_aCxp$I8qNW!<H(n)Zm6JXUA%_$n5J;^#`r%3qKW8l<MrGRjP3+dwLTtHqnXLWLeq7?W-w7*ywxQH6$??!a3)#cG)86Gq2|nad_mm=gB+0dcjgB>>2E8H~${hsSfr#*`7B_pgJ&Y+kpKK-!b(+`hOQU(a(#*P3E4xJx?UKRTtmUBhV@dVYV@FC`tbo)d9K#ckg>%k=IHYDd;}h)LS|SzZl|+R25-O#`YT-r1MqTj<H);(8<xH~xkT$gVx*p%~>cYXk%t9FW92NqTSBgL0K+TZ=A6(}wV2*vu)4etSVr_WdQJ?BTy=PEYjCoCx2rk*?dJ>!M8SIAsRvEa&iD9t<zD2Oc~nOZl*(_N+1#kdlikLM!!Nq*;^8G{AV@dy@KfTJcf}&3rHQij3<;Hp|3Na&F0~J;Jy{-D??p;afv>aV$@jW9fnEecSMI^v9a9<%igy$f6$0$<qb_$(Vf@-Xaj5v@@)d)eprgLx(IiOi>D($#TvOSwHA7Ryql2S1W62Ac>|!B1txqXe%ULyZVc>CxJEo(()Ib1q>3o`%6leHV==z#PsTFJRA?MWw&;817BfJ@8+|+`D?5ym5Y|8jINnQkv_=!bRT`QPZB6eEajS5)cgHE>Z|m;k0&NxYRnMRMYITGB`+vwkdz$}C2`8YV;4u$2RXjVkJy`<oI(NVPy&Huzl?03sk@K!-{T);-ajZ`WvRbms?#3HhTzcMJw-Vx!=<03!7LHCR^eCbYxVn-X~Dq{=XVfX)|kuM?aEJr(K#OP>Id|HBDSLHWm{?jVV21RL$KeAB)8kl3*D;WUH$hGokwY=Isz3f;~a*@H!(E6hoSLZ4EeHXSC=tPoxNv&s>>)hoKCLBHy=mehzYrGO4tca-lb$`dJNvk^i*YyB$0e$!2{ukow&b-4~{k5Bi%I)VopL<qdjE8*Bg30^pVoQ^ydWDfBTy&vTLQqvX7(laPw%525uT(Rfi4Qes~OOnywKpRf??PSbpGzE1&N5j@ysA57$rE%IiY~!Xn)J=J&Ja=Cd{Z{>eo9{G>srNYf_Z!k7;}&PF#-fur>}qe{-n#Ve#{+SuGTB)GpiXh{73cq7g4FE6^KZ-iT|_nNZYCEO4Fs;SS5lK<Dya6X<+<elGNwt(~lCasE*&O6}Kwce#Z9>#m%x@AxK58{mLJBe{_P{oQvr%h3e<T5sdm*Mnsl%=INqxoPw0kx;9Ob4|kwx6=nI_MbJyFaBLJ?RFMtoeRolPMcdP$OPnpMsn7*tWVdxA)Bgd$V028#B(y#~$z9)$P<+jdOV!Z0s7jA?2GIrxFJx1>;=(HPyTAgxdf-g60?1#Hp=mr+~h@v%|;+BW!S<zMlh5sV$~)A3;gh+)h9K(i4BGj`$jjQ=>)szeO$iP^^a4PN$?lFo<Fi_0un;tU+|YMGBnE<ap5)u@m|7i-f+RK8nja)~X3pPQra>dG9?@zlC1<WreQZVk3{!;;w6Rjjjj-QX(zWg$@ORe{Oy9f|A)wvD);FQTmZo*1XkUN@-<yn>uThT;IW!Uckuv83lc&Z)aHUW<*}SvtlS208NC`%HNl<SR^Hl2+-rc#wPy|zF1$uB>9HA%sh(p(V0cXR$M%|wUC{5+G?p&*~b@L`}>`5+(I4SD@vgGJC2g+OK;Gx>)UD}zdn)I`4k)IGliF_&fC81$e0E^Kjw{d^0U}nGL0a#<E=v<Uf9lxqqx%M^JnSEmo#hn+p21z0A|}Z1qRzjXs~TkW!u*AK!14f6enU0y-12m(MyH@1$-sAghDF-00'}}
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
