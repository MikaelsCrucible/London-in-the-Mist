#pragma once
#include "CoreMinimal.h"

// Coordinates and stopping heights come from the registered lift modules.
// All lengths are cm. The enclosed shaft has fixed blocking collision. The
// traveller is attached to the guided platform only from call until exit.
struct FThamesLift
{
    enum class EState:uint8 { Parked,Call,Board,Choose,Move,Exit };
    EState Phase=EState::Parked;
    FVector Base=FVector::ZeroVector;
    FVector Out[3]={FVector::ZeroVector,FVector::ZeroVector,FVector::ZeroVector};
    double Level[3]={0.,0.,0.};
    double Z=0.,Start=0.,Time=0.,Duration=0.,Aperture=0.;
    int32 OpenAt=INDEX_NONE,From=0,To=INDEX_NONE;
    bool bCar=false;
    void Register(int32 Key,const FTransform& At);
    void Place(int32 Key,FTransform& At) const;
    int32 Nearest(const FVector& Feet,const FVector& Heading) const;
    FVector Centre() const {return FVector(Base.X,Base.Y,Z);}
    FVector Landing(int32 I) const {return FVector(Base.X,Base.Y,Level[I])+249.*Out[I];}
    void Begin(int32 Floor);
    void Change(int32 Floor);
    void Destination(int32 Floor);
    void Clear();
    FString Prompt() const;
    double Progress() const;
};

 
// Each independent car occupies 13 local pose codes. Only the music hall
// side has an intermediate terrace. The station offset is carried in the
// call selection, leaving an in-flight ride unaffected by a streaming update.
struct FThamesLifts
{
    FThamesLift Cars[5];
    int32 Current=0;
    bool Address(int32 Key,int32& Slot,int32& Code) const
    {
        if(Key>=660&&Key<=672){Slot=0;Code=Key;return true;}
        if(Key<720||Key>792||(Key-720)%20>=13)return false;
        Slot=1+(Key-720)/20;
        Code=660+(Key-720)%20;
        return true;
    }
    void Register(int32 Key,const FTransform& At)
    {
        int32 Id,K;
        if(Address(Key,Id,K)&&K<=666)Cars[Id].Register(K,At);
    }
    bool Place(int32 Key,FTransform& T) const
    {
        int32 Id,K;
        if(!Address(Key,Id,K))return false;
        Cars[Id].Place(K,T);
        return true;
    }
    int32 Nearest(const FVector& Feet,const FVector& Heading) const
    {
        for(int32 N=0;N<UE_ARRAY_COUNT(Cars);++N)
        {
            const int32 Floor=Cars[N].Nearest(Feet,Heading);
            if(Floor!=INDEX_NONE)return N*4+Floor;
        }
        return INDEX_NONE;
    }
    void Begin(int32 Selection)
    {
        Current=Selection/4;
        Cars[Current].Begin(Selection%4);
    }
    FThamesLift& Active() {return Cars[Current];}
    void Clear(){Active().Clear();}
    FString Prompt() const{return Cars[Current].Prompt();}
    void Destination(int32 Floor){Active().Destination(Floor);}
    void OtherEnd(){Destination(Active().From==2?0:2);}
};
