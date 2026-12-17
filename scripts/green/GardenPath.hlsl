            // The small coursed granite setts on the inland side of the promenade.
            // No interference with river flags, perimeter kerbs or the County Hall forecourt.
            float2 jgAt=p.yx;
            float jgLeft=max(142.121+.155*jgAt.y,141.16+.236*jgAt.y);
            float jgRight= min(226.5,188.75+.71*(jgAt.y+27.));
            float jgNear=min(jgAt.x-jgLeft,jgRight-jgAt.x);
            float jgTrim=min(jgNear,min(86.-jgAt.y,jgAt.y+46.35));
            [branch] if(jgTrim>0. && p.z<5.93 && p.z>4.8 && (refId==102.||refId==249.||refId==320.||refId==157.))
            {
                // Small alternating runs, laid across the main paths. A width based
                // on precomputed derivatives keeps the grout quiet in motion.
                float2 jgCourse=float2(.9736*jgAt.x+.2283*jgAt.y,-.2283*jgAt.x+.9736*jgAt.y);
                jgCourse+=float2(.0017,.0011)*(gpDirt.xy-.5);
                float2 jgScale=float2(.158,.112);
                float2 jgCell=jgCourse/jgScale;
                jgCell.x+=frac(.5*floor(jgCell.y));
                float2 jgIndex=floor(jgCell);
                float3 jgJitter=frac(float3(jgIndex.xyx)*float3(.1031,.1089,.0973));
                jgJitter+=dot(jgJitter,jgJitter.yzx+33.33);
                float jgTone=frac((jgJitter.x+jgJitter.y)*jgJitter.z)-.5;
                float2 jgPos=frac(jgCell)-.5;
                float2 jgFace=(.5-abs(jgPos))*jgScale;
                float jgEdge=min(jgFace.x,jgFace.y)-.00085*gpGrain;
                float jgFilter=max(length(faX.xy),length(faY.xy));
                float jgMip=1.-smoothstep(.007,.063,jgFilter);
                float jgHalf=min(.009,.00086+.437*jgFilter);
                float jgJoint=1.-smoothstep(.00283-jgHalf,.00283+jgHalf,jgEdge);
                float jgBevel=1.-smoothstep(.0021,.0063+jgHalf,jgEdge);
                float3 jgPorphyry=lerp(float3(.218,.21,.197),float3(.293,.273,.244),saturate(.5+jgTone*.874*jgMip+.263*gpWorn));
                float3 jgStone=jgPorphyry*(.868+.412*gpChalk+.251*gpWorn+.246*gpGrain+.328*gpPeak*gpMid);
                jgStone*=1.-.582*lerp(.072,jgJoint,jgMip);
                jgStone*=1.-.179*smoothstep(.647,.826,gpDirt.x)*gpClose;
                float2 jgSlope=sign(jgPos)*(jgFace.x<jgFace.y?float2(1.,0.):float2(0.,1.));
                float jgApply=smoothstep(.0,1.845,jgTrim);
                gpCol=lerp(gpCol,jgStone,jgApply*.937);
                gpN=lerp(gpN,.39*gpN+.208*(gpDirt.ba-.5)*gpMid+.146*jgSlope*jgBevel*jgMip,jgApply);
                gpDry=lerp(gpDry,.628+.173*gpGrain+.095*jgTone*jgMip,jgApply);
                gpWater=lerp(gpWater,saturate(gpWater*(1.-.085*jgTone*jgMip)+.26*jgJoint*jgMip*gpDamp),jgApply);
            }
