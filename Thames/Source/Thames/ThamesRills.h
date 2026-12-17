#pragma once
#include "CoreMinimal.h"

// Pressure is modelled independently from the tiny ripples and fine spray.
// The latter are carried by our translucent water material. Heights in metres.
namespace ThamesRills
{
    inline double Flow(int32 J,double S)
    {
        const int32 Run=J/5;
        const double Cell=J%5;
        const double Local=(S-Cell*.187-Run*1.113);
        const double Beat=FMath::Fmod(Local+16000.,16.);
        auto Window=[Beat](double A,double B,double Rise,double Fall)->double
        {
            const double T=Beat<A-1.?Beat+16.:Beat;
            return FMath::SmoothStep(A,A+Rise,T)*(1.-FMath::SmoothStep(B-Fall,B,T));
        };
        const double First=Window(.01,5.21,.65,.84);
        const double Late=Window(6.87,11.48,.83,.734);
        const double Last=Window(12.293,15.673,.41,.77);
        const double Wave=.116*FMath::Sin(S*1.37-J*.784)+.058*FMath::Sin(S*3.71+J*1.311);
        const double Pressure=First*(.947+.076*Cell)+Late*(1.542-.13*FMath::Abs(Cell-2.))+Last*(.497+.197*Run+.177*(J%2));
        return FMath::Max(0.,Pressure*(1.+Wave));
    }
    inline bool Place(int32 J,double S,FTransform& T)
    {
        const double Height=Flow(J,S);
        if(Height<.023)return false;
        const auto V=T.GetScale3D();
        T.SetScale3D(FVector(V.X,V.Y,V.Z*Height));
        return true;
    }
}
