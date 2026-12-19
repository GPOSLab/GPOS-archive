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

EMBEDDED = {'recovered_qualified/KeyCreator.java': {'sha256': '57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd', 'body': 'ABzY8000000{^{Qad+Fc5&z$x0@2%6DwY`8O|rGF+ovd6>czJFtR!8Qm-fLVBq63qjsR^dslWT~0FVShQn5R4dM}PdfOm(x!`<%=NNI3Mmy86-+Fz!L@GseBO)ps%(Tjtf9llPJOp+v9`WHza2b+Kj88M%Vc+bCiHX8Z=gg>Wr%?>)}1}u~Qr+|J6nE#J}!VBL`;1OT&fJ!z=;w$*YvU?G@`qm=xBIi-KjX;vJjLIbQfth5nobzRTr}-7r+M6ZAg2E?yMSY(5FE)~mvy5(z;xw0YnK8OP=$tgmWyh>Fl`H=RUmgL|r6s8v6fDRyE;s&bwmGBxE2FPitQXTgZ4RTXWB7y#0sirlFPV@XbLRMkozpl>)*Vxn2`!Uto8~x3eQGXw<SXromVpV4SRB%<W$0x)spBMocUlJC@HP8a62s8Wg2yx>K}3Zhpsoqn3p7T)>=5_}NhJ@6J?ET>Jd$P{KYH*2?Ec{+VR4XcQpv)z%RubyA2_qX9eBJXG~!frj0Kf)<}14Y?0Gd$v-S)t{7(#OB+Fkw5j-n}@3L=+iXXY+!gs_Zhnm_!bEcvT<BrJXctc#6YjLmMxZTlzZM_ytju?%{$iORBlco{U<VlR-$6f<p5YHJVhleE2qo@xeWyv*(*)=(eBDSQ_I9ujx*xJ*ZfTcL!>rG+XWiXT3Tu2Ob{9eD3*GQt)UT5dS$lB}sGC5AJSvH}9dD_$b^V#f8zosPo_!&zh8nAH`dA$$6(&6XP@Vk$@y#eVBd;QwzufyHnhr55mAzK(+wD7_GmvZIx$&cjesINp5zQ`|x64e_G@NtdY*Gc_A_V1>)w*nL<37ASqBCiwpCP9$`0xSvnl1o7r$sP2XF_~vE>0v$^_Q)<VUS&Mv$>Ya*>SHob@+@G4W0=e|wSog|(g=4eIl*l94Y1CEDkBiu*E9yf$s$Uw{ese2`S|V8fTURx=7FLY<U%IlW<b~ttOa-BHH0cA2!uOef{SHDKw40)AnB%{IQ!*vdj8wbv*VXOc>@9^akMc@W1-$mgn~dcu0jHNbvB#7p1$9MM^`L@JX8qyq$}8zg1>-Fo~K`pI<G*fpq9OdjXRDMcL_j3k=P!43Sl2O`Upq*w!mY8IAWnU43h)RHXuqz_!*F3MKf4&3N}es890U6GlG;m#9FFxaioq!8`LT?1F}CLd+@J^zCn)1FN&>Fm)G?JBwaq6778`ysj2BJE4oA+A;fi(h2^sgMW%SXb)^_gED}W^Ccpn~Q#R2CW6e_-YQ)DnLz_r_#HQ1CoZ;&MtO^1kn%dwz4p|D20-tG4$~4GIkTrw`!f3D}7Yz9AD(%n!L!R%(Qw>>s_V1iV!mH`jQRe-{#<*(>S_tn7TocOpcalM1#yzez+8EDRkN`f1(Bw{V150Cq%r?&EwwQH#eoZysLc-dATKN9i^!#LeIz4?uAVk`0!H+G+%OnOej?)9mq>)#M;NqKx8S2z+HJI;i$SVoDr0Q#GxVEhr--O8WcO!Z^a=E)c(^flF9<xP4hv9aiz9vM&1;~>pB;e@^>$)58v1=$n#ENTIgtR9Um7)O;MJ#jltm2|xh83W7B8psx!ktw*)uRI9nZ35)(KdUl9MvZyXE8{!vUV%Ya`;|ED=oDWwT#n3<hBC<jV;d<sx~DYU`2qj0UpgxkKYrzq&!AM1}dMSDTXPJ5rgQ|36Y|pW*M5ye;yCP)P4~N0w{oyP8m*y0FopNkj>fa$s9@q4hfB|lWcQP5Ui}MgXL$IB?NIGt`N`<EMG+`H5fBk2cfx4h6-XKY|PUrp%8{;D-Np1s16KLAgPYzRrme2oM-Z*R@%6RVf3>}V}CS5cz1HN=-PShk@Xz=0l|t1PebAlx;z+u{IWlII=b!k+cIW{XcmjcD~~$fsn~lz@jh^0U~%&0`O^;8_e=L(`L5m>&~1!pZhl+Y?}Q6c*`nM9m<eGbIuYi>!fR_e(0E8%RJiSVBac<)sQjoiQ#3PP(On^zh*67Q{*uWf*pf637@!Wdd)$21q@`2~bs2034;9qbZ1VJ4`n8<nP`-sN3HBsj(U3ZtRlW&o<1FmAu)e=#UR!#HO}fYh*az%kLJ3$Yq-(l_I0_Z0VeE)n`&Bh(rZHe3UGV*&x8jdFnlV)KrKt+QV_V|zBQxf&s5k**Oe2PP3g-47V9lpVSqy>&eAlW)^CijSuqawUlo-;ak)uuIPKg_VLgUM$Wen3)*FkY=-KA>BgQ_@ISkoB%%}jm>HT-fuJAFl7&SvM|7dujCn>80Inlv=i=t@En&aWT_;a6o-*ffY3m5|%~+lpVcj8+h_#?6XboW!%ZbF)>Gg(KxzIj390o-Kk!$?0<5jR1;&mR|s3Mosj)CBu$Lwx9tx&G~#>zVaZpeH)8B#crvIw&>7BxNVr#S*9`wSi);8Kd?K#HFH2klL`6)VFSGA-EE<Yo};dQtAcUTNfPE!4jan9;PTiszUpECq&=TbX78rw?-j&SQH;kq<`_th!R3I&iG=410I#bdB&8fJLzZYZm(nSyyJ|!k<#E#x!dF4H*vR^JL^h0Oh?lk&^bH2*5D2&mHT%yDiN_gRL)3+5j|m`iMy``Qf+8_Wf=dt^#908E1BiVEJJo?jK(U4#*$o#`HF5Ob&XRn&f>#&(iWzovfj!g!d*$FYeiLIGll}mU{Oi67WIe!~05`6=T!Afn&0tp8bk3LKXo>YA81*4sS|95Gtjshnfqj)Pz!^EHy5Z7Fy_n2E4JilY{R9j@+%P#*nzKDw92iuK%|nRz5nnLL*N#J|WhozehXg=0*ZI^8pu-m%ug$Tyg;HD_Rjp4n7Hpx8;W{X(o5Ep$gka}!bsXmININK2L9~rRo`x8Mb#Y&|YKx95Hen&IUG4QyG6Xw9bBY17AWj!d`g0IBq**x8zlHyH{@ZvyIXZH6Qb0XL^HB50Ki-{SSC>Y$NghO}_|fE)X5Zb_*w%ahPkok&((pFUsd#h*+WT)y<4Ov^2Q<d`3Jf5`lpTe}=IrVe;Kwevm7tyV`fV#{tIn*z;?^$zdo`d8)`ll)=cs_WrWo72Ry|pK{*a~GyE$F8-JOr9+?;uT5BeVgOB-Ny!b{UC2$PtZ?wC0$O-<*<z)JgAv`(R{66;+~t7{di<KnyYtPHKzMo`+_N~(2%Ol)mAuejGS#h?MURQ?{QuWJZJ>wH}RZH<h|?nja>Y0N(>>RZnM?DHSoI@MvWdx~3cnpaZVeT3?1)kbI)^bZ^W6xFI~NSQjdI@9ct-PUc<%AM@OeCI@<(uj3sf@JzX?Uwe4ot)h39AsI3J8TTr^Ny2k$`@6l;b4`|%tH`1Fp@O6g3dYeSy~L#H)bYy_Tq|L7})xQmx`Y?p^EDj_^|j6rNx^`&(1V2je}=JOB)|}^No;f?Sq~GuBo?AVB>JChlk|(=$Je<fA>bC(XmA?z=n4idZk3~r{nX1c6gU7Qw2J{VI;JTQCxabXV*rw;+fZ*oF3w-wRU&#g27DvwzrFVJUN`y3{zeBAp+8=K9s>mPx;*2+y7f>CAE}l%%7c3En-_PN|6imzb3zBW-~#>DvD_F2HG?O)YZU@prcfPrG{2&SE!2MU5e0l!Kwk7n)fEuQoNF@j)^t49Tljx^0wP(UJEa$cVM(=M9}N88E=R6Hl%M++RlI1K`i@(5Hs!5<oXn$Ix4#NV@{qLnyjBiqt+}PeE9eU*Kuo+h3cp*PK$#9s1+e}mnR5<#R3A)RdsIya<=j)pNy{(9@@kp@?NP9gTxns1{7FHx*->A#nk~VX}wSPjesJTrr_#}1=z@K`6g;=CG{^nW%MFqnuNKXp`D~Y<ZW&DqE68~p1JtYs(5v_rump_4FJN*Mc53wAcTJD8U(A&-m&#|rhqaYz*GlMfG-$<bd)Qa85<@km;zL}KnIfyf+%RZJSPI36Ub+mEcEZv;x3D!`?R@D`LMmIt+mzPqEEXNu^O7nsa2QMjF}!{>Fm{IjpBmX7L00e10Y<<Y|x;cJY%TMCs3;l88Qcb0%TZF(0TpTq3pj`P>Hz>_u3JrT774&qUB>QO0;mPg?0;CMgiN3nDUlM3)r+TAURt{cRED-uC!K(`<!SO-m-SszMTut7{o8{j_|m7g~?uUTaMU@XiXRiRXGPPUoY?6svi$hdwpNeE^B%SlS#<JTC&n&7I}KbZVFUrKlh$LwO+wKq0$gG?s7)HH&WF-8A$m6w!t)}H1Od)2)lO8Hz2(~kM?hR14HRAWOTDw^qV*HkeEy~9k2A0+nxUa0wyZ8O)dZc'}, 'recovered_original/DonkeyEncryptedBackup.java': {'sha256': '349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc', 'body': 'ABzY8000000{_)m|8v?l6#t#S;w?XHrUi%O+TLzic4xp%SQ}u0Ztd-QoMH>mY9v>Zldv}b`<^U=zhFw%+wC^rC4lwxzJByRl425kAPWkCSh<T>DE9+hugC`~BXV=rXs}f*q=rApEpa&$Zg;I|H<{0=JgXfW$*^uHSQ4qIb|;$fkjSuSf2*>jqCp~=Ub`2RQ%Ryp_S?S?Xsnswd&IA(QW!&@EvV9aWKv!98qJGUStQXcay==@y6n!q8_0F6h1+BCvJ%vG4An}iU(xkT5@;dU^-?OPfqT)r8WTxYR8u*@7hez^cYRcOKxk{)$~BIkJZZoa=#Pf4{CDu$>q0Dr7J401m<tI6f{0PB+lqy>O?j$|hH!%jNMZy4*Mwo-UDRR}4aFTunkXZ(2DH<YlwgeCDTt|D5stb*i9`kzVxpIDLzj$)KseC*IAQ_Q5Hdw>A{rWfqdQa%Zw9a+nz}F?O@YMd;w>65{^8d!2~3#*f1x{^2F5=vpf5#yBkm!IBSAtJ20WxO#ee95P02!%c*%m}O}*h451s#*FiArb5KNcoWrP80dar>g<0gqPqHx`giBfk$hHaBDYjpgoH#s>q{^Oc3A%Mv_TTyP5F%BA`rd;TeD8i`39aqOeL=n|+BQO_?$B8Z&MBIT$bm`?L(Owi4qgVsxTp2NqX<5O~J?{tb{7L)t`HMD!DAhIYzUsd`ZC_q_z4qkN!=W@vFVRa(3JXY@#{iRy9^pG!Vx;IOQQ&!f7hX!LmY_&vUE_kADx!cQx74-e&pmB{O2MW~Wj5Ku6iNzrm~BnDsggo);4(ap#6lSr$BjAT1Y?VE2J{8T*5Yqq*R`no)Bt>9$!-x8^)gNqKEXqyB&ak77=YD(gMH`s_i*K140>=5M;GJK1ed_ck-MPUG$rL!`;Pl&GV><A!Jv7zUoXZEzxvmc!DxtTPYy`hip&O6|Js}4lnKsx(do=Ooz8)o6YuqO)_phi&6JZD2c(CiVb9OSPY;MAU}jVAV%8l@t^D@~CZxiTb>_-@I~%|D2E(cUwh%+-^cf<^d>ooT7|zDtWHP?I_9p(Ucj;Xl1qbI{`d;6^-Wp6x??#j_aOpjT6a0IIe}%+8E#~daf+^FQ!ADUNIobDZ9~gfK)X8ZJ41eK!B7-HnrDMc%yp%-IW~ylO=%o~Q3ih#A26pqXIXD#~aDEOv!B+73bJhMPGL-1xaLJ}kQ?2+<b>*q?7&yIy0rs&4i9ESTu*vDI)6UTwu9Dbr5Vpmv-7EGdb&s;OW1d?Qu@EbjXU5shRhD-1Y;tb;&v|M;eUlgL{aIDkwy1(|p`ZonBF}@gA9hl4#3}f0g<Ot(&Nd6<)tAOoPntUpW*zn%@;#D^>>#igQ>O^nrYp=Y$=U9g-0t9F<`4S=Z`j-^u8W-EqyTTGUsH@WH;pNMH{jaYX+L{3rNO1&Y#1&vJ0E8^9BjlG3wnn|MDpLQXA3Hc(sEsZxOwc(2?G0Zp8Ym$dBAb?p?&8Fne7;x)bUV^Nf<J|DB{XIcDBnn(@v(qANH=_ji<A#QQvQEikokS9Q3^fM)Og#wUY+(m?_o$m{V+(EsM8iy)Q{@z>Y-f*rHdYvJ6^b!=D}xr(}T%$mWOQrD<i=7ErGSnK~&i6Kgc@cU42#$osOo$y#Z;vh@x`yv}@YL8q13NWYepHxH<&S}rLoX{xWo9?vUg?dIH_vnZ;um@SA-WfH<6kvwxIA9}DX5>=sEw2{JRkJ_S~!T+NKQ!Ld=J~ZtA8bV5Vk&?Fi^=>3?{&_-rWCJhqSIMISd+ijuB)CECk7W*jTG)3O0)MQUpQ>u=b|eMm`{-|9ikzbXPjds+15=6rsuYkF->i|*94Ti(ok{_5os>A?>|fx<oR|Q+9w}4R9iBZl?d(egwPSom76{sc@#1c*VBMHBt=~x}6v2cWI&)4jh&<25n(!@j?&tHeAj58*9&S`Y)(~I?o!^u$1ze{5j|r}()OO2m7@Kt{+c@&g`F8J*8?u5`95}$Wk3rQNE@>bZ95+&-IaFb>smu@KS?er9Y@3$~>u%rg*_Qm5dA#rcA9y@J#qSV!ty7hiUR>s_`YzVq*9*31h3%cewtb$Y2ZieU`aOT8oK<=%ob&gP+23uJ$huk>Jeyl3JWjY(Fg(<8_12I72VGZAr?&zFui?>*s^gqTs|UgDNa+l?eVf<3?zsFF2RbxFG(?mrjYsWtFF|k@Dph(9XKsu3l3ji1*+R*i%udX$BCUPxCMCZXO>g5e&dJ|8aiyuXc3X7|PM^Q{VzbM@SiRXTcRQ>1H>Q`DD-zfnxT9umJHUx1GEJ>U$GF}!+I${}kcLI(+6VXa!Z*EN9A~$0P7Nv_8h-&o`gPCF7XSb'}, 'GposKeygenEncryptedSignerPort.java': {'sha256': 'a31d6b11282526ff7a95c685e83e7f0b61cdc9e95e2fffa68c0f2cc3673e0939', 'body': 'ABzY8000000{^X8ZByIE7XHq!Sp1>LsVxj8qzz3v##X2YV|#4VG(#EBBCX9{WJz~-1#v0=z2~gnWr-A8O(uz@J!j8zUZ357+IMuti0!Y<Rp3kWj&0WTjtQ6Eob2rIb>Is{{zvbr>2cpY-6(b%E|*N4Y<=t9Qc?HKhHsK7v*$b9TUkQ*qH8Ped-Y3aih2$ePA~c`w^uH?%gj&kSKYTE_wL3)^)`CJgsR(`Ps#S<fO*gAph^jT6DrW=Oa2w@nJ}^DQi4p$GRf>vaJ4bdn8yTlXYp_AtIaC*2o-nDt`Kx1D?SW;o4O2wwEyPK4tYb)CgT}7XB*H>+8>Ga`(QR7jLz_tBPfRr_lMjirx;y~cR&@t;Vx`XP_v0TX5-6g&uWiH!!M-Q9rXwO?%X;dp07xdf+ET%wqR7T7GYntRlXphWF!#26Y97U$Rnv$P8oG1EZ{5dQCC}eZhbj`^^gff-7?TYZP3p>k2z><4|Rh^2mmVR`yME>JX>r6#hg>f*f2ODg8e__f=R7n`~dLwBpAT%xgSb*ljsY=8<*RJx|~YX21<#|gyKtX0|GMpwc9>?du);sy9d8WzVak2BHhV3q6!4}6zb*oxOxqL2~J%^hT0k+!<U=JdvFnPSZpGhocCr2hXnJ3a7i8@#)^5`9Sy0V-asJopp4Liy}rlD$okwOYu{n*&T*&HA_0~1!52;&9IKd}sYXrQ)6gLaT=b-$x*#%DF-#aLHpBrp+2GKPNqVptP+nZl=3uVNU>%PlKfeV-;g4jV<ci-zSQ3w8EK}qyG8)ebC6aou>`(Yg(V2h&)$H%Y{$A=}+b#egXV6z5tSjcFL7ah`nV4YeJnj&9605;GDisIUlZ)=}3v2Y7H5^YY@_`(54v)ZE{m=L0;PA(jg7~vr8BOx|v{SVm_MEG0NGa+}VwW4(8z2Dcwh3+){(~fGmBu#X!<WR+Ey(0@wpri!03O?p5lQ~_7uiidPuVJTslcE5Yl~$4$sCP8jfcbW=f!X^I-fP0=?3`d{fWmONL}AB8j~1Nk}}}DAXFsupkHuk=Fq7c&68B^4K#8<jQ>b*Yh)wh@47BFc^Lu71QaCFW5FtfuH{Xac`I<%&*bneA}+lANRB!`9T)Mu8k2;CgD5Sb*Ej_@_+;}(#}i?dXNY+@|FrnggkAg0hB6bzwqf{~zIQ?0r7zaZ8K57Ht-)nZt;u*gua&>_)-(vv@3=XX2W<92C62by$Y!qjAZQTzyjcPtXE1sSaHCuG8|?^)>l*q$Y;82Jx5cEnV#+|tlFt2o(oHI5f#0#8K@r964B`yUi%W&wCmS+^I?(UOBMYs7&cw{EtU+B_essup-)Y0I^6%T^;F^5+K=%Id_L`;4%K?_RP}q|Qbu=kW+YdJ5rQRg!pgEN#g!sf#fX$6%_WtPXRV<8so9<X#@$@W8D2*d5jUsYg85P+6u}QBgqImndGAaUr8XyMxn%M8Pil)Y9N1^HLA*lF=$p5Gg+J6dc;N8PichX*-0<@EY`vx|_R46<xmo0mWW{+F$c6rlv1-7E@*Cd_XCea4*kco%Oy^lsRf$hYY0a=7{!5QBodc>q-cA{rOyg>7n^cR@4VnTC~R%NfiM{9#ojk$^aJl21s`BLenCLzw`&Xxy<-<)r|3Cl5oa#2?rXnhl_b~k1-g%2;EU6<aS2lPdIr4Tc{yLN>M{KLM5vDCm*O8bho|LnAXYF|GdwvIYa4V<)Fj@iw*Et5BX;Y|=<g8230@e#<r+~5l&!VnitJKII3DK+09++m(Vs$a%a$rcJpPz|PvMwD`=o=;S1j1=NXEpPv^z`9=Uo|JpV$ydul&>vMPgt=wpa}=A37rJge4n2uvLFlCpNnPAe2y;Olj>!oX5LTnv{1*%jb?T!J6`--Q4{N{F6<xtEyOCdBZq096J6VTP>Ej&^bq2g1xxPNvqCI80$h>>z`T--+u9?B{G>*GZ-RG<oZLP?Tedd(O&_%!4KDYpqsJ!;Z_gw}@wCDtd-<RMZ_8eEu3@dQ_T(>Muih`*HnPNXJiDBU4NfC!F-lCP$*nAxu?rW-rC*{}_nVf;Qhj=bf71X|1?kA<8n7KU{l=wB?Y)}tMAUcH`$v$~_t;E~aqbi<k`QEJjq5r@{k4k1lw;JYjJf1fzoLf0?Dwqav*WT3X&aDNUspA@x1R>}|mnO+w(!dcG$}$WBm*aU>#hFDEUzgZx)^DOEx(gS2PW^bUxE(U7PNHsdg=Ex9KdWUa{B^_>jD~n<M-R-k3SyPjj1nO`sR5^bRO+Q^VwhR_d;{|K9h&)hI+$Cvtn7){IHrk_Q4yB>uUT>YOwiPI#TZU>(=k|D+cTnMN>qm|yN>%7EkrA_l1cZ?v&DMHRWZm!X<EURI<vZaMn%%}DmA2ise*y)lYQ0zE9LX`UQ$sY!3itMabY}+#zYu~0!%@fk8Slu1Fp&rQ^$DH$iMnX-o37=cEu`OLq8+7A9||xP=qFIO=L9Ss&lP}a^4v5*KsAmz^B~7o>B7dm4o5}n&Li9fI*kg+;<C8awLf@h)xEkzl>fSTsK?VpsT~{_&+~fSC@K0?g-@yZ{EV2>Pe7;3;gaK`K2g$3|@I3rC!nU*+we1HvLeUdVsh9I=NR~Oa`No)n5$y)@VMMe_2erv)Q6Sz9%tGm^PO|@cgu?=tDr~VK|hV5MGhoNZ*Ct4XwfRv(^Cu3Mj9>f>5_IyUUGll{FQNZpx~#F(E3jolXb+Gi&kdc-U`L`vhpPGL8-^s_|*(Z@boVXY3gO00'}, 'GPOS_GPOSKEY1_JvmBridgeFixture.java': {'sha256': '4bc3f9b7a470f683d412823f87cde04fbc9e2d8f60474ecdab0da936cfd656a3', 'body': 'ABzY8000000{@Lv-*ehH5Ps*c*zi)53u=;?>%(PuaKKH{P+($unM|+42zxPVWXY9eQeT_@{Z=**^6MsgFvi;b_S@ZWx8TVw&kz!wv#ijT-C~vVTQri-Pg*UJ7uq=Z&R3i%q1i%6WFP5aPhP&8aJPKrDt26@+@#|I)wpm%tH*{GlhO!RvCn8NaT<sWt$S=!Iw4tT46p197ek$JiA4MT{(cMg;cPOFVW1V|1VcX8hC6Mlzra??Ezyd95yqnkrsr4V>+m|fflI8;P}P2y(ajN{TA|bhGLJUUXhCTQi9zlVxPtMWLIVWPV60>Xcf_BJgt8)~nsO=8bZuD_QeX<HuvB3_m+0XfdivZ{^xa_MnVqa%ATO<h6eUs^;ean3eI#TjROY$7Zx!WSiUbxyaS4g!*4C_N8|t%9tNhf6G{cYLrz;J@uNKf*`&q{w{j9V|A?HE`u``7I^&4=L*$%j+(RUW2p9$8TT6_B=77%zNCQ)T>341*_T04NkJGh_>GA=`tl{qT6g$UY~B1qgR!$am^@JC61(st)$8_8?Qn?SFAWqMHu{(AUr$H>#!s};$F9c=Ida_hkF->|uft9-60^Py0;^<`&^;Lls=7e=gn-yidTk$JM@hH6Q|nE1~0pzZt8jc-QN^Jsd}?^27p$A`xsx})*58%O=CXu8*CPWQ>NmUr+RZBC<F7Ow!FhW*Pglec4%()(V<+OP?loGZ%pv<^UeAno=*l~O*~JL=J|M<rXE?Ev|`u?34%VyePn+Mot)GR$bUVv#A*fuG0r!KOk7JIU>k+=@V#t|%Qvqk=PoR?8KVp6W3s9e4faBB&#_erZ1eX;e^8XV73B)chH4Se}t1F+4he=WB{lDZ^<r8%5VoaO29-7&C%oqz>gI$z<~7ba>I9g~N+5?zQ2MCJ>i`+qZl7qpRsGJ`a!o{P2L0pmAa$5)xs&<aG50ym~2YWipFKe@DadB$_oT4R#B4-)s~4w9$UT>SpgXqUb=gfc;jN!E0p<=9R+^96sT=>$+|JyMGSf{g2&)HlCT@x0>gD>py$iIcUiS000'}, '__native_runner.py': {'sha256': '975091a860fe537a37cd36fab5a403d4caa7789a9bad919c305127a5ebac5a29', 'body': 'ABzY8000000{^XAdw1H%lK-Di(c|n{!34zn<r(H4Y~zH9100OAcQ%vNX-O@kYmm5-AoiU*-+h18-4ep!#It8PC$ZFzs_J@Iwch+t-NsSX_JgVjc5L&MEW@B#I6FIgH=EwFD!U4U2l2#ixE)4338SZTHl2)^>&Kfg=JrZ3TKHk~Tb)&YVWH>wj?Y(Y7`RdByKFf7z;=!5uE`P+CuX5A9}TbA#prrEAF;dJ(K(xhY!ij<)=B&@s7}8IB4V+BANavN1LpWA7GMRa63h?cgs)bdR?6W(Bwxem;im$g-}%Y=t*usP@Yo0O<VM^lpw2c<LidS9;@*#wNJ25$V(G^K?23)Re?hW(V*lLomGAk&Ev&d*2?Go*c@&5^X3;i?Ssbne#=iQ=l6m|=unmu6(Ba062QG`Bf@CQY-y!nZnkOOxM@%+O3fox3ER6hnKLC&Hr$kgXeh>&(G7*5ckt50s+u8N_@3jWABj3Fj66`8;a(unm`YX4x2*Xuu7UtW4Niw+yWOBRW<3>blKZ!AdLyAZ4BpS?~#+230QaBHg&**U@oCFjpVptLh!HSBh$-xXju0vNcs&rleTb*zxBH>yY|El2rWh6*#%zyA5&o4^3P*n;x3Y_R^1LzmrdDw3B@^{cNz_=GdHh&9xMKlYeBwYi}S*Z?MzwXu-l4sZcW3r8eUIg*RRolTCc9pu>t6?}QXQL1P<MHS=@mJX>8AQR0!ZoujZ%cqJi}~vf$bfKyFp=667t*2Ve#4_!r0+`}FIT>uzWyT)gY-F!72FL^Xh{lmhSzjSl);IYL{;{-wQ(Q^dYO(SV!iSFRkr?LzIrXZVKb#?{GO8)K^b5JBzLKJO4%}Fhm?fBNn(>-P1$6+VB3ugHHNONq=lG;*?4lx2JDXl!_Rny=#6t`w7Z@sdfi&ThF{xliB8jXJ8f=v+ueGj-?96BuhZ!^`aRciJG|3ww>mYa%RL+a)m_&pKS%cpB_hPlR^RP)ySC^ydz|-px7+XVX0KWAa?$SfTAg0QZF)}6u5~@P?Qpl@b$fjbw}ssmu9G7EzB&>%-mJSFyIybf8tq2M^SZp>b_iClDY{<G?$jOE>5G0_G(6Aaot{(k8jjQKbep2qZ}u~6-&brx*Rq|a*SEX8)vbA*Uej$6=BC%{I<Ba-z`VX_xIM2^Yjs<~ak*V{dB53lJn$ZDNYR}#5rXe<4zRrKxn7I+M6C&2qS0wI!O3Q~R%`Y;^_E>HL~f(T?N+bZcI}2&ce(;}xX<C|jZMODIZn5Sv%9=$*Bi}VyAM$~9nN{nsX_R5qg`*-!7ND4bv&nCw*`0YcFXOx`u*qhADAt{Z*+TJtq;|!16be23m1@lw_Wob7dqhed9B`Pcx?}Gd#x6P@Ah5M?>5|8+v&Fe|Ifl~c==)YZUmJ#oN#U4LlI0U+#23LLXa@E7gg>WEVPBe*c&zxU(4{5Awm}UO?Xy+Ehuye=r6k&Uer2f0e>ur*qRM*$)=>-E4RN*7Vk%k@nr>5l}4@6slX5`x1-DXXz_y~Hx1{P@5i4;FKxU4&3CgCdkfAA0gK%x;ifoxbi{^y7rAi!D3lcnuJGV%c#)ivo>&5dc4H={8tqQ8BqwATBzL7&n;`;e(THrL#CXg+wVQrk7%_Y6A=ok>VXC;|Yun}L%roI9+#<}q*(sHoZ5XBfCW+cq{-=oD3TGr>0s$tL;?ec*ky(HkNwq812$n@B3|ya%Rc21;3JuWrkR2o}o7|&8iVzFM5xHIg^MhUZAd2wjyE6N+%#a}sCP+l^q@$!2J`5JoHboGLc)Lo#sl979kunrNBi|@KmLv-vi2(%i3uxmT8B4-#ve_mQ5~9C&Odkm${*_Ydb7*BwpzxWB9Yi?$VZdtpW4)p5Do$JxMdxgX1PAyN${7&D*9iY>q$9#vhFJzvp>QE%QH*e~iToY;eK3rOLZ)$oU&dlOy|J!`<D0wr$THYlr3`dpI_2lumr}_L_*y`U$VZB$QeGC{KhfaeM0v#H$*1AX_{zE+zncsfg#B(Z`ul8jxfosD{ALX=FGn*x8V5R~5GeT)E38c<yp?~yOp0mx#Z``F!GUPGlH6eTq*^4sq9L7cnaRHnJ-`_dG<xI^YJ(mSeGv`s139>Ph-IkAE4Nlw71hnJOW#=*H5wR#@o{{6JD$9=a5ysa>D>DD>VqZOO>EXH580|g=8j<cu|-lX=0Of8SMw=YH@g`wkcxk_ejUz@0|<&4wAuBegT09TlM%Q+y_;W-tod}h&^w7sky!1mgLp-mf(d(H$Hm;qH)JCcLlrxoGi0-;St<o7iX4ld)+;}F(8JP0l}JHSgyjRjK~dq5SYqLDZs8;!hl|Vidu;^~N=f%8p*JP$SA_lY>%#T1>@}aO68DK?AI)bh$Vud4KE8T4N)Jhg+8;%$J^2%*^d5>GYlDb{L#|0dis0S~Ra>(6lIcj!?i3iwtZcoBClHFN1{wmJMWEXW9TuW6MBy=DpAjkH!u$xu*1brIMyh)6ryoZKPVv(GEp%Ne*E6Y-XCXSwC45-1R5i4+S7P^p03OYgP^vfn>Vl%R1xdaWfl>Oh*IAHCk_PK3E-4Q$>3^oNN>wm%c=Ce?=U~{E*)r+QrfQ_Dj;kr1&35`IbCfbWy{dJ%>bYv?ew&O3dw^g@^}DE_1zJcxBY&@p=SP^eGVIqr6MarsjOyBtW28ohc$F&Z_+n9Tk=a98g_<B$Mb8D-p&&A+Pz&%jwUEdR7wq5aW%T#UoAmj==F`c|Z)H{sJGELaKf$EuN+_NS!})4ZY(;nhVFP2Ec$J<?SD-tBulFZb@8;JC9;~Qodu#k2q$dba_w8^1s_?%NKVA`NC|F-}f5mJ8ks;<%@k9mMaPpgMBtW-#l=vQscom0b#V$=usj>|A2n8`JJCF$@hBi~5L1h=`jIUNNG$+c`r%~ODeJ^9j13zAxdnTsUrMVDPUh?Sa%113mO`#$k&VL*jlo?lCS&db)m{-ZLR={|~6PZOxhPx?*J<qA5Gmy%YO_mNOO=r0d-C`~5rZSf7prlq1KWI(W(C@}i>5RF4piqXbV(@IQ?F_V^m1Tsn2fB#|<WDq+(pxB!%#Ot7Esfhw)%ela1M&lKIv#vZp}nRuKDO-R-LENhUxxFV0QU0cSH!h1IR?m-`E!~X8I{z|@O-zphM{51*%;*<`!IqsQS-R`qhjKhoM@${n|wn(x}uRa&~)!id3340x?hIWXahxcbCU5Cy@LY+Q(7SA^6A3v+ow0mq-!}!VNlM}f~0vo0CQr&Bjj|E@jtV>i<|MKg?x2*J19yk`OGW-s#W@xFK<i#VU#s}CbD(dYZ*@;pMyoda}wy~Xuhy+-w#of4T^y30qU1OI;}sy3s)y0Hr!J&N4jKXhLbW4oc`TtVr9jprBTmEm!t7)Vd+dH$8QO!Od=ZOAe;A5xZM=%rE&&78_KpK9S|!x>wz-lz4IWpK{$0&KN!yslI}dnd5>rxO+JlornAurs$bGHtzxhs5y@I!q=s~=6P^PID#@ejqv(KFA@7(vS~w_@C&I{yg?eVcc%P5tW2eSa&bJaur<dk%m7g~ea$D++j1t}Ut;7kx7ba$m)7Jh9WBQgKI^lv0iP9*iVl6ABf=-pw6X%Zu(!Lz&HU^)i)ieUY2~yTLu_zq;C&EFuD=SUP8=y0@`S{atfs}eNL}LAZdUN%%lBnjX?$m0BEqn0VJ*gN->0nw<)3L}S<_$dXJrO6G>AK7RQIDFB>y>e|R%Inhs)k|w{5PyZk&pNv27|M@Sv%Y3IA=1)Is4l$g`d;y49kP~T<0Kzvt^QO&a2fJr(45N({v4jtRj%3Ov|#!vjVaN=K-P_oB{D$-5h(1=d(1YIoE_-QnWp*AB|5?pbXAxX3eZuuBH=ea#7}X_Dg~NOt&PI%x8PnesJqPd`gej=<UHJJVMp*Y_>{JARbgHvM-;lh7yX^KwWL=UUz!`A)9ur!rV~SUHYnNk7&tbbrz4WVnHZ=uBNQ~1qq=+YWggr%tW>gq!PGVyy+`c=;4Gh=>~#9bsia2Xq3|(c&nsXjdJ>g(Xmm^Ws@gN3H$tjxLVN?0OW=Y#udfG<GEvF$_UT<*WqxsXjn)ft;uv@UEGat7P+HqO|fk5lFko~PU&vfa2kf5-yii$Nyn_`M4VA^J21{Ny*q>2k#!wnlD2-9S3{$Ia^Z2)fU1ah*46kHdNRDY8Og(qzu^M1YfpJ7MtRH{0YL@_B=Js?-rMz|Tou{YqKnbAA$%A%bBdzhUeJ?$f61tL^dIrDl~WeIJtxOEY@~~KD7>i9I!@_<I?y>Bm<Q|2jDiPG$x=S7s7I@;1@z=Xi_n_AmuuGPDjVRw?>$K+JFR^wh2?xh^_nc~MPAG7P_l2ysYk-NLoI9>fZ<?6b$cvNmE-Gy{e9c|a`eZVyOoF7pzxv|E6LLaQOTHnxV%L)JZWrLB}*U*ScZ;UYM4S5Hk0|B8?uPdv8;3w(5_z5(m*CnheW1qB+*t#x^|5hXHNoa{-xzFdJI@468M*tEbSm3yNc=c_4sl;ypb*2(HsuLn%*sDcZ=7URw@@QOBrG_vm$+vMe05TXWu1IrdY~#vZw+4f7Dm$ejiUvywsf`ri;i9V<j&rXpmGK5hZcTz+*p0(+7#ZN|M-{x|~84=};DdjK6}EpQ#Iw^WWniW%56)Txa>eQC6otk`2M33w#Q7REtYzNrPE7Zmz<w)Z7{jDBXgWzg*lwa9MXQ>$xju2}b95ylWiL|B2X&(wA+i6NFhNvkbw0FOuADGcR<jhIftMOLQKknd%5sxr}odn%~6G{2qqpcQNE^BTx*#vTMq4r#R5JJ~gPH{HZC!-sN<1J)VCYeIrQZJ~Ck^w0f5wA=Bv;tIAqcGD$MZ_ZvLSA2#Uz8dkX4aF2S|JP1Vz*^%~{314sM_0Vfdlha=rnE&l>uF2AsUd#55PS49nYc%k(@l`e6p#O)*pkC@4QB-Bl8jk4)Ubyn<y6?CvsoQgdbgjHqR3J>kz3+)X>v=v~GZ>uAzt2yac#1Ub4cf+H_;EIxLlKVF<BTe2C#SEFmeYRczE8pZ)j^-)|HnURet&t<QGFu-YfI3S<?iNw7}U!8yw-g5>*#VZo=)Ud;9s_b^t&dlijmGl;N`X6rCuNAeBjJwtN9P&jO#mzac)o{i$kZqQjFvhIRu=`>D4I9R_CL|a6AFEr;1MpB`3C@vencwhqG~`_fz^sl<q#sg77CcnX>T&1?0`mDd;&*ZmIipYu`z*Hd`B6nsH9P_jvEFVWlQ(oNEVFf_5~IhMT973MCKYT>UMpcgqR40k{PlD5{B5ThmqoeVAv3kp-4mkO6&Q2b@xG%Eo;Jby;&O{W?rf{Ha>zYb;L9H;m0Kip_^&Ev$9BCH)0L6pLt(enMpqqx&s#<YXqti>`>B$d{ii3=H+vT-MT7U7AV~?px1$Z;Aph^wLi+ba@vWd7LJ9U5jgUMVOKjYlUunC`kNs>ytl}SMy7;+6;_Q`W02y-PNB`X@z*3x^2{C-@%pM(8voM1%0NkZ&>c?MBdG_Vkj8^orL?!U#PKIBqfaq(Bpx|CjSt=Sl`hk`Hs8HN{aMVnn~4ITs*kekga&yYN}IN$2Va63!raYQypJCN}%~mkW$%~eqqqi*V#gTo+9u2DN4|H3@=li_X4tIQ#KF-FmIfb$HitCNf27`)}b#mEN8`0eL+1*qJNf-yh^K{zs{-^3ShQnQHZcC1PRL`Rkkc08T6M4PjMpF(2Jy~6ungVUw67ECSxlA00'}}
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
