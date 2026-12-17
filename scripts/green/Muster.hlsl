            // Horse Guards Parade. Local coordinates follow the measured compacted path.
            // The dispersed aggregate and fine wet deposits share the same terrain mask
            // and water controls. There is no effect on the paving outside this surface.
            [branch] if (gpGravel>.001)
            {
                float2 muLocal=p.yx-float2(-493.25,73.54);
                float2 muA=float2(dot(muLocal,float2(.9740,.2267)),dot(muLocal,float2(-.2267,.9740)));
                float muFoot=muA.y+1.641+.36*sin(.114*muA.x)+.184*(gpCloud.g-.5);
                float muWay=1.-smoothstep(.76,2.67+.37*gpLichen,abs(muFoot));
                // A pair of shallow ruts, one almost buried, and two broad turning arcs.
                float muWarp=.19*(gpCloud.r-.5)+.038*gpLichen;
                float muX=muA.y-2.53+.0136*muA.x+.00136*muA.x*muA.x+muWarp;
                float muPair=abs(abs(muX)-.776);
                float muRing=length((muA-float2(11.189,-34.77))*float2(.748,1.))+muWarp;
                float muEdge=abs(abs(muRing-29.378)-.833);
                float muSpin=abs(abs(length((muA-float2(-36.71,33.497))*float2(1.,.877))-32.893)-.821);
                float muTraffic=saturate(.638+.39*gpCloud.r+.85*gpLichen-.93*gpPits);
                float muFade=smoothstep(.0,.71,muTraffic);
                float muTurn=1.-smoothstep(.056,.249,muEdge);
                float muLine=1.-smoothstep(.032,.166,muPair);
                float muSkid=max(.56*muTurn,.397*(1.-smoothstep(.084,.212,muSpin)))+.523*muLine;
                float muTrace=muFade*saturate(muSkid+.332*muWay);
                float muCones=sin(muPair*107.)*(1.-smoothstep(.041,.169,muPair))*.034*gpClose*muFade;
                float2 muScale=float2(2.514,1.668);
                float2 muU=.005+.49*frac((p.xy+float2(.212*p.y,-.212*p.x))*muScale)+float2(.5,0.);
                float4 muCoarse=SwardN.SampleGrad(SwardNSampler,muU,
                    (faX.xy+float2(.212*faX.y,-.212*faX.x))*muScale*.49,(faY.xy+float2(.212*faY.y,-.212*faY.x))*muScale*.49);
                float muGrain=clamp(.68*(gpB.a-.386)+1.392*(muCoarse.a-.395)+.41*(muCoarse.b-.706)+.268*gpGrain,-.522,.514);
                float muMatrix=saturate(.514+.713*(gpCloud.r-.5)+.329*gpLichen+.77*muGrain*gpMid);
                float3 muBase=lerp(float3(.152,.081,.039),float3(.361,.241,.134),muMatrix);
                float muShingle=smoothstep(.38,.71,muMatrix+.15*gpGrain+.28*(gpB.b-.622));
                muBase=lerp(muBase,float3(.446,.391,.293),muShingle*(.215+.187*gpMid));
                muBase*=clamp(1.+muGrain*(.834+.52*gpMid)+gpLichen*.449+(gpCloud.g-.463)*.287,.447,1.738);
                muBase*=1.-.242*muTrace+muCones;
                muBase=lerp(muBase,float3(.289,.246,.201),.223*muWay*muTraffic);
                gpCol=lerp(gpCol,muBase,gpGravel);
                gpN=lerp(gpN,gpN*1.12+(.486-.146*muWay)*(muCoarse.rg*2.-1.)*gpMid,gpGravel);
                float muPocket=.249+.611*gpField.b+.151*muTrace+.259*(gpCloud.g-.51)-.093*muGrain*gpMid+.124*gpLichen;
                float muSoak=smoothstep(.753-.389*gpWet,.864-.323*gpWet,muPocket)*smoothstep(.086,.42,gpWet);
                float muFill=smoothstep(.961-.379*gpWet,1.045-.411*gpWet,muPocket)*smoothstep(.186,.712,gpWet);
                gpWater=lerp(gpWater,muFill,gpGravel);
                gpRivulet=lerp(gpRivulet,muSoak*.48,gpGravel);
                gpDamp=lerp(gpDamp,muSoak,gpGravel);
                gpReflect=lerp(gpReflect,.266+.147*muSoak,gpGravel);
            }