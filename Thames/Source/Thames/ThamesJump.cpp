#include "ThamesWalker.h"
#include "Engine/World.h"
#include "CollisionShape.h"
#include "ProfilingDebugging/CpuProfilerTrace.h"

void AThamesWalker::StopJump()
{
    bInAir=false;
    AirAge=Lift=LandingDip=0;
}

void AThamesWalker::RequestHop()
{
    if(bInAir||bWaiting||bFlying||bTour||bCamera||bHelp||bAtlas||LensDial>=0)return;
    FVector Ground;
    if(!Floor(Feet,Ground)||FMath::Abs(Feet.Z-Ground.Z)>5.||!CanStand(Ground))return;
    // All in centimetres. A 56 cm standing jump takes 0.676 s on level ground.
    Feet=LaunchPoint=LastGood=Ground;
    LastGoodView=Look;
    AirAge=ArcTop=LandingDip=0;
    bInAir=true;
    Lift=331.5;
    ++Hops;
}

void AThamesWalker::JumpMotion(float Delta)
{
    TRACE_CPUPROFILER_EVENT_SCOPE(Thames_Jump);
    constexpr double G=981.;
    const int Steps=FMath::Clamp(FMath::CeilToInt(Delta*120.f),1,32);
    const double Dt=double(Delta)/Steps;
    FCollisionQueryParams Params(SCENE_QUERY_STAT(Thames_Arc),true,this);
    const FCollisionShape Shape=FCollisionShape::MakeCapsule(15.3f,90.3f);
    auto Sweep=[&](const FVector& D,FHitResult& H)->bool
    {
        const FVector O=Feet+FVector(0,0,91.05);
        if(!GetWorld()->SweepSingleByChannel(H,O,O+D,FQuat::Identity,ECC_Visibility,Shape,Params))return false;
        return !H.bStartPenetrating||FVector::DotProduct(H.Normal,D)<-.0001;
    };
    auto Recover=[&]()
    {
        // A streamed-out landing or a jump into the river must never become a save point.
        Feet=LaunchPoint;
        Speed=FVector::ZeroVector;
        CurrentEye=Feet.Z+EyeHeight;
        StopJump();
        ++Recoveries;
    };
    for(int i=0;i<Steps && bInAir;++i)
    {
        const double Dz=(Lift-.5*G*Dt)*Dt;
        Lift-=G*Dt;
        AirAge+=Dt;
        FHitResult H;
        if(Dz>0)
        {
            // Crown and shoulders. An early hit consumes the remaining upward speed.
            double Rise=Dz;
            FHitResult Roof;
            const FVector Head=Feet+FVector(0,0,EyeHeight+16.3);
            if(Ray(Head,Head+FVector(0,0,Dz+2.3),Roof))Rise=FMath::Clamp(double(Roof.Distance)-2.35,0.,Dz);
            if(Sweep(FVector(0,0,Dz),H))Rise=FMath::Min(Rise,FMath::Max(0.,double(H.Distance)-.08));
            if(Rise<Dz){Lift=0;++Bonks;}
            Feet.Z+=Rise;
            ArcTop=FMath::Max(ArcTop,Feet.Z-LaunchPoint.Z);
        }
        FVector D=Speed.GetSafeNormal2D()*Speed.Size2D()*Dt;
        if(D.SizeSquared()>.000001)
        {
            if(Sweep(D,H))
            {
                D=FVector::VectorPlaneProject(D,H.Normal.GetSafeNormal2D());
                if(Sweep(D,H))D=FVector::ZeroVector;
                ++Blocked;
            }
            if(!Life.TrafficAhead(Feet,Feet+D)&&!Life.DoorBlocks(Feet,Feet+D))Feet+=D;
        }
        if(Dz<=0)
        {
            // Sweep the soles through the actual descending interval. Never use
            // the walking step-up distance to snap to a platform above the player.
            ++GroundChecks;
            const FVector O=Feet+FVector(0,0,1.22);
            const FVector E=Feet+FVector(0,0,Dz-.52);
            if(Ray(O,E,H)&&FMath::Abs(H.ImpactNormal.Z)>.591)
            {
                FVector Q=H.ImpactPoint;
                if(!CanStand(Q)||Life.TrafficAhead(Feet,Q)){Recover();break;}
                Feet=LastGood=Q;
                LastGoodView=Look;
                StopJump();LandingDip=1;
                ++Landings;
                break;
            }
            Feet.Z+=Dz;
        }
        if(AirAge>1.32||Feet.Z<LaunchPoint.Z-142.)Recover();
    }
}
