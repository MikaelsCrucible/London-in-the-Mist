#pragma once
#include <cmath>

// The player and the street population share a vertex animation texture.
// Only M_Avatar reads this clock. Distances are in centimetres.
namespace ThamesBody
{
    enum class EView { Hidden, First, Third };

    inline EView View(bool Third, double Boom, bool Hidden, bool EnableBody)
    {
        if(Hidden)return EView::Hidden;
        if(Third)return Boom>46. ? EView::Third : EView::Hidden;
        return EnableBody ? EView::First : EView::Hidden;
    }

    // The original winter coat faces local +Y after export. Keep the face and
    // scarf behind the eye even at the two extremes of the walking cycle.
    constexpr double EyeLead=30.5;
    constexpr double Period=14./12.; // 14 poses at the shader's 12 Hz
    constexpr double CycleCm=183.2*.727*.965; // promenade.py, with the actor's forward scale

    struct FGait
    {
        double Phase=Period*.25; // seconds consumed by Displace.hlsl
        float Weight=0.f;
        float Turn=0.f;
        bool First=false;
        bool Contact=false;

        void Advance(EView Mode, double Dt, double Speed, double Forward, double Side,
                     bool Airborne, double FloatPose)
        {
            First=Mode==EView::First;
            Contact=false;
            if(Mode==EView::Hidden)
            {
                Weight=Turn=0.f;
                Phase=Period*.25;
                return;
            }
            if(!First)
            {
                // Preserve the follow camera's original pace and airborne pose.
                Turn=0.f;
                Phase+=Dt*(1.-FloatPose*.945)*std::fmin(Speed/127.,2.12);
                Weight+=float((std::fmin(Speed/80.,1.)-Weight)*std::fmin(Dt*8.9,1.));
                return;
            }

            // The atlas has a single forward walk. Reverse playback for backing
            // up and limit the torso turn so a strafe never shows the actor's back.
            if(Airborne)return;
            const bool Moving=Speed>8.;
            const double Sign=Forward<-.25 ? -1. : 1.;
            const double Target=Moving ? std::fmin(Speed/80.,1.) : 0.;
            const double Blend=1.-std::exp(-12.*Dt);
            Weight+=float((Target-Weight)*Blend);
            Turn+=float((Target*Sign*Side*18.-Turn)*Blend);
            if(!Moving)
            {
                if(Weight<.005f){Weight=Turn=0.f;Phase=Period*.25;}
                return;
            }

            // Use actual ground travel, including deck-relative movement. At
            // running speed lengthen the effective stride to limit cadence.
            const double Before=Phase/Period;
            const double After=Before+Sign*Dt*std::fmin(Speed/CycleCm,2.12);
            Contact=std::floor(2.*After)!=std::floor(2.*Before);
            Phase=(After-std::floor(After))*Period;
        }
    };
}
