import zlib,base64
x=b''
x+=b'c-p-fYj4{)^1FY9pbrKW(~jggeMqK(UN^nH-EFtqHv7f!1$t1ns;5QTPSCW!{boo>mXmh7#R6v_AvGlDJ;UK7c~#cZ_$bPPmV$~qL3eeQCBdZT+Z`9u@P%>R!gyVmwSr'
x+=b's?-hW`rv9mgJrq8@zuDkglh8@C43ZwRmH76HS%N-as6N|;viy0wecwx=wj&)D!p<@jU+#gXA)ijDNJjaV&&TC(CLWo1hjzwX>|KsLsjGq>wHEM^(4y#9SIvzzaK$6(7='
x+=b'd5<-&kVnaa2~@P_Zsg%EXCPu6s=$xMiM)Vg=2a3l*Us4DI|`@(xRF6(7@dN<+?*LRVb#2V({WmMr>-+DV@=$)B*mUP}>?rJT~%*h`-c;w`VW@T-K`r(wqX#IlELeVIIT'
x+=b'W-H+IXT8u$EK<26C?#IkgpqeooH$3asr}T-%Gr^6S0x>o-)Ta$BaJj1sW3Tv1zspy%{o;(|fH$U3$FViSX${lbvc^vauivtz63}>T^_BN4tft>u9lU(U$jqKTxx8?m&1'
x+=b'~viTHa3p0s$S+;|18+R#wNk<^AW)E9Tf|XV1OYFFsts6n{#Pf0KY7Xi7zd;_L(qP;e1}X0+r7Pj1-Z0Wk1NpY6oG+<0NmUcOt3XyuhV$(Adx3I!|;jKe0$xB*}2JwYNF'
x+=b'OowCmhdchu0OE-)4iosh$#}7r8)A(eFI_W|E*4^I4IM8M?5B52dxZ?7Yfb$pq&IR_o{%Y960xPFKl}n%sN8_#fG;$}VO_ayxT|RyhE(P>tQbHiRap_s^FOjzK48Q>Dv('
x+=b'ggkz&{|vVwuX!cpb13Isf4#oRW^ngF`RA}fGJH!KU86g!2*$Rh@U^6*qqN+R>cB99&&03JTnJMI-B3#)tL%;&JFcMhcne<oqx(gQtD{Ho#r6x(|O9L+B+b<(k6EJBz-g'
x+=b'ex4VFBb)F4!~~I#PCZ)2vl;M7ok4Y5cWT+Knkme6hS&oGOSusa0E8Fjnl)FqEG|l|K|*Y$0n2|+CpqQQ@}A<Hum!u3t2w2#sfiNvyzk84MiY;rbJt)!<q%hQmVJQ9D(v'
x+=b'{$HEYM(S;bzG05VY<--fd1NI0Yy0q{E{1WDl<HZ33bHueL)kK!wA!X?>4!m^8zJ%5AOB^VDA5xS957{V2de5X@P;u%8j0CvXx|e}>P)7&a9S)2fx|N_=X*gG$Dz2}NTy'
x+=b'K$U!E7&QL2JsqHDo><=U)C7CRDddXG2$vnDg8o{rVORgGSLFI>MYZdffnXcKGLX#x0!-XWS<>Zb`Lp$;26%&c=a47?!(20=`54%kqFjd4B%<iSnUElLyCyjHQKO9Rgcd'
x+=b'umtu4zL`DVTIVy{LhyWMKfFf7X+|B3L74eM81F$|RR7IQQULuMB51Hym$jG#0Sne1jB7m>5!ggbWT6MiK7EEU&GfiQ^e8Hw<X{?R?78}B8h;@2&dAiyXuxTeHPnh|#I#'
x+=b'b?#{%iP3Z2SVjT|R#qIYi>Y-YEq03<f@JxxN^yJ-epj>-4U#xY(@qbfTtC87Hb8e;N00h|g@W%Ny1aFuQ>FA!`DcU_YUa?Axl0VBHzXmOxL%1)xu6CoRm$seR$2Jn9!C'
x+=b'`HDgi7_ao%0^C`6GgZPgbO4@*gyiY@H5xXSRfjRpDkFxF;AeT+@R)uiiK7aT|z7VcTjv!0JxTtP-z`7fY|wdBA~1!DZgWxp9hf-VL()<JJv9@`kr}q0nXekoxst_NtYh'
x+=b'1vrC)Se9vpamHn(X9*}Wx74#PmTnGJUvgVS2AK=ngdD$dt3qc(Y9eWDphHX8d2ERuHRTj<k^@;|%MFX_}T)b^822^XFmwQfbEe}4DLU3ThrnimnNU*I?Zi3cV_ms>Z9h'
x+=b'Uj&Y4|=GBj0Od{CpY(QFR&!Uvp@HMb(^jF!Z3W1=2r=qx6mi_vA32L$!BL()s+!3`P;n=a6jf$ri?^md6W*fv>EQ-dUc^8R|n*<3(RbO36H;Jf>WLCKxXoi|}Z{qRMS+'
x+=b'4j!|kWL)&Yj#4yly}nuGS+hKCmgfO?1I~_TbyS?-{K1^i1hyCCEZ;)~;Q2Q5GcQh<t}~AD{vbIVW9wTfpx8272cFK++mX{KCQe+PAAWw29}096d{6bW1TxcAlU-;T-@)'
x+=b'K#`u{Q0v}!;XQ4005xd>6GKfp|zvM>pC$)`zKs7Nhpm&kglO{w@h`OWR~2?<NbZ<{>?mk?L}F2f{3mn*9a?_3{HF%KKNxCARiJOk)*>gt-=*rcqNUetBA+@vd&r<A*IQ'
x+=b'p`C~brx0XM4M_c9+v6diV=upWmw;y2k4VcvDOI2TELVBkO2Cbp-s~-PcnmYqHnk@R3YGW7DR~KWf$;LeQU27UftRpvY0<rxzTPa0`(MYvqPB8pX0ZyPT^w_C-fQaZZ<4'
x+=b'tm)+S}A3i<e#A%N))QGjXup7*(PQZ|ALn*3Me$w?8=C$ceS+pxKx(Wh3K}BI0s5Ik+O;jGk@H7syL`c+&)}Req?t<|Lqw(*BBk)4;??Ev3qVaEsqjU7ylVF5MfsptceD'
x+=b'sif1qVEYLKSVG%DmmAaf6a|T%xy(7+Rqh%~)E50VZ~p)LXAdYlZ=sQr|Tvm(BV4^id&_4_^JoOg{+0&(|AMRs3&WpY$}Et*?GtKJ0C*Mncx4#x#THUcEh9Fs`XA;gOAa'
x+=b'fCqThba%;8t*w5f$<RFh;`+OtfUXNMFmzJ@h!NGGu=M*DaH#G81vXaLA~@*~^cw_ITKQk^5j=cfKJE~Fzd`W0Kk%3Bfqr*j+V2j0t2uD&Q!pk=<!*46h21q!`J-i4tOh'
x+=b'^c9H7lnt9MtoJ%TBc(9>Owl#k@PCy%O3&|%)bB~__ht&$98;MQ3JHLDk}1525$yP63NH>VBFN`m>@qAc7nW=_n$wiFbOn8CkHH@L^=bJCW%hwfADnj~TeLf6E?hqGSkK'
x+=b'Y{hl0R){DkO@qkt0_M2061M)O>V6qvrgN$-PJV%VR*4m>atLml==F_uUD_G-`rfi`Sa%b-EXFaFM~VSbPEETMG4aFO=|#;SoWT%6s}_mv;vfT8k8y`x9ocIPIr{a)%6G'
x+=b'#B47Fp`_7YSmsf(oMxY#)5hoVia6f{=n|(4-JG_u%c~^1MHNntX68bVJi*r0|eg<30`VMt^NaV)2p6u$Z1aBbq*7Ai>3%Ax}veJ)8EwJWX<3qC60)|-`rtk`n<xMV3su'
x+=b'#QNXFV|ZZOAKWTwhIo{_x@LRoemw$7|IPo1ZHGvuohG@rh4Rh|i!D9iiy{z}}iEm6+#iKj$X>^jW{S*Gp4KU+#p7c8b8m%r@8Q<EI<$%3XbfPXiMr&ejZ;GrsmS1%y4v'
x+=b'TQgg$>pT}MTkEU5yG4#Q0RvYC6u?@7IyG08S7Bwnp1kbW^B!cBewM7T|3gXDc7JH4A8;N}GtJ4z5^jFT#<y1YNUD7FxXRbA)^gM-MTtZ|nMye>aHJ+HYHC??0qUx1^j@'
x+=b'ta8iQ^aT0lUpR@c_xe`UjKlm'
exec(zlib.decompress(base64.b85decode(x)))
# Revision history: v1 (12k nodes) graded 1243; v2 (16k, caps 7M/10M) graded 1226;
# v3 tempo tweak graded 1192, dropped. v4: 16k flat (cap 60M, tail 10k) + clock guard
# under 90s left. Graded 1299, think 242s of 360s. v5: budget 16k -> 20k, cap 60M -> 75M,
# guard unchanged; head-to-head vs v4 over 64 paired ballot games: +49 Elo; think 288s.
# v5 re-authored via file writes for submission; engine unchanged.
