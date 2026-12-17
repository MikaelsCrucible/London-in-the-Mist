// Green edition. Keep the motion clock for crossings, never spawn parts separately.
#include "ThamesLife.h"
#include "ThamesOptions.h"
#include "HAL/IConsoleManager.h"
#include "ThamesWalkBounds.inl"

bool FThamesLife::WithinGreen(const FVector& P) const
{
    if (P.X < -60000. || P.X >= 36500. || P.Y < -60000. || P.Y > 30800.) return false;
    const int32 Bin=static_cast<int32>((P.X+60000.)/500.);
    bool bInside=false;
    for(int32 I=LondonBank::Start[Bin];I<LondonBank::Start[Bin+1];++I)
    {
        const auto& E=LondonBank::Segments[LondonBank::Order[I]];
        if(P.X>=E.X0 && P.X<E.X1 && (P.Y-E.Y0)*(E.X1-E.X0)<(P.X-E.X0)*(E.Y1-E.Y0)) bInside=!bInside;
    }
    return bInside;
}

namespace ThamesService
{
    static TAutoConsoleVariable<float> Share(TEXT("th.GreenCars"),.50f,
        TEXT("Share of moving cars and cycles in the green area. Keeps scheduled buses. 1 restores all."));
}

bool FThamesLife::QuietTrack(int32 Track) const
{
    if(Track<0)return false; // Fixed scenery, parked cars and the wheel stay.
    if(bReplay)return Tracks.IsValidIndex(Track)&&!WithinGreen(Tracks[Track].GetLocation());
    if(!Clips.IsValidIndex(Track)||Clips[Track].Kind==0)return false;
    const int32 Root=Clips[Track].Parent;
    if(!WithinGreen(Tracks[Root].GetLocation()))return true;
    if(Clips[Track].Kind!=4)return false;
    if(!DriverByRoot.IsValidIndex(Root))return false;
    const int32 Index=DriverByRoot[Root];
    return Drivers.IsValidIndex(Index)&&Drivers[Index].bSilent;
}

void FThamesLife::SelectTraffic(const FVector& Camera)
{
    if(bReplay||Drivers.IsEmpty())return;
    // Apply boundary crossings even when the camera stands at the edge.
    const bool bLogSample=TrafficSeconds<=Elapsed;
    if(bLogSample)TrafficSeconds=Elapsed+.193;
    const float Service=FMath::Clamp(ThamesService::Share.GetValueOnGameThread(),0.f,1.f);
    GreenDrivers=GreenVehicles=NearbyVehicles=NearbyWalkers=ActiveWalkers=0;
    for(FDriver& D:Drivers)
    {
        const FVector P=Tracks[D.Root].GetLocation();
        const double Dist2=FVector::DistSquared2D(P,Camera);
        D.bGreen=WithinGreen(P);
        const bool bRequested=Settings->bIsolateCars||!D.bGreen||D.Service>Service;
        if(!D.bDecided||D.bSilent!=bRequested)
        {
            if(D.bDecided&&D.bSilent!=bRequested)++TrafficSwitches;
            D.bSilent=bRequested;
            D.bDecided=true;
        }
        if(D.bGreen)
        {
            ++GreenDrivers;
            if(!D.bSilent)++GreenVehicles;
        }
        if(!D.bSilent&&Dist2<FMath::Square(11000.))++NearbyVehicles;
    }
    if(!bLogSample)return;
    if(!Settings->bIsolatePeople)
        for(int32 K:Crossers)
        {
            const FVector P=Tracks[K].GetLocation();
            if(!WithinGreen(P))continue;
            ++ActiveWalkers;
            if(FVector::DistSquared2D(P,Camera)<FMath::Square(11000.))++NearbyWalkers;
        }
    GreenCarSum+=GreenDrivers;ActiveCarSum+=GreenVehicles;ActiveFootSum+=ActiveWalkers;
    if((TrafficSamples++%50)==0)
        UE_LOG(LogTemp,Display,TEXT("THAMES_FREQUENCY share=%.3f green=%d enabled=%d walkers=%d vehicles110m=%d walkers110m=%d"),
            Service,GreenDrivers,GreenVehicles,ActiveWalkers,NearbyVehicles,NearbyWalkers);
}
