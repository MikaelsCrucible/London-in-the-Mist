#include "ThamesLift.h"
#include "ThamesWalker.h"

namespace
{
    const TCHAR* LiftName(int32 Floor)
    {
        return Floor==2 ? TEXT("金禧桥桥面") : (Floor==1 ? TEXT("音乐厅露台") : TEXT("河岸步道"));
    }
    double LiftEase(double T)
    {
        const double U=FMath::Clamp(T,0.,1.);
        return U*U*U*(10.+U*(-15.+6.*U));
    }
}
void FThamesLift::Register(int32 Key,const FTransform& At)
{
    if(Key==660)
    {
        Base=At.GetLocation();
        Z=Base.Z;
        bCar=true;
    }
    else if(Key>=661 && Key<667)
    {
        const int32 I=(Key-661)/2;
        Level[I]=At.GetLocation().Z;
        Out[I]=-At.GetUnitAxis(EAxis::X);
    }
}
void FThamesLift::Place(int32 Key,FTransform& At) const
{
    if(Key==660||Key>=667)At.AddToTranslation(FVector(0.,0.,Z-Base.Z));
    if(Key!=660&&Aperture>0.)
    {
        const int32 Leaf=(Key-661)%6;
        if(Leaf/2==OpenAt)
            At.AddToTranslation(At.GetUnitAxis(EAxis::Y)*(Aperture*((Leaf&1)?56.7:-56.7)));
    }
}
int32 FThamesLift::Nearest(const FVector& Feet,const FVector& Heading) const
{
    if(!bCar||Phase!=EState::Parked||FVector::DistSquared2D(Feet,Base)>144400.)return INDEX_NONE;
    const FVector Rel=Feet-Base;
    for(int32 I=0;I<3;++I)
    {
        if(Out[I].IsNearlyZero()||FMath::Abs(Feet.Z-Level[I])>29.)continue;
        const double Forward=Rel|Out[I];
        if(Forward<138.||Forward>353.||(Out[I]|Heading)>-.27)continue;
        if(FMath::Abs(FVector::CrossProduct(Rel,Out[I]).Z)<98.)return I;
    }
    return INDEX_NONE;
}
void FThamesLift::Clear()
{
    Aperture=Time=0.;
    OpenAt=To=INDEX_NONE;
    Phase=EState::Parked;
}
void FThamesLift::Change(int32 Floor)
{
    Start=Z;
    Time=Aperture=0.;
    OpenAt=INDEX_NONE;
    const double H=FMath::Abs(Level[Floor]-Z);
    Duration=H<.2?.01:1.23+H/172.;
}
void FThamesLift::Begin(int32 Floor)
{
    Clear();
    From=Floor;
    Phase=EState::Call;
    Change(Floor);
}
void FThamesLift::Destination(int32 Floor)
{
    if(Phase==EState::Move||Phase==EState::Exit||Phase==EState::Parked)return;
    if(Floor<0||Floor>2||Out[Floor].IsNearlyZero())return;
    To=Floor;
    if(Phase==EState::Choose)
    {
        Phase=EState::Move;
        Change(To);
    }
}
FString FThamesLift::Prompt() const
{
    if(Phase==EState::Move||Phase==EState::Exit)
        return FString::Printf(TEXT("升降机    ·    %s     %s"),Phase==EState::Exit?TEXT("到达"):TEXT("前往"),LiftName(To));
    if(Phase==EState::Call&&To<0)return TEXT("正在呼叫升降机     ·     B  取消");
    if(To>=0)return FString::Printf(TEXT("升降机    ·    已选  %s     B  取消"),LiftName(To));
    if(Out[1].IsNearlyZero())return TEXT("升降机    0  河岸步道    2  桥面    E  直达    B  返回");
    return TEXT("升降机    0  河岸步道    1  音乐厅露台    2  桥面    B  返回");
}
double FThamesLift::Progress() const
{
    return LiftEase(Time/FMath::Max(.001,Duration));
}
void AThamesWalker::TakeLift(int32 I)
{
    if(I==INDEX_NONE||Riding()||Life.bFrozen)return;
    PierReturn=Feet;
    PierLook=Look;
    AboardMode=EVisit::Lift;
    Speed=TravelDirection=FVector::ZeroVector;
    StopJump();
    LatchedSpeed=0.;
    bFlying=bCamera=bStop=bTour=false;
    LensShift=FVector2D::ZeroVector;
    RideRate=0;
    Fov=GoalFov=76.;
    HintTime=IntroTime=0;
    Life.Lift.Begin(I);
    UE_LOG(LogTemp,Display,TEXT("THAMES_LIFT call %d start=%s"),I,*Feet.ToString());
}
void AThamesWalker::LiftStep(float Delta)
{
    if(bAtlas||bHelp||LensDial>=0||Life.bFrozen)return;
    using State=FThamesLift::EState;
    auto& Car=Life.Lift.Active();
    Car.Time+=Delta;
    Speed=TravelDirection=FVector::ZeroVector;
    LatchedSpeed=0.;
    const bool Request=Car.Phase==State::Call;
    const bool Enter=Car.Phase==State::Board;
    if(Request||Car.Phase==State::Move)
    {
        const int32 I=Request?Car.From:Car.To;
        Car.Z=FMath::Lerp(Car.Start,Car.Level[I],Car.Progress());
        if(!Request)
        {
            Feet=Car.Centre();
            const double Aim=Car.Out[I].Rotation().Yaw;
            // Start facing the correct exit, allowing mouse look thereafter.
            if(Car.Time<.84)Look.Yaw=FMath::FixedTurn(Look.Yaw,Aim,Delta*292.);
        }
        if(Car.Time>=Car.Duration)
        {
            Car.OpenAt=I;
            Car.Phase=Request?State::Board:State::Exit;
            Car.Time=0.;
            UE_LOG(LogTemp,Display,TEXT("THAMES_LIFT level %d z=%.1f recall=%d"),I,Car.Z,int(Request));
        }
        return;
    }
    if(Enter||Car.Phase==State::Exit)
    {
        const int32 I=Car.OpenAt;
        const double Walk=FMath::SmoothStep(.86,2.602,Car.Time);
        Car.Aperture=LiftEase(Car.Time/.76)*(1.-LiftEase((Car.Time-2.677)/.73));
        if(Enter)
        {
            // Approach along the sill normal, including off-centre calls.
            const FVector Align=FVector(Car.Base.X,Car.Base.Y,Car.Z)+Car.Out[I]*FMath::Max(163.,(PierReturn-Car.Base)|Car.Out[I]);
            Feet=FMath::Lerp(FMath::Lerp(PierReturn,Align,LiftEase(Car.Time/.83)),Car.Centre(),Walk);
            if(Car.Time<.86)
            {
                Look.Yaw=FMath::FixedTurn(Look.Yaw,(-Car.Out[I]).Rotation().Yaw,Delta*165.);
                Look.Pitch=FRotator::NormalizeAxis(FMath::FixedTurn(Look.Pitch,-3.,Delta*81.));
            }
        }
        else
        {
            Feet=FMath::Lerp(Car.Centre(),Car.Landing(I),Walk);
            if(Car.Time<.84)
            {
                Look.Yaw=FMath::FixedTurn(Look.Yaw,Car.Out[I].Rotation().Yaw,Delta*254.);
                Look.Pitch=FRotator::NormalizeAxis(FMath::FixedTurn(Look.Pitch,-4.,Delta*108.));
            }
        }
        if(Car.Time<3.412)return;
        Car.Aperture=0.;
        Car.OpenAt=INDEX_NONE;
        if(Enter)
        {
            Car.Phase=State::Choose;
            Car.Time=0.;
            if(Car.To>=0)Car.Destination(Car.To);
        }
        else
        {
            const FVector End=Feet;
            FVector Projected;
            const bool Clear=Floor(End,Projected)&&FMath::Abs(Projected.Z-End.Z)<24.&&CanStand(Projected);
            UE_LOG(LogTemp,Display,TEXT("THAMES_LIFT exit %d ok=%d at=%s"),I,int(Clear),*End.ToString());
            if(!Clear){Leave(true);return;}
            Feet=Projected;
            AvatarYaw=Look.Yaw;
            Leave(false);
            Notify(FString(LiftName(I)),1.33f);
        }
    }
}
