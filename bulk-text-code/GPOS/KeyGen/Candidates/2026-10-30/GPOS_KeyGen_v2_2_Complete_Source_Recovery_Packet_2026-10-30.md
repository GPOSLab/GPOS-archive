# GPOS Key Generator v2 CURRENT source-recovery packet — October 30, 2026

**CURRENT v2.2 source candidate. Supersedes earlier v2/v2.1 packets; does not replace installed v1.** No secrets, signing keys, APK, or Android installer in this packet. Qualified only for source-fixture and bundle selftest. On recovery, extract exact Python fences and verify SHA-256 before integrating using established existing Lil Baker.

# GPOS — Key Generator v2 CURRENT candidate (v2.2 source correction)

**2026-10-30 — CURRENT source-only, no APK built/deployed.** Supersedes earlier v2.1 source candidate and source-recovery packet created earlier today. Does not supersede installed KeyGen v1, its encrypted permanent-key backup, original signing identity or protected sources.

## Owner's real Android 9 result
- On-screen **ENCRYPTED COPY SAVED AND REOPENED • gpos-keygen** with certificate SHA-256 `73b94ee960bf5890c2324899be063a73dd7f428b9a5f8d8d25cb189dd9b16c7b` and encrypted document SHA-256 `0b2e61f37eb282d4c506a3caa27d8323aa3e7ce967bc05b6d0d9cca9d45a6cb9`.
- This proves one local saved/reopened encrypted permanent backup, **not** independent reimport validation or an independently protected second backup. Do not reuse as production signer until the latter tests are observed.
- **Use existing Section 7 `RECOVER PINNED PERMANENT SIGNER` for the actual permanent-key restore test.** Section 4 is temporary-key recovery only. On verified restore the app enables **SAVE VERIFIED SECOND ENCRYPTED COPY**, which needs a truly independent protected storage location. Never disclose passwords or key material to chat/cloud.
- Newly created `gpos-keygen` certificate is NOT the same as the **existing GPOSKEY1 Android APK signer** used by installed KeyGen v1. In-place v2 update requires the same installed APK signer, not the new KeyGen-created certificate.

## New v2 source candidate
- Visible product branding **GPOS KEY GENERATOR**, subtitle **Permanent v2 • Offline**, secondary header **LOCAL KEY WORKSHOP • OFFLINE**.
- Compact 18sp title, page/card/section margin reductions, 44dp minimum interactive targets, slim buttons, original felt-green/gold icon and colors intact. No new activity or permission.
- One button **GENERATE TWO SECURE PASSWORDS** fills two distinct 24-character `SecureRandom` passwords into signing and backup fields and confirmations, with manual entry retained. No passwords exported/printed/stored automatically.
- Jerry recovery terminology correction: Section 4 now **RECOVER SAVED TEMPORARY KEY** / **REOPEN TEMPORARY KEY**. Section 7 **RECOVER PERMANENT KEY** / **VERIFY PERMANENT KEY** / **SAVE SECOND ENCRYPTED COPY**. Actual recovery/backup functions unchanged.
- Protected KeyCreator cryptography, SAF file save and restore, LAB04 verified offline updater, Android 9 minimum, package ID `com.gpos.keymakerlab.permanent`, approved icon and original source pins remain unmodified. Manifest versionCode planned `2` after v1 code `1`.

## Exact evidence
- `GPOS_KeyGen_PERMANENT_v2_2_Prepared_OneShot.py` SHA-256 `5f08c50f3d2f2f982436fbf647da1513003b314dd366fd54e55647106e25139b` (58,991 bytes). Source-only recipe for existing Lil Baker. Bundled 14 separately hash-pinned members; original 22 immutable source pins preserved.
- `GPOS_KeyGen_v2_2_AutoPasswords_SlimRename_SourcePatch.py` SHA-256 `93add68aa5316178dcd06d3d13be26308f48b5f4e0232ff2a553fc7569bcfefb`.
- `test_v2_2_candidate.py` local fixture/protected-flow tests **35/35 PASS**, plus Java 21 compiler and 1,000 independent 24-character generator results, and prepared one-shot `--selftest` **PASS**.
- No Android native toolchain in ChatGPT container (`aapt2`, `d8`, `zipalign`, `apksigner` absent); **native Android APK compile NOT RUN, signer verification NOT RUN, device update NOT RUN**. No remote relay, Grandma directory, signer identity or installed KeyGen changed by this assistant work.
- The older v2.1 candidate and corresponding recovery packet are historical superseded source states. Use this v2.2 packet for next integration, not both.

## Owner next sequence / gate
1. Owner can directly test real first key **in installed v1** using Section 7, then create and independently validate second encrypted backup before approving production use.
2. Build **one** native unsigned v2 using existing Lil Baker and this fully pinned source candidate, without touching v1 and without another disposable bun.
3. Sign only with existing original `~/GPOS/KeyGen_Signer_Custody/GPOSKEY1_RELEASE_v1.p12` and its own local password; compare new cert to **installed v1 APK certificate**, require higher versionCode, verify via apksigner API28. Do not confuse with newly generated `gpos-keygen` signer fingerprint above.
4. Stage only under canonical `Internal storage/GPOS/APKs/TEST/KeyGen`, then run installed v1 Settings offline updater after Owner approval. Verify real installed state, app data, generator, restore and rejection cases. **RELEASED / self-update qualification remains PURPLE HOLD.**

GPOS 🟢 source candidate/first key save; 🟡 actual Android build/update; 🟠 independent second backup; 🟣 release. DM agrees. Jerry corrected recovery-label ambiguity. Marusya preserves current version and supersessions. Bone watch candidate: distinguish temporary/permanent recovery routing; no Bone/XP.



## GPOS_KeyGen_PERMANENT_v2_2_Prepared_OneShot.py

SHA256 `5f08c50f3d2f2f982436fbf647da1513003b314dd366fd54e55647106e25139b`; length `58991`.

```python
#!/data/data/com.termux/files/usr/bin/python3
"""GPOS existing Lil Baker / one permanent KeyGen application.
Fetches the 22 immutable original source files from the existing authenticated bakery.
Builds a signed-lineage-preserving V2 UNSIGNED candidate; v1 untouched.
Builds ONE UNSIGNED final native APK, without generating or uploading signing keys.
Real signing uses existing Owner-local GPOSKEY1 -> Keydrainer with two restore proofs.
No app installation, GitHub, RDC or new factory."""
from __future__ import annotations
import argparse,base64,hashlib,json,os,pathlib,re,shutil,subprocess,sys,tempfile,time,urllib.request,zlib
from xml.etree import ElementTree as ET

DEVICE='gpos-s8-pocketworkshop-20261023'
BASE='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-keygen-lilbaker-v1'
PARTS_BASE='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-keygen-part-'
COMMIT='d03750cb2c6ee2433bb88bd8c1c33dd1872a1ea3'
RUN_ROOT=pathlib.Path.home()/'GPOS'/'LilBaker_KeyGen'
ORIGINAL_SOURCE=RUN_ROOT/'key-maker-android'
PERMANENT_FILES={'DonkeyEncryptedBackup.java': {'bytes': 6094, 'sha256': '349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc', 'z': 'c-qxi|8v?l6#t#S;w?XHrUi%O+TLzic4xp%SQ}u0Ztd-QoMH>mY9v>Zldv}b`<^U=zhFw%+wC^rC4lwxzJByRl425kAPWkCSh<T>DE9+hugC`~BXV=rXs}f*q=rApEpa&$Zg;I|H<{0=JgXfW$*^uHSQ4qIb|;$fkjSuSf2*>jqCp~=Ub`2RQ%Ryp_S?S?Xsnswd&IA(QW!&@EvV9aWKv!98qJGUStQXcay==@y6n!q8_0F6h1+BCvJ%vG4An}iU(xkT5@;dU^-?OPfqT)r8WTxYR8u*@7hez^cYRcOKxk{)$~BIkJZZoa=#Pf4{CDu$>q0Dr7J401m<tI6f{0PB+lqy>O?j$|hH!%jNMZy4*Mwo-UDRR}4aFTunkXZ(2DH<YlwgeCDTt|D5stb*i9`kzVxpIDLzj$)KseC*IAQ_Q5Hdw>A{rWfqdQa%Zw9a+nz}F?O@YMd;w>65{^8d!2~3#*f1x{^2F5=vpf5#yBkm!IBSAtJ20WxO#ee95P02!%c*%m}O}*h451s#*FiArb5KNcoWrP80dar>g<0gqPqHx`giBfk$hHaBDYjpgoH#s>q{^Oc3A%Mv_TTyP5F%BA`rd;TeD8i`39aqOeL=n|+BQO_?$B8Z&MBIT$bm`?L(Owi4qgVsxTp2NqX<5O~J?{tb{7L)t`HMD!DAhIYzUsd`ZC_q_z4qkN!=W@vFVRa(3JXY@#{iRy9^pG!Vx;IOQQ&!f7hX!LmY_&vUE_kADx!cQx74-e&pmB{O2MW~Wj5Ku6iNzrm~BnDsggo);4(ap#6lSr$BjAT1Y?VE2J{8T*5Yqq*R`no)Bt>9$!-x8^)gNqKEXqyB&ak77=YD(gMH`s_i*K140>=5M;GJK1ed_ck-MPUG$rL!`;Pl&GV><A!Jv7zUoXZEzxvmc!DxtTPYy`hip&O6|Js}4lnKsx(do=Ooz8)o6YuqO)_phi&6JZD2c(CiVb9OSPY;MAU}jVAV%8l@t^D@~CZxiTb>_-@I~%|D2E(cUwh%+-^cf<^d>ooT7|zDtWHP?I_9p(Ucj;Xl1qbI{`d;6^-Wp6x??#j_aOpjT6a0IIe}%+8E#~daf+^FQ!ADUNIobDZ9~gfK)X8ZJ41eK!B7-HnrDMc%yp%-IW~ylO=%o~Q3ih#A26pqXIXD#~aDEOv!B+73bJhMPGL-1xaLJ}kQ?2+<b>*q?7&yIy0rs&4i9ESTu*vDI)6UTwu9Dbr5Vpmv-7EGdb&s;OW1d?Qu@EbjXU5shRhD-1Y;tb;&v|M;eUlgL{aIDkwy1(|p`ZonBF}@gA9hl4#3}f0g<Ot(&Nd6<)tAOoPntUpW*zn%@;#D^>>#igQ>O^nrYp=Y$=U9g-0t9F<`4S=Z`j-^u8W-EqyTTGUsH@WH;pNMH{jaYX+L{3rNO1&Y#1&vJ0E8^9BjlG3wnn|MDpLQXA3Hc(sEsZxOwc(2?G0Zp8Ym$dBAb?p?&8Fne7;x)bUV^Nf<J|DB{XIcDBnn(@v(qANH=_ji<A#QQvQEikokS9Q3^fM)Og#wUY+(m?_o$m{V+(EsM8iy)Q{@z>Y-f*rHdYvJ6^b!=D}xr(}T%$mWOQrD<i=7ErGSnK~&i6Kgc@cU42#$osOo$y#Z;vh@x`yv}@YL8q13NWYepHxH<&S}rLoX{xWo9?vUg?dIH_vnZ;um@SA-WfH<6kvwxIA9}DX5>=sEw2{JRkJ_S~!T+NKQ!Ld=J~ZtA8bV5Vk&?Fi^=>3?{&_-rWCJhqSIMISd+ijuB)CECk7W*jTG)3O0)MQUpQ>u=b|eMm`{-|9ikzbXPjds+15=6rsuYkF->i|*94Ti(ok{_5os>A?>|fx<oR|Q+9w}4R9iBZl?d(egwPSom76{sc@#1c*VBMHBt=~x}6v2cWI&)4jh&<25n(!@j?&tHeAj58*9&S`Y)(~I?o!^u$1ze{5j|r}()OO2m7@Kt{+c@&g`F8J*8?u5`95}$Wk3rQNE@>bZ95+&-IaFb>smu@KS?er9Y@3$~>u%rg*_Qm5dA#rcA9y@J#qSV!ty7hiUR>s_`YzVq*9*31h3%cewtb$Y2ZieU`aOT8oK<=%ob&gP+23uJ$huk>Jeyl3JWjY(Fg(<8_12I72VGZAr?&zFui?>*s^gqTs|UgDNa+l?eVf<3?zsFF2RbxFG(?mrjYsWtFF|k@Dph(9XKsu3l3ji1*+R*i%udX$BCUPxCMCZXO>g5e&dJ|8aiyuXc3X7|PM^Q{VzbM@SiRXTcRQ>1H>Q`DD-zfnxT9umJHUx1GEJ>U$GF}!+I${}kcLI(+6VXa!Z*EN9A~$0P7Nv_8h-)kA6pR'}, 'GPOSKeyGenFirstSigner.java': {'bytes': 4920, 'sha256': '897086989f24e606fa313a693e29f6facddb4862fbe701cb979680a25bf07a07', 'z': 'c-o~{T~pgQ6n*DcsF~^1X@jAiZXZgsJ8t4oPlKI}O)1lMJc_L(S{%tM$v}3?f8Q(1P6Ba&rG8)>OZQXvo^wTxlM6f}DB%lxmUC%ekmUkj5Ru`@(cT_i<XkB97rw+c<#vxV$un|v>pO#mDb0vIfIo7_+6b%pj-^mxmST|xIblJrC}%r1Vx<I~6biI)Nw2lJ5fKY2<r8J@I9n*1*^Ur+*|ZQ61qnHL`En1vL<1_MLi~ymv7hk-XXrCo9utNnoiWO0h^B-os+Jv8Nc~&QN%gJT+!F*VE|BDfNQl;nWx0!CMK4LM59fIXB04KJ@;PEeU2$>ILAjupSP=y0g~+w`wS%0|=h}ge)|gj^OPN$S%StUBgbT$N<vRlVi6Et0IFqmsVKKWrkSgVcvO$H`63r<r8RsUPE2#v|5ucVHa!4j-pkTw{7gA?tm5Piq0$!9J`9Xv*k|g0QMGi{^r|D*l+9OymCK8edr&eo))5ypI%$Q7os)N0}n1C3XQU)1KGAt!J9tEM1C=VzE4~Rhj?jd;Ugh{QV77L*|z(wCVal0)otqmfOCqkc2>*ztzk<<I^9D{UI2idFi+^dPG4-M7%I~t9>FHYokn@ZQ73cfHtSS@k2Z=P1WvSV^nnYq+iUSP^BBk=8qK4;mkGNT_lMV9_%XN1kv96jrz*PHA5371llg-wL8Ar7W8W|cXM2i`c0;?O(x-EsF*Fzm;tp&PqjonACNj|1P0gELr)t9atR8%Cb*L|)+64&SwLO_lZb^~U1O>a7AHfGpOnwkPJ3wXt6Zq<3^#k!8OSN$s=eNA4H`^1irn6rIOo_s>&r?Dn4!fW|_k(W$H7Y(6bB|LyQc+g99}KqOH4ddX_rj6(rs^q;NRo|W)6BTCnWj~B23q^p8x+vM*8I@)S|cF&Jp-^5jxCsb#v{R{c{2=#tCice1A`$sn}JI+0S{e(0qvAp9(8CS_7HkExUNCG{$wCYGlSU@LP;Qh~^sNNPX7ZVP(KBVm8zMbHSRI=QmzuvN|pUSQlZs@jc&2@$!(VN$GZ?@Z8X4PEqD?s%tK!KzXz!>gzLP{32T2-!BZ3Fezi-Iw<)EK(U(@k^?M>KR}eKdEE0IJ`d<`l}n!05E3tu<y#1CUcd-RH987Y?8<G$PyIS*ufl+dYcUfxZw>5=!ZGN_1|}o42n}GRFcZ3RLBQ%fMKv1jr$1PSaGA1fV})(-HyVD@`vcxuglvHt)BEblm}p5=q3RrX%R2wFSyj0z-u6vut^UG7glmAec%0TC=c;xycmx49J*M*40*lpVLvL+G<r)Qrmiuc1r_3L7o>4N~)DQ?GGxO0Dl*GgQET_*@PuxnJbd+o6V0^`mmD^>f7#L)5Dg|U<tdr`>GgLzc&(eXV2ZwTdFm$QC2b3hc|E6qPM@95w31f5b2m*?Hx*=Z40cuEFt914x_Gf%k75Vez3nsP8gmA<9<9og&u~c?gc&|?n%jvjXhmLs~J3Sx}a)xegJ<2&Q1@N_0R-k7*Owyp8o?y%bcLz*ac+SH!QIq_&s;~oL9))+TPu&Q&M{KlpL7Jz%Wc)8n`d^_26ue>WDs?LIq4HGS%JKp{KCbF1KzJv)$4oUuUB>wrw@nw|))|kjeBuXBmw63!V~m`0nr!eRK!G*hN<mq&_1(oWrP11dP{qqbkEXNvTc0mqgQPBo!?67pK0^SQRa_8(hEN{k2`~XJyi)&tBolG0X~(%h#Rl>zREv_9AzO*&76td@@JY>Wl%FVK#>OU6J;K9;HO@^QP_wT_5d~F_pE}zr&@*uba%WJ?jjEo->SHzc)S~Meb_sF&)s~CXXhq_0{0H{LY-A=Y-{3&mBkJ!0Ty74?j6?etTDbUXg8m5-{~)S^r3gP;{y<NhF+Oka>i8-~AfJ$NK&dodqzz_T7;SfBYy827`F?Nzdi$0DHm6bHmv20gYfhhbj&q7o{I)p>g2#W4M2s{Pi`Md43o<!{M%M-I&`?wyR1j$b|~XtewSaO_oqqhfV7D9&5}n)-!Wa*tDwA;l=mE7mavmttp~ev|7AJgF&7K>55+-lH6_n)_Rkkb#|(L-Dp>Go!sqH0K5UFSpgGVO7V<wxSl64TNS`8j4R!NSpgVWUvDpQRuHK#^Eq5&r2W*(M(fp9^cJ{h{-MDV!l&Dmg8tAE=vn=QNQq}~F?!!J?F_61ces*ZbbSW#z=7czi01!YUT*eo_WlEVXVI+'}, 'KeyCreator_FIX02.java': {'bytes': 11853, 'sha256': '57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd', 'z': 'c-p;Mad+Fc5&z$x0@2%6DwY`8O|rGF+ovd6>czJFtR!8Qm-fLVBq63qjsR^dslWT~0FVShQn5R4dM}PdfOm(x!`<%=NNI3Mmy86-+Fz!L@GseBO)ps%(Tjtf9llPJOp+v9`WHza2b+Kj88M%Vc+bCiHX8Z=gg>Wr%?>)}1}u~Qr+|J6nE#J}!VBL`;1OT&fJ!z=;w$*YvU?G@`qm=xBIi-KjX;vJjLIbQfth5nobzRTr}-7r+M6ZAg2E?yMSY(5FE)~mvy5(z;xw0YnK8OP=$tgmWyh>Fl`H=RUmgL|r6s8v6fDRyE;s&bwmGBxE2FPitQXTgZ4RTXWB7y#0sirlFPV@XbLRMkozpl>)*Vxn2`!Uto8~x3eQGXw<SXromVpV4SRB%<W$0x)spBMocUlJC@HP8a62s8Wg2yx>K}3Zhpsoqn3p7T)>=5_}NhJ@6J?ET>Jd$P{KYH*2?Ec{+VR4XcQpv)z%RubyA2_qX9eBJXG~!frj0Kf)<}14Y?0Gd$v-S)t{7(#OB+Fkw5j-n}@3L=+iXXY+!gs_Zhnm_!bEcvT<BrJXctc#6YjLmMxZTlzZM_ytju?%{$iORBlco{U<VlR-$6f<p5YHJVhleE2qo@xeWyv*(*)=(eBDSQ_I9ujx*xJ*ZfTcL!>rG+XWiXT3Tu2Ob{9eD3*GQt)UT5dS$lB}sGC5AJSvH}9dD_$b^V#f8zosPo_!&zh8nAH`dA$$6(&6XP@Vk$@y#eVBd;QwzufyHnhr55mAzK(+wD7_GmvZIx$&cjesINp5zQ`|x64e_G@NtdY*Gc_A_V1>)w*nL<37ASqBCiwpCP9$`0xSvnl1o7r$sP2XF_~vE>0v$^_Q)<VUS&Mv$>Ya*>SHob@+@G4W0=e|wSog|(g=4eIl*l94Y1CEDkBiu*E9yf$s$Uw{ese2`S|V8fTURx=7FLY<U%IlW<b~ttOa-BHH0cA2!uOef{SHDKw40)AnB%{IQ!*vdj8wbv*VXOc>@9^akMc@W1-$mgn~dcu0jHNbvB#7p1$9MM^`L@JX8qyq$}8zg1>-Fo~K`pI<G*fpq9OdjXRDMcL_j3k=P!43Sl2O`Upq*w!mY8IAWnU43h)RHXuqz_!*F3MKf4&3N}es890U6GlG;m#9FFxaioq!8`LT?1F}CLd+@J^zCn)1FN&>Fm)G?JBwaq6778`ysj2BJE4oA+A;fi(h2^sgMW%SXb)^_gED}W^Ccpn~Q#R2CW6e_-YQ)DnLz_r_#HQ1CoZ;&MtO^1kn%dwz4p|D20-tG4$~4GIkTrw`!f3D}7Yz9AD(%n!L!R%(Qw>>s_V1iV!mH`jQRe-{#<*(>S_tn7TocOpcalM1#yzez+8EDRkN`f1(Bw{V150Cq%r?&EwwQH#eoZysLc-dATKN9i^!#LeIz4?uAVk`0!H+G+%OnOej?)9mq>)#M;NqKx8S2z+HJI;i$SVoDr0Q#GxVEhr--O8WcO!Z^a=E)c(^flF9<xP4hv9aiz9vM&1;~>pB;e@^>$)58v1=$n#ENTIgtR9Um7)O;MJ#jltm2|xh83W7B8psx!ktw*)uRI9nZ35)(KdUl9MvZyXE8{!vUV%Ya`;|ED=oDWwT#n3<hBC<jV;d<sx~DYU`2qj0UpgxkKYrzq&!AM1}dMSDTXPJ5rgQ|36Y|pW*M5ye;yCP)P4~N0w{oyP8m*y0FopNkj>fa$s9@q4hfB|lWcQP5Ui}MgXL$IB?NIGt`N`<EMG+`H5fBk2cfx4h6-XKY|PUrp%8{;D-Np1s16KLAgPYzRrme2oM-Z*R@%6RVf3>}V}CS5cz1HN=-PShk@Xz=0l|t1PebAlx;z+u{IWlII=b!k+cIW{XcmjcD~~$fsn~lz@jh^0U~%&0`O^;8_e=L(`L5m>&~1!pZhl+Y?}Q6c*`nM9m<eGbIuYi>!fR_e(0E8%RJiSVBac<)sQjoiQ#3PP(On^zh*67Q{*uWf*pf637@!Wdd)$21q@`2~bs2034;9qbZ1VJ4`n8<nP`-sN3HBsj(U3ZtRlW&o<1FmAu)e=#UR!#HO}fYh*az%kLJ3$Yq-(l_I0_Z0VeE)n`&Bh(rZHe3UGV*&x8jdFnlV)KrKt+QV_V|zBQxf&s5k**Oe2PP3g-47V9lpVSqy>&eAlW)^CijSuqawUlo-;ak)uuIPKg_VLgUM$Wen3)*FkY=-KA>BgQ_@ISkoB%%}jm>HT-fuJAFl7&SvM|7dujCn>80Inlv=i=t@En&aWT_;a6o-*ffY3m5|%~+lpVcj8+h_#?6XboW!%ZbF)>Gg(KxzIj390o-Kk!$?0<5jR1;&mR|s3Mosj)CBu$Lwx9tx&G~#>zVaZpeH)8B#crvIw&>7BxNVr#S*9`wSi);8Kd?K#HFH2klL`6)VFSGA-EE<Yo};dQtAcUTNfPE!4jan9;PTiszUpECq&=TbX78rw?-j&SQH;kq<`_th!R3I&iG=410I#bdB&8fJLzZYZm(nSyyJ|!k<#E#x!dF4H*vR^JL^h0Oh?lk&^bH2*5D2&mHT%yDiN_gRL)3+5j|m`iMy``Qf+8_Wf=dt^#908E1BiVEJJo?jK(U4#*$o#`HF5Ob&XRn&f>#&(iWzovfj!g!d*$FYeiLIGll}mU{Oi67WIe!~05`6=T!Afn&0tp8bk3LKXo>YA81*4sS|95Gtjshnfqj)Pz!^EHy5Z7Fy_n2E4JilY{R9j@+%P#*nzKDw92iuK%|nRz5nnLL*N#J|WhozehXg=0*ZI^8pu-m%ug$Tyg;HD_Rjp4n7Hpx8;W{X(o5Ep$gka}!bsXmININK2L9~rRo`x8Mb#Y&|YKx95Hen&IUG4QyG6Xw9bBY17AWj!d`g0IBq**x8zlHyH{@ZvyIXZH6Qb0XL^HB50Ki-{SSC>Y$NghO}_|fE)X5Zb_*w%ahPkok&((pFUsd#h*+WT)y<4Ov^2Q<d`3Jf5`lpTe}=IrVe;Kwevm7tyV`fV#{tIn*z;?^$zdo`d8)`ll)=cs_WrWo72Ry|pK{*a~GyE$F8-JOr9+?;uT5BeVgOB-Ny!b{UC2$PtZ?wC0$O-<*<z)JgAv`(R{66;+~t7{di<KnyYtPHKzMo`+_N~(2%Ol)mAuejGS#h?MURQ?{QuWJZJ>wH}RZH<h|?nja>Y0N(>>RZnM?DHSoI@MvWdx~3cnpaZVeT3?1)kbI)^bZ^W6xFI~NSQjdI@9ct-PUc<%AM@OeCI@<(uj3sf@JzX?Uwe4ot)h39AsI3J8TTr^Ny2k$`@6l;b4`|%tH`1Fp@O6g3dYeSy~L#H)bYy_Tq|L7})xQmx`Y?p^EDj_^|j6rNx^`&(1V2je}=JOB)|}^No;f?Sq~GuBo?AVB>JChlk|(=$Je<fA>bC(XmA?z=n4idZk3~r{nX1c6gU7Qw2J{VI;JTQCxabXV*rw;+fZ*oF3w-wRU&#g27DvwzrFVJUN`y3{zeBAp+8=K9s>mPx;*2+y7f>CAE}l%%7c3En-_PN|6imzb3zBW-~#>DvD_F2HG?O)YZU@prcfPrG{2&SE!2MU5e0l!Kwk7n)fEuQoNF@j)^t49Tljx^0wP(UJEa$cVM(=M9}N88E=R6Hl%M++RlI1K`i@(5Hs!5<oXn$Ix4#NV@{qLnyjBiqt+}PeE9eU*Kuo+h3cp*PK$#9s1+e}mnR5<#R3A)RdsIya<=j)pNy{(9@@kp@?NP9gTxns1{7FHx*->A#nk~VX}wSPjesJTrr_#}1=z@K`6g;=CG{^nW%MFqnuNKXp`D~Y<ZW&DqE68~p1JtYs(5v_rump_4FJN*Mc53wAcTJD8U(A&-m&#|rhqaYz*GlMfG-$<bd)Qa85<@km;zL}KnIfyf+%RZJSPI36Ub+mEcEZv;x3D!`?R@D`LMmIt+mzPqEEXNu^O7nsa2QMjF}!{>Fm{IjpBmX7L00e10Y<<Y|x;cJY%TMCs3;l88Qcb0%TZF(0TpTq3pj`P>Hz>_u3JrT774&qUB>QO0;mPg?0;CMgiN3nDUlM3)r+TAURt{cRED-uC!K(`<!SO-m-SszMTut7{o8{j_|m7g~?uUTaMU@XiXRiRXGPPUoY?6svi$hdwpNeE^B%SlS#<JTC&n&7I}KbZVFUrKlh$LwO+wKq0$gG?s7)HH&WF-8A$m6w!t)}H1Od)2)lO8Hz2(~kM?hR14HRAWOTDw^qV*HkeEy~9k2A0+nxUanM8bl'}, 'SOURCE_PINS.json': {'bytes': 2699, 'sha256': 'ef4d0c35bbb80e1e1c83dad177bbba3117b88edf6521ae6265486db5c11d8602', 'z': 'c-o~_+iu%N5PkPo7=Es-y<hs4#7!EsMvXY_t1vq=Ycr-ufu!vULH@l%xt4>*K_TZwOYLP2_i)af`FwPId@|xSui@n9WBt?oci>GwHd8-rW$NVJ#UGcyLs`z_;sdXnj(Av{HRA>*ygu2TC<AozEW5Ad=;DUAYq*hJ>$(`5t4^MpZrm_VP2Vl3?_|T`PU(lk*ss^kG#@5qqgPlA24>@|EhVKw2{l?vq*FAY8SKNk&CpL0l4(_&mRF_i%P3Jk%bKjhX0t4}O-rX&15nGm_>eeZWal+x<0v552r?0Uh_?Ey3Q;b&i~nzoalmB@McL)6j)uOWbLg7N<8=D>x}Ae2AAN+HZFGeTdDN<K$XFndqT*f585QT}gMNZLSPBEnnYiU6ak92N+tG9h^>W?c@GIf&u9>!{^MM&Q0O}%F(7r~<35`$Q=;&mm$f?%sl63~2haGra(g62RTHZmguKJc%0=R0h?;h`_gHD)r;7X=Ot4buNl_HCVw6fl+>}>MszaVR9y6^FYwp56vIPgg)#hgt}AtDG@-k9toYwb;ZHs=4)^-G7tb|X3Q8t~?Jvu8_@SGhv+SzcK_4>-_8$<-VfUu&!?L`J|L13l~UcFo=NQRFag`eAy)4?23XE*4X()efuI&iW+$k#k9f;#7(%zX)G)<PrJeYfw<u1q?P5DCb;Ose~LQRg_6=G+R{0q*z}DI_sK#ou<vW2eb(#?LrPEXyMgIj42mTsRqb3CTkrlmDGy>Kk`~Ag<<=BmP4r3p$$1XCjwV0STI~v(Iq=bu5u7<c>N;$zu>l=-n7jg4dvs(%pfJplDx&6qN4Xo<X8eI^f5*BbRgP0nRqK=<l%MSPvbPeQyLdkbGo1pV8N4jx`t9PdPgc|t<yYLP`?=RqJ?gcCSoBp*^rm(_*p!nA=d1IPeu|c7%IkCdm!3xynQn;h`;QSIAxB-6NErD2TN5xRIS=Y@D*yUV2V@>e;|_B*86Upplv@ea&yN|h{hPI>~f9*q{uK;9a5%HGfG+0RfrUQq{9*a+z?EBImyq(&=>v&I?Q)tCw3<3Q&mOLMmC&F6>n33Atj9k>r0`ZkTPNsx$DXdL7Qr{mP)|NTWiJZG>T_P^)m+|oy+n!ew4M>WGHhg@@T5mwxl8W;HA=|iD;a`sO!O4a-jy=w}5j)@*qXYp!0ddQ>Ka+qLlFBB5|_0CQR9j2Ro-Zs$e`h8<hVs@LkCp-am9QUuUoKB1sZ1xo|DXqh;|i3xSRG1+ooZGd*A2XD7ac_ErYbdedEvk4Bj#`K=Bf#jj@OOvvQCONO=8TBU?oQ`UR=4csz}ybx_s)A2Yi`}?`|x)x=hej5Ak!3ZNMu|Ok5idX_WBL*ntaqhfKNHv2i3G|7?{IYAaL_PhzG+FZ2D|zc(vo-fwI`5X}c45`u&4g`Neb?@K#>1P9qc2DQ01cc@c>'}, 'build_keygen_permanent.py': {'bytes': 28528, 'sha256': '2875a1e83d0d5525cfad16e85c4be8bfc8e294bf48d6a29c16692d81fd16fddd', 'z': 'c-pOf>vG~qv*3R}g@%bZf@vWxzSFHai?Q6zv<)oa{<@FHp%7AGYm5<}B;5AQnTUOseYAa&&CIHjN=RV$>`uhEL8{8C%F26Y6+i#fSjSOg7AzZV`J}C0lKXJEzgMYLK8}VH?K6A%$d=lQMUU>1EfXzb3+BeGqus6D$Y;Kxt(S3dw`9Jybd%tTY2BqCg@Lcl*1^JOk-4`wTrw?A+}VOjc<ySo2s~&XF17x-p?wdMdo8(VS{Ma)!O~q|izs{osDTG<RuPL?1Yb>U5NaQT<kNb#*Y&V}Y{1*lU(*-ufxX09u;hc|3y;Ov0v5&KIm}|Qpka+{DDU1~-mw@S$kmy9WA^WL0E24oQe)3SoCM1|?TJOfJb*dP*Na7pnkf8(c?m#a-b1)fj1&Qr^UwQ-+8=IY>~*`NY1`1wPYmtPVC60VVbE^$d4iaW4DC1f$!*{t&wvqq3F52fhu-=T@IDU!dEM?9usOXCV2NU8%v;mCUEf_L2x%E6nyW3@ckPY=Xm?Rxt)o>KGaN44lm0SZ!TMmAUI_2$8fn)rf+$Y3F$3hBt(O3ES@&6-M2KYAVUAoeq=~e$7d)=Q2u6<XR&EqC`TgFF?-#*Le*Gg3m-2HM%TH0-JZ4_RlJrG<4~tu*-_|p+pXrmA^kc#vSBN9|eH|@eTr+}ggo(?ifO~2*kHSZ7<t8{cO}rbySN`JpabdC~VobiW7Yz4cijUk_v!}e>!ksk_9023p%a%yjFAlvh5TbWKX7hE-eBQ$gA6KrIIP0LSn|NzzJ^rEC9|0dZ@x2Q>=gh<Cu?&pz+R!HS<pMr`3Ks$jZn49u*Li9?EvLIq!jT)t-^0j{oyj729J8hS$ec;IjyyI}#{f=*9cI|^(G8Z4izE>wFEA7}reU(SkHPxUnX^UW0F?nmn(yA;csQI|i1Di9;Ep&>4fZMy7f-BOGjV`rvezAroc_6`176HKAYl`j`_X-15um|LC6d1PTlY)X8FhP~yC3cH*7~0Pb!7LZ_PH}0_doUr-Akw68xEYa%i)=&w~ksT-f8QI&HeWLc)vM2_77UkroZpC{Z@1TaKCwauzzxRqJX*T_GRzW)?v$U`={(=1|Qq=!;|Jo%RM?gI-DK2Ui;W<AGE#W)?DfR+5XlW+uiAKEMTycQ+7N%^xdN)e|~zj@6V6?<N3UGaO@t=-T8d(wr8{1!J)p_9h{Gc{qwKR_4v}N>i0>qiaU*lzcBB@@NU6OSU-GgxLkrX9^EIlY|F3D4Si2j|I<|g)5v{knN72mdsL@Krt3y}ZSSi4)fwAY!>R3nT(a7~w3_V$`m+au&*_f(*8bt%<a#t3jtOIcFnriP*&D&fi~gl;AsICE$?$sIvmJOkF;PP3duKgo@~PWCJhJ|x>FP5NwE>KO(lkM!>K)y4-TBc8V8@>yxF@W+e>yv6?W6X->z?c%H=Fw>N3DZd>tH_f{C3lw9h~eR`m^@D<sGw=_P(zh5;Dpd6>|IdWZpbQ>^I%{=?uQOY`=AUeAt|O{>gr8e(E+`ZP@2|YsO9v4uEF-Q=gq4xBcd!cY2UPUOfcQxj7$r-to!tKJ(rES*r~sbvpM>yd&3j4?GxbHftZY_FD{y@bt*{=H4NU;QF(}1OMdU^mHE}|Gl^8Er3-u<g=>%?6DQf|5^vc83@KbpUpvRx_~<3tLm!Oq1oJ9LKK_)ZM8;^N$-X$wydrUJ(}q?lyCD+N+TddK(Vct52#ZEkoMJu`#AI6&K%g)^{eTg*NmC2*E;v+dgZ$bt5PRE21xXEwAAj+d-m)HplA~qoF;k~B+hIR&QN5fGllN1wIcA&>?L7wH4i3RMyop0vAd?f1Km_zz$&nFt!A>N7y2Mc-p%yioBBI?S{y!h=gdJl50ZEFQjH_eKrJWc5zI-K!c#Md9Y2VwHM9`K_xR;;5iB37fcVG_K)cd@NK&4TZ5s%FGU*RKg2Ztq->xqEgU=l?Q-D$9i$eSYS|1U;2syfg^;Gp=^jfwDFcECBYg7&%*zq@#FLE60CI;fF)Wn72iqpj!0%UAmxQm!c%#bK|$fT(X11FCb@i0YAN1e~b_2nhXxR3V08I6ZHDQ7U8Iv2z1K{`1Jme22J&3-1`=dB|Y{;EwEFWpsqA10>u5p7NlOgLfrkV%PKZIBToZAJm{x^HNxRB$a|19GbctjT$Bw~mAnh}{CvJ3zC(cG*2^?u*5f88-Y5CY1JRczJFT%oSLW7K$iy5xRa{m4b{@Yr>wBDv=%-QkK3>=JgX@tdHU9EbM=y!z2?}IqGOseMrKweoM`yg=sZY@&J?6fbJ{mL39GDmHAbIXyO(FhbZI%V}LPk3G_CgyGlv?ZH|_Zs%cBpS0p*;d7eY5LG33?&Zd*oB_(`7`04g9anE5QwY0rl=R2##$&+xNPFjbZYygQi(8Or`fyObaHB{@3oLbNN#+JYf|C(}=iM{1600K}-h#s(#)?tot!Q!~=_qx+Qm<GMe?quThfMlo0%2(ZK?^8z+H4;clz$3n`ntSJ>qXB+VuuRy}N6!e%aWe5GIckXFSer34xzX-}uaa!tMYz0+10S3rpw8$!P7fftUXnRQNSt8H{kh>vi8+~q<oGT*(1Nx!w*G=mkVJ)~L^On0f$t{xMo|)@MyRIv*K2=^Sq*V6iYw$sfxAp%t%^2jtAT&p`1hLRe~o4c7(mNBhGt;V2|$DtoGq~NOXk>V;5yNw6Yk#RSdwE%tPxhr_zGe2Yj>fp5B0`^+)yV8QxRjju>+(NJXdRZ>qk@d+`=UnQLE}mb-JPBn)dZwT~^e7lWO$_f~qOPoH#GztiL5OZZ05Wt?XIGWFTH5H>LB<zV%|)Z0e6e9HUT5WyfaI`X;!nugW0T17PU^SaT|;pagU#_O!!iXzA|&dFCHsu&nYa-*gUdYwybNsHZbiI*CWrtEOzURsBKv(71xvUE!bzL9k0ys|qe+X3X5kyRSz2@3WCTzUmHa5CzwL#~yUgF75N*<6kWJe~x++{(Y|-e42_ZR#BG&adkbJqV<ek#Cd;0@WlA55D5H5)iT+#MR=l)YY3L$2{%I2Q1yElft${?*HsbHB8_3*v81Z=&kk^Z!gLUc`tV-^d+ean(@_Pu%a`gCQTv1Og!C>t3(W)IwlE0%SA76e%oj4nao5Rx7zKYaUnk{~dkGFFD0BX1JHUJ&DGp1(Nd@ym@DOz`fF=@NK}_MIrN^pI#w-jMwQU<a1|Nv~mMP|P8+<wJeNMMmn6ZE9T$^Gj3r5vD+%y0xehd=**1%7z1xpzBsxOcwzsNOp<m!yv%1CaZn(3j3&<oe#9CuVzwb2~VhYSK!I0HeYcSsxD{Bz#A-GC3Rdw|j;jQ-&epHl$k1Ehx3P=xaOVBKvSi=;U!;D#T$-;vm8K<5rN(ScDN3^bb0kBh=E)N|s_<!bfLG+Hx5PeTybfi0-FLss-gf8x;*aSb?u3VZ#{t?lpk0f?DjFyaym8bfx&@5pcTT(R#gVaxMw__mg_@H&FTD7>=DQQaV1GCt-!Sc3HDK>-K6(`pPFAv5vun>r-Hq9!Kj4(PWAtzA`OHn|xnHY9S=%EU=pmM+HQ-msX`s+6Zhl*1WacBdD^@s;yicU<B^C|*<)g3tzR-Gnj9HMV@ppnMu$*?P?=d4rJ(3_|D|yg~or5V&yjK753=H01p2vHt)a3a>G)))0|f0Q@$X)ai_eWgEExZgVamt}kzIi(SDN`CVz~E3knu{uieZ_YWH?_H%&pTb6Fj#^(O4oq<F_YjzQO?n2|*ksK1B3lK-1hHHvN2pW8}aIQ6CU|#o5*lV~?GndR+?WTYQ-Pnrk{2PH{y#&345!h$g<RAieCJi?l+ZX+>U|uwqK>ujLV%V?-kSJ8D=Mjw)%-q_&yvYX$uoeKIO09%__scdc*J?MN_U$IF35vureYt7gZXmnBuQQH&$+FLm4^joqgDQIQ!P4bXAkq2XRzCi1j`_b;HF{{=gW_QkSk3x1&`rI2hiK{0UetMbxK8FbMgsM}m4ML(aQI3gB=~M5!6O4p-fACGC@Er(AfoexOpnmpNY-HRwwujP3Fm)xK24`1hx2)^OD!jBxT!|3?+|AT5K5{e^TYAcTnJRJZFh0giH_~_{uo0X!|Um!e{MU&i;I4*-@SCMx?k*p;y_SnOU#zSXZaZFyH?Hu#nx!oq;aiZ^UXVZJEsLL9Q$fC{e}Uk>2T;=cE=xWT{1IT6qrTwP{E@6wFGYr_!0vmeh`CZq~Hqd<!TLc2_jImVf6AI(@tPmL~Gz8>9I;$)E?m}IJ;n;z(+JF37p8qx!waybnxvSA4TNGXDjrNm);BT0nbYzz$ALf)<y&;@;2sw1uL9))p2-+!Evg35Q5QrhJnKVP{jX`^8V~>^4*^%x}pGzhc<MIqk^-HoJt6X)&EJVia2~@>$l?h92ENHuzQY95um(3_|m=XOKXo&fHs}~nd^%s;1t;_JGcQE)!%>hM_|!X7Ki)O3ipe&iTU_|qKkitEizR|=sDp7eXA8ZeviPI7r|D-pelouhFla$tKpgK2G@<$sA=hTL7UAz$?r#JD+R-Xo!+=dQ6xRb`LFNaR-l6+kM7tL1!NWqr?{y8T|~oy13K_OM^g1q&bYb3GrtOZl9(bX<iz0Xd}uYdNx1W2@A?WHLh_%*gosloSKZ4?y|4=${n2_^MK=Mq!B~WMhWFjKP)`^U^Ie`1x6*(hSh|+3Nx#}%RY9B@qPLj#0vt&T+VNN#I2Pb&lk@4XA6Idea9QY?*<Czki@49m&$gL>;~zj97$x9K@%Dy(17fpFUK9AgpmERzzE!qE%!L2*L%ml~umr7df3<tMfn$RbZZ&U>`C=X4D;z)@4j43P({)!j3J&vTHbfAC-Wy(lFMp0^D9!Jk{`*pyJDBKcuG+-?Dn}x19qKpumqJAFug1WCAiZyF_gdowW~q*GZhskEUtWSq>Z9^i-i-Pqdp9H&MQVr1^c?h<fdK>|JEABABS9Bipr<PS;G|hApk`(AIo#Awnn?J!h#LEAe=1FOlM^%s?Q06!$Og?`<rqd_n`D4f3Pw5v0<~aI)pFb;XC?eC5_ixrn4?YPr@{+kxI7$*WW9!F7@!35h>`&7L*^PfteWg;0M&boH3n)?d8V;Z9<xN@CN&y(m6opSAN~_QVC*{vF0m?LR#mi=<|;&UmH+&8?}How`vErzfooOJm;qZR_U_rE8=KP9M2p5<J&<oJo>e#}fXW5q+p28MpeIPZys_xn5!34dX06IWW%Ky}UAaorJgBGcZylgjekC9uzypcVWKX+22Fr>6@I|h<eUd>0GYxDu_3i#)r6B<QRId{v4+yy(4PBdhundv_%@sq7VIFlXJOZ0AV!Zl>rG+!H)CUZadl)X9&rPjfSLcYc$2cR_&WQPtms*in%^H|v`+r{BlPT!-$rL2BtTmXVlT~Bz5*i?dEv&SPO8ZFVIAB9*PX}5W48%27QZABxF%)4{{>P3$MX?X8HvE1DJHB376$(mbn8p?N7T~ZUTTdf*4&It<Q~*SU8Zf&29w#p_g(*HYuK@WZkOv{JzB+TGB7}IoLhCFZCx8Gj6`7z8jw=yG*+6?KiK;QCN=}N&&fxb_NL!3k+J>k6dc4ZZs)SJhL`$3X-!Z5Yww!>T{%;s}7P^uDDe%E0Rc1`H=2?q6m^FZaUkd{D1J`_8NQrkgc^eaBf|7D_Fo1yA9oX2rp~zO|W%qi}`(%$dVSQ+9ne2y##J%zi?0OcU!TyHrxO8WI&R1j6>$OecBqrIUq3{WaxrUT;zwUu>q$c*%MB^4@If%q6h(BSh#=`#Mfo*tR)YZAn_4hD(h*xMah}gM-PlT9{BhSLG4V|Kj?=kVtjb@Q6&({TPPdexZ<;W;qB>gJj6PZVT3?En>)qo~x7#%J!<E7s4rNfn#S1K4XW#&!RDauMi@E|e6h;CT82Epf>G%DCVPv~-qB!PyL=b8x^AfX;gQXS*OrqGeGKnHx%-@~6D#|HK^Q2*qSF?>S8c@YRnbMYAQ1Q!UV`Gop1SNACwnJtcBg&a~bL!5?n^|INDZhUHLKJRCZN-|~cm3yu+*7s?cd%`CSw3DAsT0@}kHOxvzh4l#A2rPrdyT>JwoshogOW*(ns`-~XVVr-?Azh7>RWrQi){(E$5rj{5qFDcm@u{+E61B7?>!O7JkXVA{n&kr@BCBetebiJdj+f7ra_w&M#WiHxk|saqx2BeBR?yO}Dzh>;(1MdIC!)U={g*xj_GF?$Evwj&bh@*5S|h`OD99~$_(!Ah@C*1dRFc^H)E#`JLPc3Yl$pr6$}R!D_LG%=yp2I#&3kN_UcO=yqYzXJfu&7Z>g%jKu`l}r8D9c9PIbW9EcXhVCSMt91hZ_V>if;b3h4h&h<ySjm68X1StC>8LqU=yR9MB=4V@542zKTR_b%pWR8`dvSpBKE`1J#(8#S(oX^5wG<yW+CJ~Z%6@%{SQdD_o6X=LC~yBg)mZmEHVR1((nm3T_adB5Q<$qzXPD|LxD8c{EDee8jdUpf>m!Fp>7837rpA)`vAa(;qx|1NT|5N@?jIuz4IH%uD%F=dh-*NY^mO9h82tj-mjh{j+g`qn5E49lZX#^xIl@X^sV$AT2vsI*ak<eb|Vmt7$9w84TsfpLGB28fif1q08VB}zt&YW$Y-kjJO+Q(1hGb`xKkI4XWCh-`SKWUCu`TDi6H#w2v;TSU2pq(;fF>}j{&A6!V7JYDw)#=?TtX;K{IPKcBWg5~FY_w#FBCn5q|;6h<45B>Fg;!@(ybbY^Ce3b^^(96fyh6u#r<Z4?YWvDVGn%$Kp&nB4N=#E1CBm5TO?t4){Wwe&#_@U=GqUvOYvvFL}ysFphLb{?Nrt={_*Hiawv9feq1_0=I2#D4?S<ZD~7H9SwrYfr<Ob$$mnf#i*bxc@$`FPjM;NR<=(RxF~MX9h#&VB1ZGK+;VO<>Tu3*5#-iyQ0X2V0a(7oDZp4mejs?!E>+MDG-Q%q@pts0JO6!t7WGy25ff&vluepaLD-WgWAUXeO?iE=KQS7i~DOv*9rTHOVFcBWiO7_T76xsyKqA?;sR5Uj%pe2??mukwxF=F17#wktTwW_0D3uc#;>Nn`t>)c?$kL2IaEW@NH+Z9&A={(yYI9;S`9>p9WNgy2@STqZU*Tw`9-?2>XsLmGF<WiR!W*r;Z0c?$EP_UhuH*>m7cW!_bxRlHO@&p-E^LT!D$(X`f)9U`l43-q}Ai^iV19kP$jxR$<7O-PP)PDcMQ9+*3<Mgy+MLTur%iAqzG{jYdg9hbZ+(y8}|LW7f?|nIr@{o0CGIx)o^Nl_g3N5FSJmPIO7Vh<*q1cs&y*+s5l<3ZB0humm-A4|>PxD;Oc1!^RANd;#G+O$y&J?|s?-_-U&DUCgV2&_;TZ4i$=h`4Qwe%3EQH;~V%&m0zOhTfEtx8_jCnhS$^4^^})Gq3H<b*!Z$L%8udiO5uEJ2S+EPD;5<bSc8TS@dN@nNjvhgVnm*k9ge@zu#^Z@20>tN_cu7J-00k((r>NO`uIX~zAv|ydcehLx1A9vLcP%1gM|iIJBw64AtM(@QmkF>iwKvtq1yKcZ?o?=19c#|twJFX2@mB#)++(SGPeH0e>%MQ2tU@yz`;*c*1=;c2L0n9`@5^84gdNl@JF6~)NlVTte>F6ivNN+cTmlfB~Ez}`ouFMx-{K+MIw7K_)83=AOKmGScET@^c$$3Tgtj*NT5NouNxyN$*fsy-SA!T*(%l>OJ1nOtA;nvC>e#bMMmLFQ0+EnCe9HO4pZu{&($Iwh2qbK*Mr_Sr`MfKFRA(f9Wkny5=)Tjk$J7Q30I}BIe1s;$*Y?=rBZKqXTi4*{i!?ol&hQP@QPf5l`Y;&&yAA>gUullc&4@;b#l*~&YmTPvJD37Kv8?Dt>9qdd5aFDEidc9cR$<ZZ71MVfmIF&B^MQPgkD()pm1hlWcT_Pea!aflhqqlZvd`X1Ctwr%S_^9G;4}QL+R9nT_J20hf*!M2_kYqSOO|USJ3WR*~Y855#>l^x;n(5jx6}T0p@*$iRI$x?QI!LWK7#BAI1bR36rhr+e)-Hp_YT$%>{$*wExA%)cxhe!DJEWo^$8Sz8H>e@Eu3?;M_(wkp&&NlWDbk`G6aox}*FHsG-19>b7)Kfrm}0N+CxpTZG+ayF3PRro_%t9U8P)kMsYvE~jiyL>-P(UTu-N4|z&0qOVjF=aBv*bw2-arfS8HDspylZpvrRTyXN@{c`@geOJBN#v!*wUgI=#b6dl1TSUNZxnz<(_lkIzM@PB+YGvlD(;xJPSEEaNYU>D9tV~dD)@*Ed&%fzAsvT11z7n_*kPNcaO6@cfzunPieRIYXYdAVB%%@p6bMwyyT~WyWuv9DCgaVYUXS@|CQV^<?D^Iur;x8rnI%n7Y%X0^Ig#_WGKeZ=0c~=y0=+STuE^l!_+Z;bvk-&pzOZuF;0VX@@qgw5~WY#p*C!`!D`ZAj>yc4laQ5zDQ@JN531}woKz-XnlJ8@W$uw-@9#Rx!6Zjc%5$_)@?up65r6=8{cAFhKEK;m7sv?IBk*$odR-Ico_@*sZJ&aMZ|mKLw0y8z3%F=u?oPsMh!bB5^1*U6LDz;b6v!nAjq7e*03jj9~b$jBaVg}``_l_p2udVnO`HM-{lyILu@R}XHHUcxE`pZDB$`-Dk<tJxT};@s5`z5>(OKC;{s9PJ|_EVmn~@<<0!+))w3K!5Euv~3=W+1p~xt1$6c7dt-MXGcfP`QcI9Wyc5mt%KHayWKu%&7jlq%sYj5N3H#X7POe19<>ioT{dgB4o(kG@J0-Mhr6GhfRb*#a>IqlyC}H&_ZqxF4Aanhxv8Bk%em-(ZMJtWE(ZZucX&LXvy<cIDOQ~w`UmW2-}jFW-P!TsajSg_3p$-29UZq%Pkhfma*qxV500ANu{)o^pO(LCb-m$uT)4JFo@~yoOGSCEs5Up<+|>qU(m-%mhLKV-%I&Yh*OP4*Eh%iB)f;#sPNiM<u{dE4z8F87Ybqeq8;3NmAq60JVNf-LQc9JCSf~XJBfL8Zvp1+1VTKKF5w3j|Xj;}FE|Q|8`cYckkXDJm=QRxZW5MDqzqq)G=iah&vOIS8gQA0gi2FvAupzIhK$|4+@YEDc7!z#FU20{ALN)96W#0YK)h~3=r$_Zj=DB@#{Zadm|IjL=Eh;8MGKs5dn~Tftm*KefUN4%E|730&2A<#R#t$r#cE!oS5d+|<UzuD5s8r?i<8yoq=*<cLor{+Me;RnU9_%Sj1Hzsvgii!Xm>wRAtU@<D``;-KSz@Fb@cvPRCY?SwZ`1zt8$YwRVfPDClkjDovY43BQaKa$^od32&)hQ<4n*=A)d}LAWxzXF34=KZMz^H}@jchE;+ipxK<C+#A+JSDRC4fKC@?Zox?~QX0zxFsnaHH#p<a4Ik--e1Buy|kzsUu%sPd_49%^WccY9R0sA>P_fBkQb?%oO`H+mt4XHgj;l$1g8&S}J4dunYGrl<?ma9C_CjG=5mr2rJr7!ur<vf(8pFm4G_mb^gYoQ%HvaJ4x;uRjF?cG}UV-!XwJLmx?Y7u<|WF5}d<&}Ixs6Ymds;ZjiEDOWbH&$d0%rvDmh{eg@VOf`GZ8-E*t!qLvUz0cR9i3BO-DS`$OY;MkXwoa08S*`Rw*}c!&#c-@$kIuU=|B9iFfVeLW?O&h3Ag`58MRpcNuA-}UF&<vw)o}$7+jtVpuBRYe$3|u*B73I9^+q0*V2Dw7`p-F0*Bg$$Nya@N_b;YzWZ2@YRo=zpCW_sKwpdEH_R@=9R?vah-tz1;syw_=%@E{)pKEC}Lky0L`1@Xt9I`QB5*X=EhY`>jh!8w&rvlDKdwm4T`b(=DoQ5%r*9*XQ;632&fs^hRTan0|{@yTg>Nl}_!@+r>`|G_)|M81MBGbDM!<cnf57olBZ%H^2>kOSq_X6C~9;TbVIh>RoutU!;?ak_+t#-c{^bI!uDx(GJ@*}4I&)S!E=7pt6AVYKKSZRpoXw&L5?Mq9;*x2K2fvJ5eAi!juu%t3kj#o6G^02nu)>nO#ZS)F)<S1{z&{KOP8vh7xl-}ZYLcFQ)B3LY-FQ(|qT5>%(4Uz>$1cc(TziA)sfjvgsUEeEo+m`*^GRiBd-i=<c!(jd6rb<heX)7K%P-{1^n#quoKCL=cZobL37hNOn<5qvz$F9A}7zTk?)!%NPNj^;{wt4A>jsSmp6=3ZRkak+OuXpF?UC&6_nK4VIh=>Z!#8!@F0L4_^GMku@zf@hhcfhliBP|bujEzlwj(}C5J90uCW0Ox^OeoMr2;h4v*NhZgP~`|yT2jr;m;lWdtU*uiqi}t9uLXE5)7mFPl<1LeL&F-b1uRN|NcGuEwMt#sr2X^vLJINFts<$!m|(Y}dd)}|PeRFv*xTGPH1p+3D9^h4Fq3X*`j(?iyF$Zy;Y1Sxdc)zJlG<v#KUO#zV&VmFLm1Hx!0BJ$(W364_X)OkY+qbY_yvAx-yH7n>_cj_yp9T9byLiAWFWTUs{Bp6qVIxMf<?V;HnV3td%p$UMoBAGQ*Ajxq87Wpew0MXeqxP8{=_ppG<Zl^jhk=8-7{|wMqv>W?{D34i~*AKllmNwAo;RzmHTbE0$3%Qu?S`WI<{`gN@<_@Oscx*UDx07+<9#yU4E;sNi?>~Ao3-P1xlzp7P_t21y3_y(Y01-(`p)sr|a(U@Pqkhu+nS!69C(aaMsJ}4P{MkL{W*jB?({wRn+Uymkvn4=TJAcjCG4=rZb>-Y$?(M@JW9Ue{#n##PJwjNA0+)hwPw?cqT7DH{qqed#-rfqRuCmg9(rNx{)P$a4nKl^(=j`ac^(E&I@f|%GkkM$4U5D7biY-L%kEZ*!3}3;vvntU~Od56T%@sJhAa^|M0Eoq_7-6ZfC*7s6){xQ3G80D6i80$4`Z*oz)6_ffKDvSiUbr>sIU8B8^n>t9F(7YJZi4_e7V{7#9!n$q?BaJ5NY>X*~D`oqw;S^7Ho!0Qno>yu~e%EGbiSW1BN4UTb+Z>gSkKWZh-5jDOSL%Vhi}S8QIonMAn?9rZ3-c?0LWEp3tMN^k2dxv}#@>nNv3iOl7qvNSQ4nWq9MGdL9-c`FMj0i|BdR{84@ZWLDJ((v{jiqKlQEaHW3x5zyr(gQ5hI!1PqTLho4rx$f%F>j?C-U>eW@GnR1?K^o#ZH}1=+lY&89p|oIEbgO^w;V@e8{v!oo<Aw<pycIkTPSxv-5PPKpd1VS2}c1Ssvyfi*tn}86EeI?9gDzmVz=+)O!7BG-fT`tD8k!!H=>wDXs6nS5CX9LHc+uJv3|Y`v8rE8L`_K<mFSy4!(e|+FLUl*Ou_a(e-pc5zv2d!pG{E}0<V_|mW6XFLMd~3=I3?Ko6fIr$hiY6vIr+wZn=&{3Jt7+D7%WKaKr^5DTiGC%pKjp7Y4T2JiMVof=xg`>0V?Ya4(T;HcJT=Ld;4`fz;+mZ@_T+fz)7IkjGzA$IW*e)b+DA7RQfLhboB0Z*3&m?`gn;b+Am+a9LoF-=4O3F%*bOTzP>(V~YF%tmJ#(G3k}@-&mQ^mAScJ>i{>ir2vDWeAqv{xSEKSCl%--Ymxtp=|@!14gBtYcVE)5vWNFv%rRTY6#G*mgO>rSza5cz;!kbodNApK9N6c1LkK7<MW(Fi&QaH3NG0L_8uvkJOBfpkH@Q=TJ9f&D-wJFkc_D}$@v)k=?d0#b6*CZ~)5dj9TlqJI_G4F1p%D7<tEUQ+1SF!Y!CZThKWDCghh{>lO^SE?U|BM6lVNa!=wS&J!8sj%I!v#;<G$s)ie8aR5MXeL71e9h+l4l73FXS=!McD%CaCXZL9u$-4wy#q&edi4>3Hi3srovMW_0-jk29291kxV>Lk;X{<{js+3F)3Y_E&6z2OFltG0c8vJz5zQ&I$!E#V|u|x`c)NCH%wjS^xYTui($6Ht`!Ov*Dnlze{0ks<T2dUKVvzn3RgWrXnCkkAVcQVan$sTe@xWqTo&x&I%=oC1g&4xG9;%&rEEChK^Y(2`K*pPk4|y7h+DibO#{33nT-UzsqY|Hz7cIuo=ZMY+rveMSG!VkEdx#FgSkeC0?H-Z}PQDu8S>zb)=$s^_OtA0ooGY=HArqV78S%N3~f_Nt!S_3?<ehFW>Ryk4j|QPFHhrB_e(wqLi?#GGQ)yi(iI8FIt@JkejXF78(zLk*st#(*41aP^k1Tz7f@N3dT&YNEYSnJF4|;su%iIk;e@62bzqMA8j)7zrJK-zmSy2=+;U#x^#!y4<|O>!)1KI3Q_*CSZr)4_jpbDEnW6A{mfTw^S;4SCg&_W0}BO6i;5{(ZRh6kT2J1MH#cxfR{Rp1{A#fR8jnu*(qe-};XGPqBy5!1dMsEa+ynu^U|)4V!+wcbP^?+}a!^SxH5i~=Y{yYx1Y~wuZ3Ddptfk^XhT6uJZVCd@@sR>)gxcO7Oy6<nH?the(jA^{bMy{k0@jpN`C;VR-v0$b{|wg'}, 'compact_ui_patch.py': {'bytes': 10425, 'sha256': '80480d1aab0ee1c2bfed2ac00ff46f5eda99672a3c77f7e7151a8d9941f29123', 'z': 'c-qZc?{4G95&y2In5alZ;UwBp>^q;YP9V#=vvIbi%JLO03K%PLC2dS`dEAwJN)w=cgaSo?_Dg|2MLzXm?g{z`o&7_al&C*WE=2^x63Lm_*_q$Y%+9i0F2AJ<xFYv71}1nwB=y1L(};MoetQ8P34P|{-B&=OC}8-s^?K0h1CQC5g(QH>*6IEML_~TMx6}=T1;_~npNWVIG7KmTXDsmHfyeg(rBWOQrrc*ElvRU}&T(YL5wS2t=~2wTp`LV0*BmaUWK5wQQzChcv>akO<&uJ6<B)}8xTg!D@3T-y5(FrUexTk=G9J36a=Ba@#eAxin*?kKY#Q-cLJu!X_V<Jc^{7<x0wM&o&CGjhHhnsp3F<qY4<3z_#OiSg@Dm|nspQiU@X(_UD!>ChlZP4vWJm)`7s3e$*W<HLI!IB~H`xg9e|7>5L!&-1VS*NpTxoZ&dad^0u65l$@AmJ`yO(Fj@HyH~QBiU7xv0SB;OJ3nVbu%~Q#p%696F{^fCg8C*OYdRs!>}xa&c#!?1<R23gZ=<Gr2&$m5KC|y~>oZa1V+1#^}&JwD?qk1&7?b!Y3`u<9<Wtq@u+P>4?V^g(UJ&5#rxT`awE0^w9O;_@pwEqxw<BXe^M}a3waXoGQ??c{pNY_pEbz`v$)F0?Ih*{z2KL?`I?sPL}5NW$RtHU#%b*B%%StPWIK<z3X>=cYD$AoZX#vUU&PQJ8N~T+;8Abz=tHL!JG*kx6T#Dt@S`b8t3CeFQ$UVa|#GU@Zv=zIf5(n5tE1zfdE!m9tHeC0Nw_KJuU%{7^o&zu!yQeNbCxV>iWuDjvqPA{b~)=_jCK5Tpv}duPU{4y82TjpwTo8jW6wYa{XKj&@A=H(2I;`5}oEv_!^oAa16~R8be*R+U?Hu0Pp<%{9@3lfsALgKpDfiuQ>O&a8@Lf0j&%6EiF(Xk*H^fn!aQ7!O<Lw7b=yMVs8)55p@_4JRZuJ2Wq7QfrBGI0?B9I1SE;aRAP9NDuVEcyq~FHB_$7G7;x|2O{a0mLQ3LGvfxNOF>+7TiqAc9<b;XptCY(SDlc?nMnkE6?PNJzT-6tU>|PIAmxX+9Vxkt1W4~Qxvrhl+U8g^|Xy<rx7BK==CFU$vThZS&Up*3&sc_I!b@X#%RLuxFHReIpq(X_kG^Q{Y%SOnPs!0u0ASi$Q=Re9@$!-t^PP4I<uFV4;I|fr5iCaO?CXsMP7(eJn%2VRqk7Eqpz7ekfyMun~`li?FZyP6Bc4$QVw~-u!m_&e_QQ^f*=Nc!ImlOK(dXMHsZgVXz`hz30`0+dI-yF~rp*<4PKqWKG%SttcwHlOfI)lN*^_v@jkAL|$z}wCr;Hveu(=T$X7NKVPjtMqofdaKs+<nu%?rbzoH*5#YyT4=tEkt8y4)w1#ip|HK6&=Po;wqe+fL7$)#m&X(Wd}o3suxD5>?0K=D;S{?d3EE1f-sd^j5;|x<+JX!vd~#;(1P}Pr~URA%J57jYs{k5KO>UhVr$gE04*L5F;Ks#L9=m$_g|`*tz%?Cc+F4n|2Hm{g`|#kh<9I~@;UXlSwfe8PUGk?-7GzNVV+1H)yE{-QCt(5{uHLp#wa^eEN1#DDHJdrZsRex)@V^F&O=t8gMxTDi&P1%%N!FV%i0xy<p$jL&^Mi%at(T|>&|7(WW;r$-AXc0TuOKytSJ_%x&!SL0lHFQ5`R2|D8{>2C5S3MRQ*ijS1Rx6x_p8bS1H%G`njKU0vqx94(lTfDzNV!>Nt`VR+6d$oy3c}QWm{|B_*=pEi9!LWrNwP+d=271}2(s9dXHa3bS>4ug*fr>j~SFecr6D^Ou?BytxvUzQzEGJCzut&@u4QD8SXI_A^*JQe7x$YqUZ?=FEqe&-7(xSB0gk_ODxB5q+E$eLfiUZcNRpz3y9ICK%aul-kNL1rAsS<wnonT1*j7?XL`22`<K%c@lqO3d7vj>b->rCb3$>vO;0IB5;eRD{s38^k^(iB~72CWhRUV5sm9=e^TIh^iyJ<`M!Gqy-xoMVUD${vW-c7^DlARYRZ4Vyb>n!5)Q#`FEaco*6qSX8I}3|VSP&C`@#g1m0yI%{i>;lx6plQ;%yoN3d7x_lzSHXk2PeXb3tM#tS00lqJ93bzHWXD$d+{H%K4Equc8r?lbmS%ScndiTje4ZR;If{*{sScwMo;ZvvLD2Yb8(AM=Ta{XA>hTr?_xJxxvIK&Etf6$*qkON*RCFgs>#!p<gtk+)V6>A5bB6&jtua^Xu*a1R3F`n8z^Ey(E>pVj55)sK70CqGGbv>$&(C)AutLs{mp*(<*&olAA>k1tfG;j%cnf{$)!RE1E3GlgAL4(I*`md1*xPU#LRXk{ZG-PE$Dxs_3%`5!;-M5#;Y#HGqb?`;cl;-hiGR5Tq-p<Ql6z&OEv?KWZZ^wiNI~I%Z*?a#Y%}5qU|)pC>RCrkYh)*#@}jW0=sK7y+xwq_pFpDtgR9vYtGtdxm`TEKS|0n>x$jdDH9O?44oB6>#DU)$SBD!nK4sS9c>rj@AqynsChcDV+-gmEnAjs8T&FRh{6Kd5X>)u|Pq6CixWM?~y<!<#p+8tucSadgpXr_M6o?>o%y2cz_!)v75(I5cjR4m*?N+5kpm{GYnFyX@vVD-I%^<U3FB{!kIpBJ0G9x$wsl7ZFco}$j$x5y5O_PHNOT0*RGot<?@~|b;}dhP!zMdLe^5l!COi6V7d)ASQcWjr?%YqU4=hqOHJJSw6KU2TGez1;XSIKNEWYPCR9(5gg}A^vQWijq;^D!=D>BoWfqw&P@?8sRd35SSyB^A+!_oy$Mh8@gHs<>O^wP%;6zCmqCL^wYjrwMh2KIGzWWY7TYB7*&VJP#ZlLw}2vmGlkg%=(G`UY=tgKWXzX$?4CczDsOf)^XP|#Vi1xy(l?9rxb=AP+8<vLBtkeUwt=%hM8fwGT$)??{8(TNtIsCAO5x{@0bXI=j((PoEMYeKrQWGrZ#KA_@som0MoM%H`kqYdFHB2;Q+`i-R^W(d@o)toBM0+LkmWUXuA8KUn?d1)z~Wn5!~Ophyt;-=nKzO$$#T(R(+vhhUfc44lok&x`(o=!M)=2kmP$3%}6g4Y}a)FuKAp4^<uAAk4}pscpNAAk4{{;I;W6m~^AtTtOykUoRF=$efWT6!&A)#V~<6xJnq_$1Lml_?0I)M3j_$<Ojl$u*G4yIITpI^WDZhN33xsyQvMwV$!%kLxY@1ZyUeGqy9Pw06xJ@_YOH`%>u>rie@$s86Y!@ZvtDZ6s&U%MO>$%MNqrWh)161ri#D!}i*f%a>-`?UC3Q$${I3O@0u$LypDo^oqo2SEMk9cbUyyZf|chQ4nn?{0n8i*iEEWytp@-!lO{>ea*j-=1`MZH`^Bbnz4rbL++pm9rOz9%^S37Kov@yHHVTb+y@)EE4Z->aN29yL~HlYfSK9;I@z+*t~WG14h!-12?sbx4}67q;IUsv3212*>$mip(xHmcvvHrfiMN^8XItAn)0mFwoa*8t=}Z6jUw`}S`c|}gKSHtOeSfstyZl84*+7#$W?VgmS<CvAbILqt(HW&N0$tF$j7cbP`-idpNpMHr9npw>e|}K?NsxciAP07k1omonTi!2FpL7g2pd*<@>+>y0U(dOpDlpY|pJdtSmkJ=!Qv*lH!*s3g6gQ%u5HF&&aUwhXn#_=vHumKZ7#76(f)@f-v&1$@&9#y$CR(h^7->zoQfwbKs~c=HEH2I;Gxu<*3VCVapA;YVDyw47iMUG@Cnx58texJXy6z^gOx<1G4qAhY?zI(_z5(_SGfB-WV4_z15}18$&AyQ5iV0~RK6iwxsi{+~x)b`rXJaaGZ&vyr+`VB5'}, 'lab04_patch.py': {'bytes': 6582, 'sha256': '935802c2f8c945d14d8c012c61d2fdc6df80ed3dc66b184dfed8cf73f82906fc', 'z': 'c-q}r>u%$?75?w1;Hbb#LKJzDN!zUl?n1GZjFF6O_>ykW6ap>LHXE7Ll9Ur;Fu*>`K3boohq^ejqj-|t>7V+?j7^E>`kjx5Cx&4Rd3aA0I>+}!Y)}(jkqx>ej0mi_K<l#>O0Wu-h_iTuA}SLu@hm1t@>GNbJ#cX^6C4t^(U`IokLa9|2!(u=#6*#OaUaksl?pBKnt)s>;nmYqL>_UdN{I<&63wZQ%5C(?nh2zL8ZL=MYPnSlzr%Z;DhDM?&Ip1%3db>4lrsl`CP8qFBwaAd7U-UAq}wnIqcInJr5#$vbcX0E;X<Jy{LCLbu40!cK}h+?kI9NKHPK60B7f2-9xSocA{vb_1~0UTa5*CL6dbbr$B-o25WAK6*l0v#4)F_#B^@3|4kHgvjAtaaTMY!CB~`L5-H@kDS@43Lt<rh+;9dKqB`}p_SBZJ;oxeW|{GYwfB=Gv3PlHh~@-L=izuQ9QQ6~P#M3#9Zm9VrR`^dD-T(lr66%0vNkR*oOS*2Acc5W<Al6Vt<koRYn;9NN?%;=m*<p?4jDZ;{X+=lN>bA>5uLdu&9Kt~gzz0zoc?aj~d#0wQ&Q?+sbjn~*LePdi9>{1!bX-q7;*2f!v)Vt{U-Qea!0DksvdXwAWb8kHE^)CxoLe3OqsExrF90iIzDvPiXaL5*IGgb5BANStO5>fnc%tX*N2Al$X6b%7)3~)2!JSLc-p+EZU_5J=NnDzp{@10-!UDQT%982=ibTYB}^LwP+G4p9Zs(j8<8b=+@=5*n9{qyN1`r!v;WVtY0@=FTJt?D}$*WS%wWP?4(jL0lq9A~AP5CKU8AJMdTFakdz!()-)G(zk5?g!Kz^soF|g#PpEZwPr|NTj5?;4c9rgz17ds;>WptU3o@bg%sEsy%y(5&~ow+JP<-02~o(5*go=*m}Dowhr3*3@rgWL=<7-f-ZCd+gmMA4la(O8%iFmtg<X)0$jxKil7+*-~%~rfS5GV+?f(lkgw=`qqzsi6ie4|(8;NTK2Ilp*U157L&{!GOKHUR%aK_d0H~ze_}eu`AB>=p5el04<4Frm9ym~HL=wWZD+pLP=k*y5@6$vAgZz?Gp%=)U3m`|f$thP5z`P{j@Ih@l7#$vS;flq~I{ENd2c4e$2toSW2irkPq*-_zGlbKEM;px+G$dt$;;3z!wHOd78?Y&zEHxWgmW_`8jwDfIsLNDZhTrduZikQq)ENwK(b&6zuU@~4M*d*v_u+>Ii-C?B=)flrf}3R)9U<fHj&+EDgws%y!1$AQeER3Vv|#y_lESCm<0Xc@g;bw~Vv{HcbHu|`pG0pFo&a;tT~f;E79vUw2ls02V@2b*%(UFWg9OmC5)F|22n`<Kj7K=sM;`_tYs7D1ZstgU6Xq>>`|_fN8uag|yr7KAB@`LF4;%?AT{xly-@w_Ct<)FBmxG=+n`oHMVqo#Siq$6XNHnQ_1Q&Ee0+<we{{rn#Bz3<5m5*i{MWD|(n3Ix~M}$K#Jq@7?O5(@`luq>FRRx#*@h!q2919}gC}OHs<TI2V5dZbXC*QrAzHdeS&#UT>R@Qf}uKE;yeJZ;8)1~P5%w!MhOVGyW^MYvqg#1S;l|II1sZyNj24|y<MbJ>9!KioH>wDMQVBPP2MEMzlW8IR2E(Yr|dlh8H6c*DYf^-~b?K_&s{2?!wd^rHumRz)V4!89wRO}tAdY8W~HNFR|1NPrvgO&P{VXb!w9~ubgGqP@A`ZMZsrppu#!>pQJ)aMANim$S!EtiU@L|IVel0>eNH5IWYrHyVXPP0ApRKQh4l=5mfKC$1E?OzdrCG^Ft`dqZ&8b9q<oa%d_$lAhbCP_eN3OPmBdTEfyyLe)$C6!Lrou=@A5x=TwuL)~amkWvFl6c9zRp;XWb>eC(Y6rp2^V~XS*~pb@i;Bvknz!sl#Xuz;YS?$1s`BOm-E0TEg@ef*mdC<*P9U0ApoI69ckVA$Nj3P{NqrHQKcIMf?KFW0p~-`P?20itiKK<<QqNo;Y1{j&Ok?$oE@TQPqRY1z&QbQ7r8yS*f)0;}Q*6z@g93c83E$DP`|FMExb8+OcA$2<F3#?-*SQM3;Z;^SFSO5E#ZKA3gSt=S*xoHr&W2E5&<Q>F_(jqAT%i8>S4h;@yC~6{OD*zIz&)FVwDmY88yeV6ldts{VAIq$|M~$zT@;?p399nHF*3-<BGX~loA{$(JeZC;{@%y{q)C;VsV5nS#uwkTE|cXFeM-t#S=1R^U-!nnLBDE@`yeRzm-Ua<j<eZNBVV`k4G9O{-29#>=MD_B{m)~Z%Y8$1gW=%1*V&)P<YI!iMfhdQp2WRA$faTXp{~fP#=CI*d8ErbZrd^|B&RLkGTOG4%&E=N69Grx1%{A3r|97Hce}#2MPXHB3TXHshkHb65w<2VboNz2Ptu=D%#SsHzb%~z%%q-Lx)QI+WJ%bKzRqu~=Mr=aAB_FZpx+IiXzbkUTup~i|1U6G5#KpngF;Pi&>oht`)BL;<X^2ug}bshG~nQ^f@f<pdgb3<`u&O(7uSP-lwi{%PAw=`jEj6`!@rWd>xY1Jg%_l@cyN+5^)NFd(I(JaGZOegkGeC^1`Ft!0|;+GL4*6aigS$m6F0#^5-XEj08MZO=Qtpzs%X0!l%2pq!4RrU<PI?3wYO4s)}JC=7fNq991Y-Z7W5#oLFbd#zx2CBKq8|1`)qDrSPP9|(|nchmAyL^_1tcIH&&I6`IB<I9KiKm=Pa|NT(rMA+J#t|36zM=tpPOSYOCD}&A9ri45D#tm?il3bm~jIiSzkk3os$UIDKfgjk6c`91eTVNr2wog+HDIy)K}*7+`<)CY?{a!}#Ja3a-p9krv*KpSvWF5nX_4%WnJ^x+Ujh'}, 'lab06_shared_form_patch.py': {'bytes': 9922, 'sha256': '21c69a9699caf5f86292c03f8e02dc536ec76177247f791f7fdeac4368f7886b', 'z': 'c-q}sZFAbn75>hzIN^Sfn1Gz5N!r>&I~dD06ATovGnv~v%z_r!YoXPw1UB{cOn*y%T7OB;?&=+Zand`}slOyhyJydyea>@UR@G|tYS16S7rKQTa!<u6I4tmaK&CEj%$Ce`pxZis_ZfmE5!7j{xI^K#0|8%)8HG>~FPL+&A|d0RRjIUm-`zsL*Zl@$9#R4Hkp&_17D~)VAf6WZ349XHmNWq70f7w_Y|f|yAzk@g5V3{n8W*oTaB&~_WJWC*FIfO{=2Gw|j)w=qLY(gl9@1HebGcv(<`FljLu>FQz~A7|4MR0?tz}?UIw3e5r+7RBvJRIx;U5$g2twkzQb(MzpdJ-OX-vSUxHFG>Ap~sU$!E;LUo6~Om1?zGnG3#B!d*56CN&RXfIlnI|Cc0?uPT+9OM(DK%7&L{u50c(ru{ghzO-BIv;z3&<Csdtp>q(_cX7`X?#-wf(#Nn4Q;KG$b#2u;xMWJ*Xx@^A0W?95vu1qlg{B@{Q*YT^4|vmr_j<hi6NCk{sL;GRx^4~ai^*kwcr$7B+SmQz<htLzfG4%yGpzKXHJ_x&=c-;o&~Pn0y?&&*Sy1<Vtx_4bE;{{*l-2~pFk($+f|8J)ufvdg_-3m9V^-TkyEV39Y~Kv}!`AQ{e6hb(@nG9+yEm@G`Bm*K*^EyX)FO^^$LNEZm6sWleQX6Z?0apO&F;I1PI=<y1{!|>1cC_LawMLLS<6g6IYIo<1Y#*p8~5lsGwy|gy8)VFMG(+yZ?+`f0x^lF!Ep4FW+esGCx|hc!I#AO+~p5|7$-A{3!FUN%9+rAKm`G<)AAg_ne%5W5r&6r4(#DgtA|#Z+;%2*uXWzFFKY0Vj8PVf7m`~a<3X9#LHwwi*=Fh3Hg~x&zg~C7_MxGr7R{?6{}Ri|IqfB#-BUy!dMzyoFFQ5clf+a${<-iwx6qNw<u>%a%7tQmNVjJMf9wrC`)l4C5FLtdPeCzlKwacE1f#^oh6QVco}^IXK9DUUWkZ-N7ln``_BM!rD+{z%L~;txa!lk^1e~={^CYh!xFqUQSRyMpu)zOWMf`^kTqzdlcp%})gf@g+0Uwbwq*oM$F5$$>X`fDo&6NvHId>`Xe*Pu3`i<Ok6P}dCpUa*1cjSmfk9K~&?C@7IN*-d;U2~iL`Q0zI5*W&HZxjwDsdua0cKW?ZYcLr0@9Ycs?KgOHjQ7WXsN^Ul;W{v@{jWWH2$I`RGc1%GBr60-$3nZ7;5rE>Dg^Ald)|36rAVNIoS_xh7W@S$BA{d&1%@uns+9R#1l>Uz%av1cg?g%e7BE_2Ox^Nz2t)g>gKo(^cbmgMW)CysNwX|4>j{<FSP(>>73B@IG;6>ZVO2^wW)Ei^%hyM8^=o-r;V*}87Q~v?YCp=Gr4e8cxXOU_TpoiWf0CIH$~q7W4(V6AkrLfxu7)w&xn$IJtVMK4HEV{HCW^R3E}S#5I%;g9Kuciyy`kSVsr{M-b34IZUo$TYw*<uTKrlaid|Rs?+G8RmQe;QQ-kjr{%<k8|k`hQUcPwC2=3>TeO6IoiI-?F!TygON6>E=)!b8H4Dm)ZsW+-v6LxZP~(qxp$O_hEp0^=LjAX^|l)*l<<N`5TjDN91HO-5erfv-xdjz#%*d!SnQ2+t~0@K}2IzjwhA))YCvd;j4rU|}H$mb)T&r3?PB>s|GGukyQmTDITs#!1PK8IQ^?E$DGjb(NCu>~SuYN003G?XWZcwp&={tST`n|1~i)T?^b(9bUHYPRf(DaGAs%TklAS2PdhhDy-26OPVTzc}cH7#<9pn#M?eBsZjk7s*HkfBfH3&FqB;pf5|<n3WI=b)N^+WY8qflgL~pUpwf!(Kh)voc5Gk71}$1~ry%*Cv?69>L%PNUaeQr$Y@m<0R;qy#7^swP%EP5DSX5c!tbHV2nWdp2v(nJgh`#{sO1(fCGA&|~q_|kdB%bqyZsX15%ym{ew4L96)*5Gp5~<5Pq>HZ3OG_OU1$gu!H_()jC`<l|4&E0GpXy9HE5N$5hvQDW)qPP&0mQa96I<1}NK;@PFi$f*k6ap|K>2<Ll$C>AoPefOD@0JobEr=}Csm-Bz3f2h5P!e8UX0knS_f8nCE4!KMya49c}5))$0EjGvRO<iasA?e%V)$z{)oCynBmk_F&J)re2c5D<?BOi@{{5!*(gN<;%*iWaS@9)@~A5p7IcNFlw-kwc^)nhbtK{p3x(;Xn(7owg<>Stfw<_J&bBe*u1owtPL8@If2_j;!`c<yMs?y;>o&A1X|=o)E|3M<eC4||q`3Jda}Yfz4hwXB7_F^ZaSfFZMjdc0NV9#Ca*zEQclVmHhNkRCAaXuKK0k$j|MOp9_u9j61GFogx7uHB2c;EXEVF=~vVH*k6|%`QoI)AKb|n|Ea~tRe&_(C+(jH2M(UnrFPhcNd(3b&-fV^A4O}$4f#LN)62p+r&Rf?7cc>rIqO+?J9E`O8_bRGIjV0Ms$3%(j}2d%wR)Tr+5(bTX@-ustIf>^R-cBz;7=j9cCcakgF&G7`+KG?EL5uTzy!ur1cU76r)2c@(Tb_}{pB_FeLX&JY#zZFqqs^x*!@1V3HhZM*hswq(2+rTJdyFbWWX9Z-6jJeaYO#^R^Ux)T++#lNM)djjZ5>)X5!%|wSOR40pZz6|G(C67kGLF3W!T27En!Z92r}4d$5nWio=AHEk+WnhBt38&RG*m!g`p!t+x*6(rF!%U{yDBx~(<Bl)Y4t89O2%Yp|LwLjv@Z;OIrS4<vPaxD!5!g32wE!8@z12SM5r$RFopo1!(vT?K-~g*;GlDeg*<`z8p~fAvAs5~)ULUEMVIKSPBi8-$r<txxv&QLm<`f-alOLhGov6W#sw1QoQB&|dHw3^W<T_7%+=C1ZIA*6H$>#!sI%4>(Z_E6-80JdlyMBRfm~}IUT#6hrT$*IKeqqG_ZsoW8eD~7c{>rE@T-nvBjLEuN8t&#@!b>i^Nw%h@0<N!>)7v=9<_E#-#_O~fdqh+5p6K9fl()1Hqw(>QC!kFd>D`|(=)%21nXc#-xkDCrJ)PB7bGUv$?<=+ELrR|G<h}Lh?!p!mCFjVKefoDYD__>ve$%RY%h=;k$mc)6YLY2;D8J@SR(NG+{M%o*1kj3jkv5a1r5+IXiU23)UxE)BqOU=JRf|nvrp5=c+!g8)1+;J&rOf4Fq@PHtYuCu_g9>sz&NSewEso2Fk2a*xOx=w2gizz^7evLo7CH2eDP^kUb@I$!I*iz`*^EuX6ZIY%fC1GYa(~n*5v@hv>*-c!>FE!ox-S{W^d6GQ<p}d{ZR;Acx<=F@|%fn|Lf$YGa7YzS75x21tuS1n3?Z0jN^&bsHrbEFmRQy;_eMnF|wwUjwGX;fZ9tzSdr4?3RAjCe<%~Lk=;deNQsdtjKl!O_mw`zu?fM&?V#IfOI1qtH^ARrW9NI7D77K-tEGvip@~d!Odanhg7Yx>IwxE<<;Oj_cPEB)-IEz#oh*DFoFJkl1O)>3<ObigqAbb!m28NnS^a5DQ_8bs{W_6~po7e~jD}5P9nKqnid0pf&ouXCUWLzm^x&p``jWMJ{Ym?})w{Bzm6ST_lPax`{&1&UtH^*)hF(e<?!%|g#%c7qlcj%0>RCz##SGY5(np6ako3%2-hU0X+CDkzWx1H=%6|Zo1_GM'}, 'overlay/app/src/lab04/res/drawable/gpos_gold_key_icon.xml': {'bytes': 2201, 'sha256': 'ba5561c4983430c27323d9f5d7a242631943fb9eee10eac6f9a70e1fe5aa806a', 'z': 'c-o~_U32O-5Pi?DP}Nr(EZLSsCgcu~(mpuTGWVfv-W05WC&p%Eh1~r69@!Ymy^y3+W~?)NysQ22?hZF!zHLgfGqx$}YE0Q6qQq3oIxni#n7+8DP|+{9S2sJebhRZ=u9|CI<+d*JF<m>iy&evm<=Sj?GuZQkWxW~d?eox@X1M3*6~S*WT)!5%Tf<wV@-02EYg4S&uBT57c7=J}*4F)bFr+`c`|W5>Z(Hk|pTdy*`p55I$;3MHb-AwV@|sk7_eM6_8C&R*xS})xdDV79Hpc0)ESBWiyai-sDr2FQlgFac_KoDls&EYn!~Nx3?be4No{F-Z)n#qR^k){a86O=3^on=d=`p?MX%Lf4#W)u%@`68kN-~dX&*CA_@sROOTy$dWb+Xu7Ec_+yeGhc_QAk|G)8s-(B2Wm4<An1F;7=}mNRW8P;vvxSkio*^LUpXy$&|MMqey$-g^(I&>u1vkHJz%vWJ<q#+kfH#r)N`%_P?${{@o;}Nio)D1z3!v2b?}DfKLiAl0GGzJ|n<_F%LL>MgX4@0JhzI$E<u~&FdFSnhjc}YYjA0^|E=yC<P?9`n4juA#M6AQ=_-gLQfbWYsx}DmWDJ-U1G{EG}LLSWHeJ#d7)H%5P$zBD=IV7+cCBEOO^jvs{dS2kpvu_2Z&R0FL^7;Q4b(9kbnnruUH^`m!pmeq){u4L=PY{kO1iND3HF(We*CU2qfTG?G>`v9-}IDwfk#K(}bRKf1h%;cG|UDE#&=1cz;S1Pa__kpAr?M3DFFFAPB|*Ps~Yl%7mWkqkiAjT+C8&ch*(RI#-zZcz-b(F*;>JPkqi6W`B~%v#ye;b(I9k{#xbz9K}$5*2!ch?zlMXBu#^4gfGu}5CD}N0JA1#4-)%DMm?lZfjQvelVw#X>*RbGB1rtAQ#}aL`R~BHlA;HJr6A)TQmDW@74L;{I<WKkJerO!4eSTw`pGf9FseRM*5$+wBQ$Jh=;KB63!8}a@=i|w$4+K4h*5bayS<8?EZe<`8pj@dtT)5%kH+oQKM`PKGX'}, 'premium_felt_theme_patch.py': {'bytes': 5148, 'sha256': '0bfb27b66551a25a673207be63bb3d61247b0eecab354f2f7815902c5fe1ef42', 'z': 'c-oa%-E!i}5x(as#y%I4HnNQPwK+wqFz9$G+dzRho6TlRC8Pl+2uWu&vX|^}Rh}h}mM2N~NCIpFc6?zWsr&o-Z+d$4%h_d`@XHwsFKPHl;*D5FVYPIAettU|PRJeIkOy}~d5gqRA};PbH{}LNqLh2|A_{{I`Si$=)D1q7*bS%<6t2Qs8l}<@-?H#AT2T^(#0?4k!4kp3g-#M0yWABNB)lkQ)W7@#FxVV^k&NQOWnsq??2(C$@lW^BHA?o9CB%<tLc&OpS;_+cl7)$Ig8<Pxq0b}clg{W)CoZbGXbt6SH>9B;9;dEgQK*xMlY}iovZ9;BC=DX=#F+qC5s{cjf_ehXh&WrY&<zrUOzhzZT}Z=K7(Io#`v|j0UG5Wa>4pmmP!P4!oJVWoIP+AboH`C+>p0>93<RSke^SaHE!|`puvw-7QNx=;d<3_pk{7s1LhL17)6Y@htJV*X#)zS{N(BC5cwH*}LVD3`wz(XEv|t{Yq<lf6um$mkFaWc+j5v4)X$*-Z6HB`FkHqOL0ImIi10<(j^hh}b0>b8Jsg}A$5=l`Xw{#m3p9Tz+HbkvllOb?d%9Vy@0NjHMHj%j`^cjGo7cJtud_`s~2pGiiVon1=7MxPZ(UZ&9BuQs}3MMSTc}QE}6Xro4I2B+l^^MY~b8p$UMcPD_0Z|nh7M|svLDp|>;bk`pB5v@-Of|1{QmN^rTG4)0bn>ov1w=u-(gbl$Kf*EU46OSXdR5S?nL4Rg57WHWs8m53m}-?%OkY0trMLTfb@Zr={~CwM4k*=7sfw|vn5Xz2rnc348IcC4noUqOua7u)K<NtYD??DstJ*2PPPc0f>{qs;TBE6x<`KR_N|<A_2};t)7ktIv>r^+u#5$&X$8t;*yusjA%g3;fR0P;lzkUmUpc;Uo4$`%w)}Kyl<t@n}g)6L@N}+I&=Rh)>Cg!n;6>uO{hq8}6<pydsj`1AKd`%V%B=LYhhZL%2p>TbSr}zu$6Bf_6??3kd<dOwD8%<4zr0cIb0cHhqPM$S1M}m`&gQIcHitGum!6B9vnYSGKpyjiLkx(I(5_QM0XFY;nBMA`5n%d{6G_s<to7(dc^WSB_Uemn77#(6Tv3)@st5zk$2`46k!&IR9v1)4j2v=AmWo$5JLpy2YF$5FyWa47GHjhTq=kAj`3+OxER_b-RGyqWMEUUN|F)d?-Vq|O0qfz}RTP<tH$ksf_W;W0iv$|z_*STX+k}IoHu41UF+6U}D3RIPC;0o=!%Hyr!L;^EQLW#>MY}S9I4CjbX#pLiQAMutrJ1wA#C%T;IFe*5g;cyW|3+5T6+i7Rqn{2mtMJhTYYy1GkH?W=V*y`B*;lSyPM&se{vhmDeW}}5m3Y!!4>|HhO{}U&F{z=Yu@27po8gy>%_i$h?>f*c!aazONWm6pMT)u(lYUr-1E@!u6;-g|{wL*_?Vi-qnTyK@exhl-9Bhc2#Og<eQLCQzCEm)2LV?GU{nC`3ZFbkZ(ot10T*oX9R0|v+_p`Cc8A`c|E<kNXJ=&OSM5G|4ju91ts;x!vhA&^Q8_%4inUbHqAaC|U;1l{8R{;MK$&O#yqN=4OimqFp|MqcI1csRIqI)mPL*zaKm?)zPt4Mi)6+;F2V_Tk7JXLG#E3P?MFpCwz$Im5973AU{+Y+=rWWq%&Rr9YYU2e&&mCCR2&H3r{wa^8RqyeI{7XMH9A{r7)}HRz7Nj&LWu>2&X=qjOF9fUmu2=AE@GIoV~wDr*Apxe-w++K41?&{Z6dvz|ioiFiliMQJG7pkl~hD#&Wvm*9?kO3vEE-02)LZm#6e&SW?pcP*zk?*C@z@IU3{IX`Q(e}cldR=xiHS=n)+)o2E%ao~DX&5hR0ZDipsX}8}C(qQQP-k(f6_fF5cw>vq*tBkkyT|~g#`-O(C?xL~KPJ69ng&}>-nPhV#!@>R6;^0T%1R6a-i^F~=WarC{US=KQ1HJMxdBU{<k^!7s;Gihu5%`Y0mAN#MIAB8Ft1C)l8v04w<|)lcAyBz6+J0IVJPv56Zt=CVHr{U`POgUj01|AEr(JtGwqE$1IqSE-sjfcLWWeDEhWuYF-m&RB9=SHp+OzNbX5}!sQF%>i@=Q*}-dns=-M=XR2o-%MFE2O?#S^|v2c0P_;c@@(u$l+3mb$}xSmE8zox!b@I|WC{l!sUlc~eUStZK)L;*FXeYFqLwuEW_DH!n9kx8ft&?|kNoZNtkH43;>_W(^^Lc8PvrW7@r%vw*5v>y5Sfs><69wxY?`2S~@=uJi1fV93oh$q4qJ?~}hJ=~)xIKgc?Z^|$`So<Lw6*wV&d#&A3+`b++4pq*QdUjQ5|QrJ7Z$cO#8t)yapaiwgFvz=`Qg=Y4A->w+eMktK+3QqrOc9YetE<JIg)m{bfE6Q&(89R0ha@d4Ck3SX2pGXs>Rm2n5Dfno^&T)rFh`hj@{A*QKsY+|V7WEe$LCJ#PBulqaZz!$&tBsM}Z#_1oU65JLSkfOpgSH^l*HE4t`V6<!V`$*vhky!J2YOhPLTB-nmJFt{{odsi-@6<)jyVhhAo3fIMz5gqFKCp%mU}M!4@0oeNd'}, 'protected_original/gpos_gold_key_icon.xml': {'bytes': 2201, 'sha256': 'ba5561c4983430c27323d9f5d7a242631943fb9eee10eac6f9a70e1fe5aa806a', 'z': 'c-o~_U32O-5Pi?DP}Nr(EZLSsCgcu~(mpuTGWVfv-W05WC&p%Eh1~r69@!Ymy^y3+W~?)NysQ22?hZF!zHLgfGqx$}YE0Q6qQq3oIxni#n7+8DP|+{9S2sJebhRZ=u9|CI<+d*JF<m>iy&evm<=Sj?GuZQkWxW~d?eox@X1M3*6~S*WT)!5%Tf<wV@-02EYg4S&uBT57c7=J}*4F)bFr+`c`|W5>Z(Hk|pTdy*`p55I$;3MHb-AwV@|sk7_eM6_8C&R*xS})xdDV79Hpc0)ESBWiyai-sDr2FQlgFac_KoDls&EYn!~Nx3?be4No{F-Z)n#qR^k){a86O=3^on=d=`p?MX%Lf4#W)u%@`68kN-~dX&*CA_@sROOTy$dWb+Xu7Ec_+yeGhc_QAk|G)8s-(B2Wm4<An1F;7=}mNRW8P;vvxSkio*^LUpXy$&|MMqey$-g^(I&>u1vkHJz%vWJ<q#+kfH#r)N`%_P?${{@o;}Nio)D1z3!v2b?}DfKLiAl0GGzJ|n<_F%LL>MgX4@0JhzI$E<u~&FdFSnhjc}YYjA0^|E=yC<P?9`n4juA#M6AQ=_-gLQfbWYsx}DmWDJ-U1G{EG}LLSWHeJ#d7)H%5P$zBD=IV7+cCBEOO^jvs{dS2kpvu_2Z&R0FL^7;Q4b(9kbnnruUH^`m!pmeq){u4L=PY{kO1iND3HF(We*CU2qfTG?G>`v9-}IDwfk#K(}bRKf1h%;cG|UDE#&=1cz;S1Pa__kpAr?M3DFFFAPB|*Ps~Yl%7mWkqkiAjT+C8&ch*(RI#-zZcz-b(F*;>JPkqi6W`B~%v#ye;b(I9k{#xbz9K}$5*2!ch?zlMXBu#^4gfGu}5CD}N0JA1#4-)%DMm?lZfjQvelVw#X>*RbGB1rtAQ#}aL`R~BHlA;HJr6A)TQmDW@74L;{I<WKkJerO!4eSTw`pGf9FseRM*5$+wBQ$Jh=;KB63!8}a@=i|w$4+K4h*5bayS<8?EZe<`8pj@dtT)5%kH+oQKM`PKGX'}, 'overlay/java/com/gpos/keymakerlab/Lab04OfflineUpdater.java': {'bytes': 11280, 'sha256': '28ea67382613f93f46cfb38bef1e8870245b408db8bc38be60e4fbd2cbe6cb79', 'z': 'c-pmE-EQMH7QW9@Fa~y3?l_uEW;)w8bqmLFQX`3N#P+mBcM!-DZF3`wsz^EUwgLJO`viNj57sByb4co6axz$~FOpay4-e1p$Bzje_ug4i;_{8X3c0ZF>2BlP)5v!grw0dY6Y@wBC-5T9JlhFFyXQ)_WpZ~~`_iY8JZFy2SGDgaH1Jrk8U~UEvNFQu>bV_m?1|QE7zpY3AT%BO4`=JxjN9W_hOwN=h&r1_L7%bClD}ZsjT6Ans4_C3(w;}G@*M1W7Bk<gya*${Wgd;}DU}ioA}S*un70C{XR(w#XnH%NkMbj<51FSD^IR~Wp4L4a2351=-`CnT8PGUcP&bYsDC`?51eoZYt*DU2F|lO6-HRe;Cu&|?bJszY58iz71sN}wJ_~4vj2{9T9eEMk(trqOLyrVo!6OoftH|*vSviuDC69<)Q^ExI;k!q!duPY*NvNG>ACND|h;Cull1g_?1zARXqh^5P9(Z(5K){NET$n8gE&)CvkP1Rg?rE!&a!?Y-e}LT(Oc<f$Em`3Bgy{i}WIP}qb(w%aP|}+NJ;3!HA;`6}IDT)oIuAWqJ0iaw5ct4!$=p<$B$HwP>aI7rB3<(K-P=<&C<LqE?hAu`4vOFOelmmKA76w1Z;wyjr@xDn^{gbPiIXOGbx;y)YQb344bjm`7A9!(12DGGFd=opL&bLxQE2b<?R4#&eEFd`Mr|xW6=;O!gh;{HH8!*=yXlm5?-Vs{8?)m_u9>itiD1E^MbZ&k4!qABBYmsI!rQzhp0vhWj3jr>xuCu9-pa4dmc&x^qR)dRTiNG>v-u_Y{daQM3Td=)0;onUoBkR*z9<a5xbA%%-?sCz@Uzj$XtlIu$PeS|bHZaOp!ASbBDtcwOB&d%4v|qz+ouH?5tVTiWY3-o+NLfehg}lHzTeKgXnWMBl3F=|5fxPCALs&2Lgqrt0ec1DBK^$LzwBOrHXM)c#*@M5?tI*z-wZ~xoB%!3c08{SJ6!Q-mrU&UW`oP|?ayjz@9cU|odwFwb|KgYT9eOQm9KBM0ko>5OzVU{aw2yPC8(7X@#YPg@(oRE!?brnlBzBUeS}^LFDF-m@W9`Z2PW6V(M1N5)#Glw!JXd>Zw5qy5_VZRsI-Ge89B**20zVidv`egZuawJFzqN~>D2k<Q_=DGdGV$?#i1O0Cy#_G@~x-bj+0El*pFnAWEVWTr6TsFrS<NlwW?hWdmc=1kY`~{i`29}_n^+3IDja1$_bGT!x&4JwQmR0`St8>e1-Xe^GH`mVDjCD26+y@A;Y>!Z0=7F0rBdpn(aD)OQFJhHW_h9RwsaV24&u(m?cX{zn7<pu8e>VjC{zIZb`vxnywcZn1jGsfC5%|u~g~)n!5K`HdC=!^0&G=B2XY<yzrS=Lt<e^gEAG-KmYho%?2=#W@~V`XMwejzAM>Dm2NPJ$CR10F^k)m(T-F@P)%HN-%E2FpIB)ifdTpsG~{y@S#1bIAB*{siyNcfQLMZoS|v*-adD^x+f2Z8FaV~0o4k5Ok{6qMk43_2w=2_iosRf}P9cL`29GWc(fwdsCkVJCE|^5-V1?EQOaUs|b$S(ylx$b41KUgA0u;Wln_d7<WbKGG$SFKTlPUNC@oBZDKlF~EQPzo4?NV}pAt2(o`W_u-<=`BYZTLIa@04>i0EYbLJ_MH4ws}Z{+$<}Jy&4VD2*@K!>^^#(#60=8R%)RnM%y(}mGvGaDaq}<4xI-W-I!5@bg6Zs%EO(czkDJKpS$-)S@r1M$=^PF^{IXi*0iAh)x#Py!Lkq%D79^sY)U-r5$f8}+or85Zz)H<?l#F!OrpnqmjJ+LjDq!o!dL1E0E*=1jQDKBWTR2=gF$KQJkaWQ$T4)HJu|e&?FU%=B~zXb_6S+}u~=I*GoKEc&G9X4?&}XPumuAQ&p8nr!0xq1$U$ru`%xFmEnDuU>P!Miz+lrXjvIv-$m{7;?~*lrw3Kc26R27>RWAiw-K^5=8Kz-0b{lgVE04^<X%q=ts*XwPK@<n$V9xgRiRLC&gDb0p5u;nJ;b=PRU0;)rgWKW7aBxoMlXF0Ft!Jl?gFaxG`)ej7f-Gx`3c84oqm4PS)mpXCR6n9WSyt+|E%I9X`ZZ~hKmYi*I)o-COVwrdfz&3Z7=J@>it+2~#;i~X?eD<^(2XF;o+Sqy@oS7T4XpgDNVcHBSrhtDDNuU$1Tg}qU1FtC4oA@d_EuMDFk7<bm16m<V^y*I{}3RRW57OC7SUxasAue|cA$C_9-*Nl!JkvM34J;O$H1b`m>higuaYFwU=e{d#A(H}8O(#Wj<ng4hAvzmL=AM&NT$`+fY~bI;ljDLp^PZ}1X#h;E<rL^W`-?NQzYD!nt1Vj-s+|X!C57#DmC-8Sx?K$Az?<Kibe?AyRd3*3cj-vshyI7_T^x9HyvJ%db2rT_y)-l4SmO@n;PjoeQZ&SfNk(iZvg-$mUQCCHM;SoE9&D#ZY2}<2QLPSIb4yYPjVzI0}Kr+09F{g^=TxLLcr(3G7s$(tBcyH$tuOkxn0x?P&|pws0oKU3F!)z27vPv{Hp_RL?0kNGQZ_zhFLIls;Jj!4xYG%Xg1M{CpL6OUQF$XCV6UyozjjAWC9+!o|Rvlb%rxb&8n?fL;Ow?W5S@EVM}M!>`jJ8je5niQo5i%)#jmPCd2k=u##&SmQ6&8Q=OVw_xO~sZ!4qW;p^As(q7c<7xw8H^-OUF&D2;@m}^UZ28t>MH(wE+svbcJwRYF!SE(uIltydh?hrJ44pEsDrs`QvAqOVmoYgV{bv4B%enofW1}`&AJO92_KmR7z{uLO)29XCx*!%&VDT=oi0AL+;L2X#q#de7j8XHk7DG-|&I=vIiHILXoX@NGj$<I8F(hBQ@A$ef1H$0XusG%ePrUX6$h#ij;tJ)2F9MKgB-cn6`sw1vTeZUiz*LhIAI&HkeJbj%}Au0B#Utq!oD=Yv>#DbXSmoVrigJU(4*8HI%X;tu)MdX4<BkQDTs-sqcZf-{3wajw~@o!V0TwtM_84yf9rALmJG7Dx;4zYzXp@@PuJg5ztLp?8HeuYv}Qz;>yA3;t7f>7Y$u$w4fwfElcRz|}~)CmSL0iM`0`cOG2r6jfu5PmuwkL>CB)!lG3Bj0t&$p`Z4RsA0KVHO*r@K!s%cn5>@P7TORL%HYsusxGl=H4f(3M|OzTXPTB!5j}D<np-OSvhPk_BQmTFhYt%b|N~VvTu5$-sRwKKDru>e;mO%eR4M)&u{yKX{WJd%p(RpI1;cWQ+mF^8r6u`+WUZdfxop9rE6xCNzD@WtsXFFBgLB3X1s#XP@X=Iy_-qZ&)`X?(pj+tV>3gOV%W#4b>e<gZK29We2Z6Zf*5$@*`LpsR;~$I`qzGFUck_1O8J<?RGbOS<{?7%qqi?%V&A+WW4wk?I48UQgbg2=>e^8U*pLMQm}rSLbmQy@#4lBMt9267ZJm<Q0FoVShWwzCtS@d;u5A-b1(MTykNNG;uBUbXf3@y;G_T7XgR`N;+rOmVEhxY*1sXAuYN?^J+w7_K(Zq?IjR3r$e(Acff2`G51oqFfZ^q|?yNmht^_{6(HEL=-FmHNcn6DVkm82>pAAV^J*qSUiDp`7=b_4O;w39@1K`_QtA~s#Rkr}QbwsUNAp1a0)X{IennYKnatXEeW{iyiN*1{2*&R3)+HggTfu>|iSbf4ju_i@QpKDm}m<|WScxU-L>O?I{vyTG+z?q{*Hrv16#uZ5Ft$h5!g5+2T=#^bltr2rKnXpqHeSSt~yqE+3?Sv3-LQ*Ad>@=M=Q9l7wYM|fj?d8etxyZ-$4b}*WqHr_Ne!kKqqXf6Nu+68XrGrW1Oms}W6LjA3xDCFZ=#2wFdMBbKZB6Lzab+jrCrbs;O^38@x%PgnwlW?IaJiu=A94nUqrmUwWIV<7?NXCnQ(${AZeO}rLNjG>mz6s@C0`ocgl0G(3msv#uryTDq4Zr0Ii?e{^8?UJ?r**4CyMZQv>}gFFJT*hm3<l(|&*RI8$GzNY1I_+Yt}?+xM^Lnm%-)~jD$M~*k+*pUBzG^N_=K7(2>rZx;c#4c?_InF&>2cDZpSx>+gf|C%1cIk?rI?W7o2prmCYtzGzZ3wSaryPbDug8j#0#;yd6G+3D^HMl<pVgmfThx(C0pnEVUr{o*X|e;q&!}uUztt`a&1W<K>4uB~!a2LwcFL<dBuVr-vVViRR+%bb5CFy!+{ww`ZkKIhB*X887o)^Q*UCpL{y4>6vMt?515ZUbfqZUF?tsXeO7L@v_t-E4&uo(V0o5Te^LA##xEl`R(Y}hTtLzHY_~NV}C^eq8zdXuY)9k|4<7>+r*{~12&Gd^#4)X^J%B`m*bPiR%iR_<jXJHRo+zClIy8iwm%*G7v}mX%>'}, 'overlay/java/com/gpos/keymakerlab/Lab04UpdatePolicy.java': {'bytes': 1128, 'sha256': '867789c10353b455fc5ded1c386119e67dbae09779fd73b9553c0f9747c1ca32', 'z': 'c-obdO>f&U42JLi6--Y~;JF>JTbILt?J!^{iUr#x$bpvWgo`YBl$^|4^WP`utBxIPtqz7v3J=Bi6)RM0ToNc-rpwB@bWKf(YZ8sweH3w7S@G}#H<;F*b^1XB8y7OSlL>sK+F_<C0b3NBP1w|i{Toltw{gJQudMKI^lS}OLOCn+l){4zf4m8M2n8Kj0YiRkWu3z0HY(Vl2BpzC_=4HpyKhw<&OTbrs)0WdgcVA7R<N<0gV4{Kg=SdNjF*Pwfwm;^%nO?(unA|iru=iBz%i!K<lHhtY>#`v(zXlxPU1pW$sv5^ox(4LW{s!$V!n6=A3AW!bLtE~rp8AJ+QkLLod#h#1ygGcPfsxF#M7V<Y8Q9<9*-~X=vQL5!G$f%NY%o=`SeRs)jAj7eB`1aA>#q7O1CEN4Lv-b^k#g2ai6{z@P0bb?G?oj=ELR)D{JQiP6?qK*6z#L6{N3YCpWOG&q+0zrC-5l3U9BmdinqI=68#KUF|YGpp6c5cyjd$Jh_H^jpdJZrrE7XK#_PZ_LB=GyAr)xops;szo%gy3~L<T>Mq(ve*tg)XXO'}, 'GPOS_KeyGen_v2_2_AutoPasswords_SlimRename_SourcePatch.py': {'bytes': 9951, 'sha256': '93add68aa5316178dcd06d3d13be26308f48b5f4e0232ff2a553fc7569bcfefb', 'z': 'c-qBU-E!N;6~5O~Y?TX=2@PAc>?l&z4n#r}V-jEqP>PylFc7dLHwFO&04Xyb&-4{KlgrL@rWbv%JV76!-!2v)NbygtJC(;If!*`7XU~4;2RJ@HZubq7yrYXY4amHqG)NTsESXS`3_BzVXR%9Pgn_>xt`m67b5crv`^&E+ifKaQIZX%)lGO2i5X?^q=13yt=x8tth#(CEl1?aLN$7*#tCP{p$89G`==6b8ehJcu##1MtLHZ@>IV@1!l+9VXP=0de&XIa;X#>H8eqc$;f-&hbpIkZbX-vB6)vMDwal>ikxM^Knzl9L$r$Qm)F`)4aCyL^5PQ9Z-5E=Q-_@x_03zEi8kc>hMq$~^)g|tE}EeKPRuyIh&7fHex3PfRy`_zqTnqZmMge7v(Byv)BLcE-qr3v*%#F?d&FlN6{;=sn_Va9wIVHOE%f@Ms7>Lf7P@$vByn+pCDCz<%{;b;_xQ_hxO5INSz<<XJr!+^vTf^S0KtHRzXn^G-~!?<>SMDQ13%F)r0M@JA6`HoBNFmP!#iQPI0xfTI^#D_Dbl48nN0QD~k<|u9mo>fe&i9t3h#(#H7PBIGq7dtGWWnD&<kDTeJbE19M*P51X=$d_P4E2`%QL^|{$(X{7vp5jqq>k04W+yeNJ{&G`VrtJD_7v`6JJLV+Ql#q8P8dBAyHzYRNpov#)U=`-mi?`ItJ<b995gklRRkt5LbV{QL@}H54Fm6#xn#rw$0rYAh`kF)UmNsPUDGXl*s(QTz3OT$kf-sCUR3G_G7*kzFIhDQnrd|n-B$bkfpNQ;BhGF!rcN5h$`r?;pL@3!xbY&wal3Nd_p_+Vx1&zp(?uUXQ6~@LF8^KI!Y!sQ&P!Y{lzeC~r+ygGGK(eOGB4kGcy&4yULGs%Bn%U(M(?XD@^bhgz#kfOxdiy~4?+sDfE7tl_@EPD+q1nEenW6_2}dHaYkN0aHBGI@H>hOl+Y{Ru*rwJT4m#Goecd(g>|Vz-J9@iP$gPYsC231wkefD6E4d2LpwiZKZJ=5jvF;2acxj{$X?Mn;W#%(?X{UCv<E?wUuUgF;=%*WYYuN90n!*jFB0!QccbiKv6F0t)Jc#3C>%0Y-B{-mA056;1$auu%J4%5&X$mOjkVrq^`~ZSSAQT|+7{;Dt_Q<?3kWHAg*o0~5Q3V@CBf@bI+b#HHE&%BDC;?K0GaPJB$<*{cxND_S$(I|gI?^?xzLzKoO>c2xADGV%^DU!~N*h>FyC}>Aq@Be)5;&g6$EzC|?IM69Qonj^A$*845sqUgn&9~HWdOYMZS{yBx(*Lb4+{}&5Hsq+&(cMNQAnNfVdWUW)Too*(9&86G>)IpTI~XB6*>U8{!c4^`H~nBk6-{5Y%0rO@H~rvP=5j3Vc0&t9AHnJq}(?=Fl1Q6a(!inIt2*8Fk>Jo4S>r~f^+5`pT$mKIW3$h;n6PSanxO9l|kK=^g+z&7ZjJ$HLJ%vPY|rGHk&xDb#m1%t$KwSH*1dtH<XPhY1NCWr>C`DbDz5fD-3oqHiD+l-1l9Win~{JPG0<hd@SZmNZGul%6LVw8jrR@yW5W00dm!3(7ae-ms!|MW1b%IyanG}CD`{Va8+xo#FA`@=?76gPMA+gbxEbrpW#ADwIse)doI`9mxM96EiL*XU17O8-wgve^YqZ^g~`>}ov=Awr7H!--DJ&8QnylLf{B<vOMpX<A@SH~L}QMu%Y!pwJdIX}>C7oVRZ|cl=Ygp>B2ff6nn5|=C=O46FAhZ+{w&3PIsgmJ%sN{UP$B&|OsSh9IY}qw(+$*Tfkz`?0au^qX@=b7M1bSTR&eC8@^WV~TFDQ*Eztmhxucufz>)!Q8;cU+J_~j8L$&5qB4}oKRc!CENXfKix<}q=_s3#&pIiQ3r21@XFS8)aXt%rC|H#a1$hucqOY8NGfjYSV95&t{{JEjvKUBE5yK3Dp$bceGTh_DRqRu5*O~=pJl%i(zk_)6CBB99ZVG)0)48a{?G~_`&U?ZBO%C0@j*C1?{mmpmhP$%v>i*P2&S)MmkS8hhm7-_zY3=^c5_^y$U%luvL##&J$2{z$;DFCiSE60x}0HzemAFEf*mUi8~`SxA6r}zIfFs<S3-FNqYb{<?5g5wGM>HRbaqo0wz%;t|D7QZxJpT2qf_1QPa7i-LU>p&?G(Bwbp0LDc{9Yg4)Fzoh8<*?);lm7lkk}ReVp`S=nakFvyV@WP{q{;w`3{zfR;OqA}jpEZ_oKA4>tFLOSp&^^_J^K+vxg`|NTurM`R0-f^9n|5)SjMVaD`z&cjOKb}My*P|a?YotqtCPZmD2uaDOw4rdzy7)v<e@;p2Y}MD9$4IBT1Y&cqCa$olJSxC`Pg3JRpY<wF5!9;v@&TGOwkfAU}kC#5TTOBzq@~TAlFk*YZ2Re#=A9KH^t$^7?l}5c9y))@-w{HkVc5AzB91Uzc=}aXym*<mER{mE2DIc9r&Psbf<`;C!x*exxAGBW>?FF=|W9791~r2$m@s%vF>jT&+6sqcwFmvN=7BjnurY_7B#2vPs;VHJvt2dYwsx_low)4T|n(Nq*Q|Wh~eEu(oO6WSexF@3XvG)AiYGrT;Wmyeaoqv)k#}S3}D(bh9{+S{`mrPrZmtS-_^VsR%gY23=5|O{XyjxtQ`!8|r#MQ83QydK4|fK$k@$Vt2pAZr-SRTdS;eZ>CPnJGW~s9C`PUK2CpNSlB(SWjBqMW)HL;?~j$1=^%AQdCGVvWF)fXIS=oCDdG-0Bn7fw5HA#(WXsGeCtmV0SJ|Bk{r0zi5|Z_>w0qK1-)V!&liLM43Je(-tzi?XR>$fBIE`*=U%K_LzyJEzO+wc0?~rn>cDq+<^W8p4re;}y4O6z@R-|nhTalQLi^H@Rdq|~C`UE9D?=j&2JED<$eBa^T09Pit!LL4%((wBl|GK0@bfT5d%-Ub2Yc$oa&<+*EJM+fqOBTlUb+@ByTve{2CYpVQ-r|Xw7}%pP?@{)|;|3f-?mkIH-d%Ps%Oiz7c+0{>rrzmxtoyxIc}6>Q<N8bU8u`jcBOh^{D<w+?J9m#;ZD1}Ni(9q2<sBcSn<vUE!LrD@U-0q~`Sbf^5=Oh!$~iRla46aBnL6_39&d4@P<F#9PW^(nHo^UeN<x@uag7#Ps>zUI>{3?eY>=CKNJ<J)KnUt&CyF>fUU+k5)qWrT-bDcg7}A>^bFUj&lt038;su7g>Xmptrj&L!ra#YEEFP;BH8!gMIgQzfm5S_L`WG_Jfp5G~w<_cO3AbFTCl=M?fcm^u70((<9pjAmdC|itdI+T2IQ^=&a|LEjBm2uwNJ)j`+3>m6AK=KtpNOgQhbfk3ibA-uVWd>a<wcw==iJ-nyx{<-8)!yf(>Dqg1AC-pA^gy#^*g!_G0RHd?6ma^!iy>8F2HI7pb&cC(lEDkeNQCW7P)fLAz}|(E4L&OTssh%;W*Ls=HR}MjDR$azThvWZ66f_HosgI`vo!2M7=}f^Wr%-aa@-sSpt#6JUKl>%EWUg%$jqb_e0*9V<{%NK8ujWjQ1oEK<Ph{#w&7;k2(=oS&tic?ru7kRu@nFRujeb<08mT&OmZ<wugyK3uOqrHuSwswdWT~+ZElx>+A{3Qq6_EwmJyx$Y<I&mZtC5`I&XoE|oX1l1jc=)%k6qvaWTXt@HLmWxH}4X&RXp@&wzK!O_tY?Y+Y^`ESa&?YjC~)^}KOc%@l)nx@;lNHo_L!dqz~eu+nuQP#K4AA2I}c!@KNOp3mgZ(KMiXu>#=&%#7GK%7yE)D9)W%)u>>rLqgb%aSEWs9pWM58T&`^cf$&ubY4W!}xX2|2(fMl*%|ZD%o;b`<<_7u%Xs7OiMfwx0h9)syA<VyJ_VS{qjwcwU<Ul%!hLemNtKvrcT0H8qHF1Ar&kQU-B1h%JXX%rTN)tnL$w(FDVq3*vVpw#2Yr|eOl4-S{)Z!?W}T53+UI%-cEV)HbO}QML2PiNh;qjYq3j^F|_(a%htZ@n3l<3JK*8?Zh+7s<?%xKa{D_trG@cV5NtjjuIh#yGA}E$boAn^Qj_m5l=ORySxU3n{G<Maq`a^4l_({dIE^=N1%V<6Xtj`_Oy~!Xjd9?swWEInSQX56'}}

class Hold(Exception): pass

def sha(data):return hashlib.sha256(data).hexdigest()
def blob(data):return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\x00'+data).hexdigest()
def securepath(name):
    p=pathlib.PurePosixPath(name)
    if (not name or name.startswith('/') or '\\' in name or not name.isascii() or
        any(part.startswith('.') or part in ('','..') for part in p.parts)):
        raise Hold('UNSAFE_SOURCE_PATH')
    return p

def guarded_get(url,headers=None,max_bytes=350000):
    if not url.startswith('https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/'):
        raise Hold('WRONG_BAKERY_ENDPOINT')
    req=urllib.request.Request(url,headers=headers or {})
    with urllib.request.urlopen(req,timeout=40) as resp:
        if resp.status != 200 or resp.geturl()!=url:raise Hold('WRONG_HTTP_RESPONSE_OR_REDIRECT')
        data=resp.read(max_bytes+1)
    if not data or len(data)>max_bytes:raise Hold('BAKERY_PAYLOAD_TOO_LARGE')
    return data

def existing_source_pins():
    raw=zlib.decompress(base64.b85decode(PERMANENT_FILES['SOURCE_PINS.json']['z']))
    if sha(raw)!=PERMANENT_FILES['SOURCE_PINS.json']['sha256']:raise Hold('EMBEDDED_PINS_CHANGED')
    return json.loads(raw)

def fetch_and_verify_original():
    keyfile=pathlib.Path.home()/'GPOS/Hands/s8.key'
    if not keyfile.is_file() or keyfile.is_symlink():raise Hold('EXISTING_HANDS_KEY_MISSING')
    key=keyfile.read_text('ascii').strip()
    if not re.fullmatch('[A-Za-z0-9+/]{43}=',key):raise Hold('EXISTING_HANDS_KEY_INVALID')
    head={'x-gpos-hands-device':DEVICE,'x-gpos-hands-key':key,
          'User-Agent':'GPOS-KeyGen-Permanent/1'}
    manifest=json.loads(guarded_get(BASE+'/bundle',head))
    if manifest.get('commit')!=COMMIT or manifest.get('parts')!=4:
        raise Hold('ORIGINAL_BAKERY_MANIFEST_ID_CHANGED')
    pins=existing_source_pins()
    if pins.get('commit')!=COMMIT or len(pins['protected_file_blobs'])!=22:
        raise Hold('ORIGINAL_SOURCE_PINS_WRONG')
    source={}
    for i in range(4):
        part=json.loads(guarded_get(PARTS_BASE+str(i)+'/bundle',head))
        if part.get('commit')!=COMMIT or part.get('part')!=i:
            raise Hold('ORIGINAL_SOURCE_PART_MISMATCH')
        for rel,val in part.get('source',{}).items():
            if rel in source or not isinstance(val,str):raise Hold('DUPLICATE_OR_INVALID_SOURCE')
            securepath(rel)
            source[rel]=val
    head={};key=''
    if set(source)!=set(pins['protected_file_blobs']):raise Hold('ORIGINAL_22_FILE_SET_CHANGED')
    for rel,val in source.items():
        if blob(val.encode('utf-8'))!=pins['protected_file_blobs'][rel]:
            raise Hold('ORIGINAL_GIT_BLOB_MISMATCH:'+rel)
    return source,pins

def trusted_stage(root,source,pins):
    if root.exists() or root.is_symlink():raise Hold('STAGING_COLLISION')
    root.mkdir(mode=0o700,parents=True)
    for rel,val in source.items():
        dest=root/securepath(rel)
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(val.encode('utf-8'))
        if blob(dest.read_bytes())!=pins['protected_file_blobs'][rel]:raise Hold('STAGING_FILE_MISMATCH:'+rel)

def stage_permanent_code(root):
    if root.exists() or root.is_symlink():raise Hold('PERMANENT_CODE_COLLISION')
    root.mkdir(mode=0o700,parents=True)
    for name,rec in PERMANENT_FILES.items():
        securepath(name)
        raw=zlib.decompress(base64.b85decode(rec['z']))
        if len(raw)!=rec['bytes'] or sha(raw)!=rec['sha256']:
            raise Hold('EMBEDDED_PERMANENT_SOURCE_CHANGED:'+name)
        dest=root/name;dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(raw)
    # AUSWEISE: require real offline updater + policy, not a narrated string guard.
    if any(not (root/name).is_file() for name in (
            'overlay/java/com/gpos/keymakerlab/Lab04OfflineUpdater.java',
            'overlay/java/com/gpos/keymakerlab/Lab04UpdatePolicy.java')):
        raise Hold('PERMANENT_OFFLINE_UPDATER_COMPONENTS_MISSING')
    builder=(root/'build_keygen_permanent.py').read_text('utf-8')
    # Enforce exactly one permanent package, no throwaway signing, no install.
    if ("APP_ID='com.gpos.keymakerlab.permanent'" not in builder or
        'PERMANENT_UNSIGNED_APK_BUILT_OWNER_SIGNER_CUSTODY_HOLD' not in builder or
        "'productionKeyUseAuthorized':False" not in builder or
        'ONE_OFF_DEBUG_KEY_ONLY' in builder or
        "'lab06PermanentCreationApproved':True" not in builder or
        'GPOS_KeyGen_PERMANENT_v2_UNSIGNED.apk' not in builder):
        raise Hold('PERMANENT_PRODUCT_SOURCE_OR_OWNER_GATE_MISMATCH')


def prepare_existing_toolchain(root):
    # Existing Lil Baker helpers must be visible BEFORE checking tool availability.
    base=RUN_ROOT
    os.environ['PATH']=str(base/'bin')+os.pathsep+os.environ.get('PATH','')
    for name in ('java','javac','aapt2','d8'):
        if not shutil.which(name):raise Hold('MISSING_EXISTING_NATIVE_TOOL:'+name)
    if not shutil.which('zipalign'):raise Hold('MISSING_EXISTING_NATIVE_TOOL:zipalign')
    sdk=base/'sdk/platforms/android-35/android.jar'
    if not sdk.is_file() or sdk.is_symlink() or sdk.stat().st_size<1000000:
        raise Hold('MISSING_EXISTING_ANDROID35_PLATFORM_JAR')
    for name in ('bcprov-1.80.jar','bcutil-1.80.jar','bcpkix-1.80.jar'):
        f=base/'recipe/deps'/name
        if not f.is_file():raise Hold('MISSING_EXISTING_BOUNCY_CASTLE:'+name)
    candidates=sorted((base/'runs').glob('LAB04_*/downloaded-dependency/documentfile-1.0.1.aar'),reverse=True)
    doc=next((p for p in candidates if p.is_file() and not p.is_symlink()),None)
    if doc is None:
        other=base/'recipe/deps/documentfile-1.0.1.aar'
        if other.is_file() and not other.is_symlink():doc=other
    if doc is None:raise Hold('MISSING_EXISTING_ANDROIDX_DOCUMENTFILE_AAR')
    return sdk,doc

def keep_unsigned_private(apk):
    # No unsigned/noninstallable product goes to phone Downloads.
    if not apk.is_file() or apk.is_symlink():raise Hold('UNSIGNED_APK_NOT_FOUND')
    digest=sha(apk.read_bytes())
    print('GPOS_KEYGEN_V2_UNSIGNED='+str(apk),flush=True)
    print('GPOS_KEYGEN_UNSIGNED_SHA256='+digest,flush=True)
    print('NEXT=VERIFY_EXISTING_GPOSKEY1_SIGNER_AND_IN_PLACE_UPDATE',flush=True)
    return digest


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--bake-once',action='store_true')
    ap.add_argument('--selftest',action='store_true')
    args=ap.parse_args()
    if args.selftest:
        base=pathlib.Path(tempfile.mkdtemp(prefix='gpos-permanent-selftest-'))
        try:
            stage_permanent_code(base/'recipe')
            assert len(PERMANENT_FILES)==14
            assert existing_source_pins()['commit']==COMMIT
            print('GPOS_PERMANENT_SELFTEST=PASS')
            return 0
        finally:shutil.rmtree(base)
    if not args.bake_once:raise Hold('SAFE_DEFAULT_REQUIRES_BAKE_ONCE')
    os.umask(0o077)
    # Exactly one new run, preserving all previously proven source/installed apps.
    base=RUN_ROOT/'runs'
    base.mkdir(parents=True,exist_ok=True)
    job=pathlib.Path(tempfile.mkdtemp(prefix='PERMANENT_',dir=str(base)))
    status='HOLD';reason='NO_NATIVE_BUILD';sha_apk=None
    try:
        source,pins=fetch_and_verify_original()
        trusted_stage(job/'original',source,pins)
        stage_permanent_code(job/'recipe')
        sdk,doc=prepare_existing_toolchain(job/'recipe')
        # Dependencies are read-only links/copies from the existing bakery, no download.
        dep=job/'recipe/deps';dep.mkdir()
        for name in ('bcprov-1.80.jar','bcutil-1.80.jar','bcpkix-1.80.jar'):
            f=RUN_ROOT/'recipe/deps'/name
            shutil.copy2(f,dep/name)
        out=job/'native-out'
        cmd=[sys.executable,str(job/'recipe/build_keygen_permanent.py'),'--project',str(job/'original'),
             '--out',str(out),'--android-jar',str(sdk),'--documentfile-aar',str(doc)]
        p=subprocess.run(cmd,check=False,timeout=1200)
        receipt=out/'PACEMAKER_KEYGEN_LAB04.json'
        if p.returncode or not receipt.is_file():raise Hold('NATIVE_BUILDER_HOLD:'+str(p.returncode))
        native=json.loads(receipt.read_text('utf-8'))
        if (native.get('status')!='PERMANENT_UNSIGNED_APK_BUILT_OWNER_SIGNER_CUSTODY_HOLD' or
            native.get('appId')!='com.gpos.keymakerlab.permanent' or
            native.get('productionKeyUseAuthorized') is not False or
            native.get('lab06PermanentCreationApproved') is not True or
            native.get('signing')!='GPOSKEY1_EXISTING_CERT_REQUIRED' or native.get('runtimeVerified') is not False):
            raise Hold('NATIVE_BUILDER_RECEIPT_SCOPE_FAIL')
        apk=out/'GPOS_KeyGen_PERMANENT_v2_UNSIGNED.apk'
        if not apk.is_file() or sha(apk.read_bytes())!=native.get('apkSha256'):
            raise Hold('SIGNED_APK_DIGEST_MISMATCH')
        sha_apk=keep_unsigned_private(apk)
        status='STAGED_UNSIGNED';reason='REAL_FIRST_KEYGEN_SIGNER_AND_CUSTODY_REQUIRED'
        print('GPOS_PERMANENT=UNSIGNED_NATIVE_BUILD_PASS; OWNER_CUSTODY_HOLD; APK_SHA256='+sha_apk,flush=True)
        return 0
    except (Hold,OSError,KeyError,ValueError,TypeError,subprocess.TimeoutExpired,urllib.request.URLError) as e:
        reason=type(e).__name__+':'+str(e)
        print('GPOS_PERMANENT=HOLD; '+reason,flush=True)
        return 69
    finally:
        # Only nonsecret run verdict and APK digest; never keep Hands auth or key material in receipts.
        receipt={'schema':'gpos.keygen.permanent.device_trail/1','status':status,
                 'failure_class':reason.split(':',1)[0] if status!='PASS' else None,
                 'unsigned_apk_sha256':sha_apk,'production_key_created':False,'permanent_app_signed':False,
                 'installed':False,'release_authorized':False}
        (job/'PERMANENT_RECEIPT.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n','utf-8')

if __name__=='__main__':
    try:raise SystemExit(main())
    except Hold as exc:
        print('GPOS_PERMANENT=HOLD; '+str(exc),file=sys.stderr)
        raise SystemExit(69)

```


## GPOS_KeyGen_v2_2_AutoPasswords_SlimRename_SourcePatch.py

SHA256 `93add68aa5316178dcd06d3d13be26308f48b5f4e0232ff2a553fc7569bcfefb`; length `9951`.

```python
"""GPOS KeyGen v2.2 polished UI source-only candidate — preserves installed v1 and source.

Run only on the isolated, fully assembled *v1 permanent* MainActivity.java
AFTER the existing Lil Baker LAB04, compact, LAB06, felt and Owner-approved
permanent flag/copy transformations. Does not sign, install or export secrets.

This source patch does not itself authorize a v2 build, update or release.
"""
import hashlib
from pathlib import Path

class SourceHold(RuntimeError):
    pass


def replace_once(src, old, new, name):
    matches = src.count(old)
    if matches != 1:
        raise SourceHold(f'{name}: EXPECT_ONE_FOUND_{matches}')
    return src.replace(old, new, 1)


def prepare_v2_main_activity(src):
    if not isinstance(src, str):
        raise SourceHold('NOT_JAVA_SOURCE')
    pins = (
        'private static final boolean PERMANENT_UI_ENABLED = true;',
        'private static final boolean LAB06_PERMANENT_CREATION_APPROVED = true;',
        'KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)',
        'KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,',
        'lab04Updater.chooseApk()',
        'GPOS Key Generator  •  Permanent v1',
    )
    if any(s not in src for s in pins):
        raise SourceHold('NOT_ASSEMBLED_PERMANENT_V1_OR_SECURITY_FLOW_MISSING')
    if 'generateDistinct24' in src or 'GENERATE TWO SECURE PASSWORDS' in src:
        raise SourceHold('ALREADY_PATCHED_NO_DUPLICATION')
    original=src
    # Source already uses one shared create button and exactly four password
    # widgets in permanent mode. Keep all key and backup code untouched.
    old = '''        permanentBackupFields.setVisibility(View.GONE);
        security.addView(permanentBackupFields);
        security.addView(label("The cryptographic key is generated locally by the app, not typed manually.", 12, MUTED, false));'''
    new = '''        permanentBackupFields.setVisibility(View.GONE);
        security.addView(permanentBackupFields);
        // Optional assistance: Owner may still type first credentials manually.
        // Never log, send, persist or copy these passwords automatically.
        final Button autoPasswords = button("GENERATE TWO SECURE PASSWORDS", ACCENT, BG);
        autoPasswords.setMinHeight(dp(44));
        autoPasswords.setVisibility(View.GONE);
        security.addView(autoPasswords);
        autoPasswords.setOnClickListener(v -> {
            if (permanentBackupFields.getVisibility() != View.VISIBLE) return;
            final String signingPass = generateDistinct24();
            String backupPass = generateDistinct24();
            while (backupPass.equals(signingPass)) backupPass = generateDistinct24();
            passwordField.setText(signingPass);
            confirmField.setText(signingPass);
            permanentArchiveField.setText(backupPass);
            permanentArchiveConfirmField.setText(backupPass);
            setStatus("Two different passwords filled. Save them separately before creating the key.", false);
        });
        security.addView(label("Signing key is generated locally. Protect both passwords and independent encrypted backups.", 11, MUTED, false));'''
    src = replace_once(src, old, new, 'PASSWORD_GENERATOR_INSERT')
    src = replace_once(src, '''            permanentBackupFields.setVisibility(View.VISIBLE);
            createButton.setText("CREATE PERMANENT KEY");''', '''            permanentBackupFields.setVisibility(View.VISIBLE);
            autoPasswords.setVisibility(View.VISIBLE);
            createButton.setText("CREATE PERMANENT KEY");''', 'PERMANENT_TOGGLE')
    src = replace_once(src, '''            permanentBackupFields.setVisibility(View.GONE);
            createButton.setText("CREATE TEMPORARY KEY");''', '''            permanentBackupFields.setVisibility(View.GONE);
            autoPasswords.setVisibility(View.GONE);
            createButton.setText("CREATE TEMPORARY KEY");''', 'TEMPORARY_TOGGLE')
    # Reuse existing Java class and methods; no new Activity, permission or manifest.
    src = replace_once(src,
       '    private LinearLayout section(LinearLayout page, String heading) {',
       '''    private static String generateDistinct24() {
        final String alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789";
        final java.security.SecureRandom rng = new java.security.SecureRandom();
        char[] symbols = new char[24];
        for (int i = 0; i < symbols.length; i++)
            symbols[i] = alphabet.charAt(rng.nextInt(alphabet.length()));
        return new String(symbols);
    }

    private LinearLayout section(LinearLayout page, String heading) {''',
       'SECURE_GENERATOR_METHOD')
    # Further space savings, not smaller usable touch areas.
    src = replace_once(src,
         'page.setPadding(dp(12), dp(13), dp(12), dp(16));',
         'page.setPadding(dp(10), dp(10), dp(10), dp(12));', 'PAGE_SPACING')
    src = replace_once(src,
         'panel.setPadding(dp(11), dp(8), dp(11), dp(9));',
         'panel.setPadding(dp(11), dp(6), dp(11), dp(7));', 'CARD_SPACING')
    src = replace_once(src,
         'lp.bottomMargin = dp(7);\n        page.addView(panel, lp);',
         'lp.bottomMargin = dp(4);\n        page.addView(panel, lp);', 'CARD_GAP')
    src = replace_once(src,
         'hp.bottomMargin = dp(5);',
         'hp.bottomMargin = dp(3);', 'SECTION_HEAD_GAP')
    src = replace_once(src,
         'b.setMinHeight(dp(44));\n        b.setPadding(dp(9), dp(4), dp(9), dp(4));',
         'b.setMinHeight(dp(44));\n        b.setPadding(dp(8), dp(2), dp(8), dp(2));', 'SLIM_BUTTONS')
    # Existing 44dp minimum and 44dp eye controls remain unchanged.
    if src == original:
        raise SourceHold('NO_CHANGE')
    if any(marker not in src for marker in pins):
        raise SourceHold('PROTECTED_CODE_REMOVED')
    # Exact copies of the visible existing UI text; do not change signing logic.
    src = replace_once(src, '✦  GPOS KEY MAKER', '✦  GPOS KEY GENERATOR', 'PRODUCT_TITLE_GOLD')
    src = replace_once(src, '🔑  GPOS KEY MAKER', '🔑  GPOS KEY GENERATOR', 'PRODUCT_TITLE_FALLBACK')
    src = replace_once(src, 'SETTINGS  •  KEY MAKER', 'SETTINGS  •  KEY GENERATOR', 'SETTINGS_HEADING')
    src = replace_once(src, 'G P O S   /   K E Y   W O R K S H O P   •   O F F L I N E',
                        'LOCAL KEY WORKSHOP  •  OFFLINE', 'HEADER_SECONDARY_LINE')
    src = replace_once(src, 'Key Maker settings', 'Key Generator settings', 'SETTINGS_ACCESSIBILITY')
    src = replace_once(src, 'GPOS Key Generator  •  Permanent v1',
                        'Permanent v2  •  Offline', 'VISIBLE_PRODUCT_VERSION')
    src = replace_once(src, 'Version 1.0 • permanent-key workshop',
                        'Version 2.0 • permanent-key workshop', 'SETTINGS_PRODUCT_VERSION')
    src = replace_once(src, 'The name becomes your key\'s identifying alias.',
                        'Name used to identify this app\'s key.', 'APP_HELPER_CONCISE')
    src = replace_once(src, 'Temporary = LAB only. Permanent requires independently verified backups.',
                        'Temporary: test only. Permanent: verified backups required.', 'MODE_HELPER_CONCISE')
    src = replace_once(src, 'Encrypted permanent backup: separate password (24+).',
                        'Separate backup password (24+).', 'BACKUP_HELPER_CONCISE')
    src = replace_once(src, 'RECOVER SAVED TEST KEY', 'RECOVER SAVED TEMPORARY KEY', 'TEMP_RECOVERY_SECTION_HEADING')
    src = replace_once(src, 'REOPEN SAVED TEST KEY', 'REOPEN TEMPORARY KEY', 'TEMP_RECOVERY_BUTTON')
    src = replace_once(src, 'RECOVER PINNED PERMANENT SIGNER', 'RECOVER PERMANENT KEY', 'PERMANENT_RECOVERY_HEADING')
    src = replace_once(src, 'VERIFY RECOVERED PERMANENT SIGNER', 'VERIFY PERMANENT KEY', 'PERMANENT_RECOVERY_BUTTON')
    src = replace_once(src, 'SAVE VERIFIED SECOND ENCRYPTED COPY', 'SAVE SECOND ENCRYPTED COPY', 'SECOND_COPY_BUTTON')
    # S8 header: preserve accessible settings 48dp and prevent long title clipping.
    src = replace_once(src, 'v2 ? 20 : 20, v2 ? ACCENT : WHITE, true);',
                        'v2 ? 18 : 18, v2 ? ACCENT : WHITE, true);', 'SLIM_HEADER_FONT')
    src = replace_once(src, 'page.setPadding(dp(10), dp(10), dp(10), dp(12));',
                        'page.setPadding(dp(10), dp(8), dp(10), dp(10));', 'PAGE_VERTICAL_TIGHTEN')
    src = replace_once(src, 'panel.setPadding(dp(11), dp(6), dp(11), dp(7));',
                        'panel.setPadding(dp(10), dp(5), dp(10), dp(6));', 'PANEL_VERTICAL_TIGHTEN')
    src = replace_once(src, 'hp.bottomMargin = dp(3);',
                        'hp.bottomMargin = dp(2);', 'HEADING_TO_CONTENT_TIGHTEN')
    src = replace_once(src, 'lp.bottomMargin = dp(4);\n        page.addView(panel, lp);',
                        'lp.bottomMargin = dp(3);\n        page.addView(panel, lp);', 'BETWEEN_CARDS_TIGHTEN')
    # Require all protected creation/restore/update anchors still exist after visual edits.
    for protected in ('KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)',
                      'KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,',
                      'lab04Updater.chooseApk()',
                      'private static final boolean LAB06_PERMANENT_CREATION_APPROVED = true;'):
        if protected not in src:
            raise SourceHold('POSTPATCH_PROTECTED_ANCHOR_MISSING')
    return src


def prepare_file(source_path, output_path):
    source_path=Path(source_path);output_path=Path(output_path)
    if source_path.is_symlink() or not source_path.is_file():
        raise SourceHold('STAGED_JAVA_MISSING')
    if output_path.exists() or output_path.is_symlink():
        raise SourceHold('OUTPUT_EXISTS_NO_OVERWRITE')
    text=prepare_v2_main_activity(source_path.read_text(encoding='utf-8'))
    output_path.write_text(text,encoding='utf-8')
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

```


## test_v2_2_candidate.py

SHA256 `1cbde542b67f29bee337379a34abb5dacc2f6049a16ddc7b97f5f9f4c43dcdb3`; length `7600`.

```python
from pathlib import Path
import importlib.util,hashlib,tempfile,subprocess,shutil,sys,base64,zlib
ROOT=Path('/mnt/data/gpos_v2work')
MODULE=ROOT/'GPOS_KeyGen_v2_2_AutoPasswords_SlimRename_SourcePatch.py'
spec=importlib.util.spec_from_file_location('polish',MODULE)
m=importlib.util.module_from_spec(spec);sys.modules['polish']=m;spec.loader.exec_module(m)
ns={}
fixture='''package com.gpos.keymakerlab;
class MainActivity {
private static final boolean PERMANENT_UI_ENABLED = true;
private static final boolean LAB06_PERMANENT_CREATION_APPROVED = true;
KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)
KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,
lab04Updater.chooseApk()
GPOS Key Generator  •  Permanent v1
Version 1.0 • permanent-key workshop
        permanentBackupFields.setVisibility(View.GONE);
        security.addView(permanentBackupFields);
        security.addView(label("The cryptographic key is generated locally by the app, not typed manually.", 12, MUTED, false));
            permanentBackupFields.setVisibility(View.VISIBLE);
            createButton.setText("CREATE PERMANENT KEY");
            permanentBackupFields.setVisibility(View.GONE);
            createButton.setText("CREATE TEMPORARY KEY");
    private LinearLayout section(LinearLayout page, String heading) {
page.setPadding(dp(12), dp(13), dp(12), dp(16));
panel.setPadding(dp(11), dp(8), dp(11), dp(9));
        lp.bottomMargin = dp(7);
        page.addView(panel, lp);
hp.bottomMargin = dp(5);
b.setMinHeight(dp(44));
        b.setPadding(dp(9), dp(4), dp(9), dp(4));
✦  GPOS KEY MAKER
🔑  GPOS KEY MAKER
SETTINGS  •  KEY MAKER
G P O S   /   K E Y   W O R K S H O P   •   O F F L I N E
Key Maker settings
The name becomes your key's identifying alias.
Temporary = LAB only. Permanent requires independently verified backups.
Encrypted permanent backup: separate password (24+).
RECOVER SAVED TEST KEY
REOPEN SAVED TEST KEY
RECOVER PINNED PERMANENT SIGNER
VERIFY RECOVERED PERMANENT SIGNER
SAVE VERIFIED SECOND ENCRYPTED COPY
v2 ? 20 : 20, v2 ? ACCENT : WHITE, true);
}
'''
# Set expectation: Java methods are inserted in their original order, but fixture here
# probes surgical anchor contracts, not a standalone Android compilation.
checks=[]
def ck(name,passed):
    checks.append((name,bool(passed)))
    if not passed: raise AssertionError(name)
new=m.prepare_v2_main_activity(fixture)
ck('source changes',new!=fixture)
ck('header brand renamed',new.count('GPOS KEY GENERATOR')==2 and 'GPOS KEY MAKER' not in new)
ck('settings rename', 'SETTINGS  •  KEY GENERATOR' in new and 'Key Generator settings' in new)
ck('version name', 'Permanent v2  •  Offline' in new and 'Version 2.0' in new)
ck('single automatic button',new.count('button("GENERATE TWO SECURE PASSWORDS"')==1)
ck('SecureRandom method', 'java.security.SecureRandom()' in new)
ck('two distinct passwords', 'while (backupPass.equals(signingPass))' in new)
ck('four fields populated',all(x in new for x in ('passwordField.setText(signingPass)','confirmField.setText(signingPass)','permanentArchiveField.setText(backupPass)','permanentArchiveConfirmField.setText(backupPass)')))
ck('manual mode kept', 'CREATE TEMPORARY KEY' in new and 'CREATE PERMANENT KEY' in new)
ck('permanent/temporary visibility controls', 'autoPasswords.setVisibility(View.VISIBLE)' in new and new.count('autoPasswords.setVisibility(View.GONE)')==2)
ck('touch target preserved','b.setMinHeight(dp(44));' in new and 'autoPasswords.setMinHeight(dp(44));' in new)
ck('narrowed page', 'page.setPadding(dp(10), dp(8), dp(10), dp(10));' in new)
ck('narrowed card', 'panel.setPadding(dp(10), dp(5), dp(10), dp(6));' in new)
ck('temporary recovery distinguished', 'RECOVER SAVED TEMPORARY KEY' in new)
ck('permanent recovery section retained', 'RECOVER PERMANENT KEY' in new and 'VERIFY PERMANENT KEY' in new)
ck('second backup button retained', 'SAVE SECOND ENCRYPTED COPY' in new)
ck('protected creation retained', 'KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)' in new)
ck('protected recovery retained', 'KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,' in new)
ck('protected updater retained', 'lab04Updater.chooseApk()' in new)
ck('no second panel', 'section(page, "6  PERMANENT KEY' not in new)
try:
    m.prepare_v2_main_activity(new)
except m.SourceHold:ck('repeat patch refused',True)
else:ck('repeat patch refused',False)
try:
    m.prepare_v2_main_activity(fixture.replace('lab04Updater.chooseApk()','REMOVED'))
except m.SourceHold:ck('missing updater refused',True)
else:ck('missing updater refused',False)
try:
    m.prepare_v2_main_activity(fixture.replace('✦  GPOS KEY MAKER','✦  GPOS KEY MAKER\n✦  GPOS KEY MAKER'))
except m.SourceHold:ck('ambiguous UI header refused',True)
else:ck('ambiguous UI header refused',False)

# Extract the exact generator from patch, compile and call with Java.
method = new.split('    private static String generateDistinct24()',1)[1].split('    private LinearLayout section(',1)[0]
code='''import java.util.*;
public class GeneratorCheck {
    private static String generateDistinct24()'''+method+'''
    public static void main(String[] args) {
        Set<String> vals = new HashSet<>();
        for(int n=0;n<1000;n++){
            String p=generateDistinct24();
            if(p.length()!=24 || !p.matches("[A-Za-z2-9]{24}") || !vals.add(p)) throw new RuntimeException("GENERATE_FAIL");
        }
        System.out.println("SECURERANDOM_1000_24CHAR_UNIQUE_PASS");
    }
}
'''
with tempfile.TemporaryDirectory() as d:
    f=Path(d)/'GeneratorCheck.java';f.write_text(code)
    q=subprocess.run(['javac',str(f)],capture_output=True,text=True)
    ck('Java generator compiled',q.returncode==0)
    q=subprocess.run(['java','-cp',d,'GeneratorCheck'],capture_output=True,text=True)
    ck('1000 outputs correct',q.returncode==0 and 'UNIQUE_PASS' in q.stdout)

# Exercise bundled v2 recipe and prove intended package/version/signing seam.
ss=importlib.util.spec_from_file_location('v2',ROOT/'GPOS_KeyGen_PERMANENT_v2_2_Prepared_OneShot.py')
v2=importlib.util.module_from_spec(ss);ss.loader.exec_module(v2)
import json
with tempfile.TemporaryDirectory() as d:
    dst=Path(d)/'recipe';v2.stage_permanent_code(dst)
    b=(dst/'build_keygen_permanent.py').read_text()
    ck('14 hash-pinned components', len(v2.PERMANENT_FILES)==14)
    ck('builder imports new UI patch', 'from GPOS_KeyGen_v2_1_AutoPasswords_SlimRename_SourcePatch import' in b)
    ck('package ID retained', "APP_ID='com.gpos.keymakerlab.permanent'" in b)
    ck('versionCode 2 in manifest',".replace('android:versionCode=\"4\"','android:versionCode=\"2\"')" in b)
    ck('versionCode 2 in package check', "versionCode='2'" in b)
    ck('v2 unsigned candidate filename','GPOS_KeyGen_PERMANENT_v2_UNSIGNED.apk' in b)
    ck('old protected icon pin retained',"EXPECTED_ORIGINAL_ICON_BLOB='1618c916efd2f730b7d4100d3c2d103530943858'" in b)
    ck('original source pin guard retained','SOURCE_PIN_FAIL:' in b)
    ck('existing signer required, no signer created',"GPOSKEY1_EXISTING_CERT_REQUIRED" in b and 'keytool -genkey' not in b)
    ck('automatic patch integrated after final assembled V1 flags','polished=prepare_v2_main_activity(main_path.read_text' in b)

fail=[name for name,ok in checks if not ok]
print('GPOS_KEYGEN_V2_SOURCE_CONTRACT_CHECKS=',len(checks))
print('GPOS_KEYGEN_V2_SOURCE_CONTRACT=', 'PASS' if not fail else 'FAIL')
print('GPOS_KEYGEN_V2_UNSIGNED_BUNDLE_SHA256=',hashlib.sha256((ROOT/'GPOS_KeyGen_PERMANENT_v2_2_Prepared_OneShot.py').read_bytes()).hexdigest())

```
