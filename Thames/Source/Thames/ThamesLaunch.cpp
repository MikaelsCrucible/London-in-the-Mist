#include "ThamesLife.h"
#include "ThamesDistrict.h"

// Synchronise the animated world before the camera and passenger are positioned.
// No change to the authored pedestrian clocks or the timing of other boats.
void FThamesLife::StepClock(double Delta,const FVector& Camera)
{
    if(!Host.IsValid()||!bReady)return;
    Elapsed+=Delta;
    SelectTraffic(Camera);
    if(!bFrozen)
    {
        Drive(Delta,Camera);
        Seconds+=Delta;
        ExtraTurn=FMath::Fmod(ExtraTurn+Delta*(WheelRate-1.),WheelPeriod);
    }
    WheelRotation=FQuat(EyeAxis,-UE_DOUBLE_TWO_PI*FMath::Fmod(Seconds+ExtraTurn,WheelPeriod)/WheelPeriod);
    SampleTracks();
    if(bAlongside)MoveLaunch(bFrozen?0.:Delta);
}
void FThamesLife::BeginCrossing()
{
    if(!bAlongside||bSailing)return;
    UnderWay=CruiseSpeed=Reel=Gangway=0.;
    SeaRate=1.;bSailing=true;bArrived=false;
}
void FThamesLife::FinishCrossing()
{
    bSailing=false;bArrived=true;
    Launch=LaunchOrigin;
    UnderWay=0.;Reel=0.;Gangway=0.;SeaRate=1.;CruiseSpeed=0.;
}
void FThamesLife::MoveLaunch(double Delta)
{
    if(bSailing)
    {
        // Release lines, lift plate, move and secure the vessel before allowing passengers ashore.
        const double Dt=Delta*SeaRate;
        if(UnderWay>=CourseLength)
        {
            CruiseSpeed=0.;
            Gangway=FMath::Max(0.,Gangway-Dt*.69);
            if(Gangway<=0.)Reel=FMath::Max(0.,Reel-Dt*1.28);
            if(Reel<=0.)FinishCrossing();
        }
        else if(Reel<1.)Reel=FMath::Min(1.,Reel+Dt*1.24);
        else if(Gangway<1.)Gangway=FMath::Min(1.,Gangway+Dt*.68);
        else
        {
            const double Remaining=CourseLength-UnderWay;
            const double Top=396.,Accel=42.;
            const int32 I=FMath::Clamp(FMath::FloorToInt(UnderWay/CourseLength*(Channel.Num()-1)),0,Channel.Num()-1);
            const int32 A=FMath::Max(0,I-23),B=FMath::Min(I+23,Channel.Num()-1);
            const double Curvature=(Channel[B].Head-Channel[A].Head).Length()/FMath::Max(1.,(B-A)*CourseLength/(Channel.Num()-1));
            const double BendLimit=FMath::Sqrt(34./FMath::Max(1.e-8,Curvature));
            const double Aim=FMath::Min3(Top,BendLimit,FMath::Sqrt(2.*Accel*Remaining));
            CruiseSpeed=FMath::FInterpConstantTo(CruiseSpeed,Aim,Dt,Accel);
            UnderWay=FMath::Min(CourseLength,UnderWay+Dt*CruiseSpeed);
        }
    }
    const double Index=UnderWay/CourseLength*(Channel.Num()-1);
    const int32 A=FMath::Clamp(FMath::FloorToInt(Index),0,Channel.Num()-2);
    const double U=Index-A;
    const FVector Head=FMath::Lerp(Channel[A].Head,Channel[A+1].Head,U).GetSafeNormal();
    Launch=FTransform(Head.Rotation(),FMath::Lerp(Channel[A].Pos,Channel[A+1].Pos,U));
    const FQuat Heading=(Launch.GetRotation()*LaunchOrigin.GetRotation().Inverse()).GetNormalized();
    for(const int32 Track:LaunchTracks)
    {
        FTransform& T=Tracks[Track];
        T.SetLocation(Launch.GetLocation()+Heading.RotateVector(T.GetLocation()-LaunchOrigin.GetLocation()));
        T.SetRotation((Heading*T.GetRotation()).GetNormalized());
    }
    const FTransform& Ship=Tracks[44];
    Deck=FTransform((Ship.GetRotation()*FQuat(FVector::UpVector,UE_DOUBLE_HALF_PI)).GetNormalized(),Ship.GetLocation());
}

bool FThamesLife::PlaceLaunch(const FInstance& Item,FTransform& T) const
{
    if(!bAlongside)return false;
    switch(Item.Local)
    {
        case 616:
        case 617:
        {
            // Recess the two leaves in the jambs while the plate is lowered.
            // The same amount governs arrival, automatic mooring and manual return.
            const double Open=1.-FMath::SmoothStep(.03,.574,Gangway);
            const double Side=Item.Local==616?-1.:1.;
            T.AddToTranslation(T.GetUnitAxis(EAxis::Y)*(Side*Open*71.6));
            return true;
        }
        case 610:
        {
            const double X=Gangway*Gangway*(3.-2.*Gangway);
            T.SetRotation(FQuat(LaunchOrigin.GetUnitAxis(EAxis::X),-X*1.468)*T.GetRotation());
            return true;
        }
        case 611:
        {
            if(Reel>.985)return false;
            T.SetScale3D(T.GetScale3D()*(1.-Reel*Reel*(3.-2.*Reel)));
            return true;
        }
        case 612:
        {
            const FQuat Q=Launch.GetRotation()*LaunchOrigin.GetRotation().Inverse();
            T.SetLocation(Launch.GetLocation()+Q.RotateVector(T.GetLocation()-LaunchOrigin.GetLocation())+FVector(0.,0.,Deck.GetLocation().Z-122.));
            T.SetRotation((Q*T.GetRotation()).GetNormalized());
            return true;
        }
        case 615:
        {
            if(CruiseSpeed<23.)return false;
            // Match the original excursion vessel's foam, keeping the bow anchored as it grows.
            const double Ease=FMath::Clamp(CruiseSpeed/337.,0.,1.);
            T.SetLocation(Launch.GetLocation()+FVector(0.,0.,122.5)-Launch.GetUnitAxis(EAxis::X)*(1.-Ease)*1200.);
            T.SetRotation(Launch.GetRotation()*FQuat(FVector::UpVector,-UE_DOUBLE_HALF_PI));
            T.SetScale3D(FVector(.36+.64*Ease,Ease,1.));
            return true;
        }
    }
    return false;
}
