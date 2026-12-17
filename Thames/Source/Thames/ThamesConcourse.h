#pragma once
#include "CoreMinimal.h"

// Paired public entrance. Dimensions follow the two moving meshes and pivot,
// so trigger, safety hold, rendering and collision all share one jamb.
struct FThamesConcourse
{
    struct FSlider
    {
        FTransform Frame=FTransform::Identity;
        double Stroke=0.,Progress=0.,Hold=0.;
        double Displacement() const {return Stroke*Progress*Progress*(3.-2.*Progress);}
        void Register(const FTransform& At,const FVector& Middle)
        {
            Frame=FTransform(At.GetRotation(),Middle);
            Stroke=FVector::Distance(At.GetLocation(),Middle)*2.;
        }
        void Step(double Dt,bool bVisiting,const FVector& Feet)
        {
            if(Stroke<1.||Dt<=0.)return;
            if(bVisiting)
            {
                const FVector D=Frame.InverseTransformPosition(Feet);
                if(FMath::Abs(D.Z)<112.&&FMath::Abs(D.X)<319.&&FMath::Abs(D.Y)<Stroke+38.)
                    Hold=2.73;
            }
            Hold=FMath::Max(0.,Hold-Dt);
            Progress=FMath::Clamp(Progress+Dt*(Hold>0.?1.674:-.876),0.,1.);
        }
        bool Blocks(const FVector& A,const FVector& B) const
        {
            if(Stroke<1.||FVector::DistSquared(A,Frame.GetLocation())>FMath::Square(405.))return false;
            const FVector From=Frame.InverseTransformPosition(A);
            if(From.Z>267.||From.Z< -174.||FMath::Abs(From.X)>75.)return false;
            const double Gap=Displacement();
            auto Clearance=[this,Gap](const FVector& R)
            {
                const double Y=FMath::Abs(R.Y);
                return FMath::Square(R.X)+FMath::Square(Y-FMath::Clamp(Y,Gap,Gap+Stroke));
            };
            const double NewDistance=Clearance(Frame.InverseTransformPosition(B));
            return NewDistance<21.2*21.2&&NewDistance+1.e-5<Clearance(From);
        }
    };
    FSlider Pairs[3];
    void Register(int32 Key,const FTransform& At,const FVector& Pivot)
    {
        if(Key>=680&&Key<=685)Pairs[(Key-680)/2].Register(At,Pivot);
    }
    void Step(double Dt,bool bVisiting,const FVector& Feet)
    {
        for(FSlider& S:Pairs)S.Step(Dt,bVisiting,Feet);
    }
    void Place(int32 Key,FTransform& Transform) const
    {
        const FSlider& S=Pairs[(Key-680)/2];
        Transform.AddToTranslation(Transform.GetUnitAxis(EAxis::Y)*((Key&1)?S.Displacement():-S.Displacement()));
    }
    bool Blocks(const FVector& A,const FVector& B) const
    {
        for(const FSlider& S:Pairs)if(S.Blocks(A,B))return true;
        return false;
    }
};
