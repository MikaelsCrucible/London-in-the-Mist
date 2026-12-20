#pragma once
#include "CoreMinimal.h"
#include "Engine/StreamableManager.h"

class UStaticMeshComponent;
class UPointLightComponent;

// Loaded alongside PlaneWalk only when the optional district index is installed.
struct FThamesKensington
{
    struct FStop
    {
        FVector Feet;
        FRotator Look;
    };
    static constexpr int32 Count=9;
    static bool West(const FVector& P){return P.Y < -200000.;}
    TArray<FStop> Stops;
    bool Open();
    void Update(AActor* Host,const FVector& Feet,bool Waiting,float Delta,int32 Weather);
    bool Ready=true,Failed=false;
    ~FThamesKensington();

private:
    struct FCell
    {
        FVector Origin;
        FVector2D Min,Max;
        struct FLamp
        {
            FVector Position;
            FLinearColor Hue;
            float Day=0,Dusk=0;
            TWeakObjectPtr<UPointLightComponent> Light;
        };
        TArray<FLamp> Lamps;
        void LightStreet(AActor* Host,const FVector& Feet,bool Night);
        TArray<FSoftObjectPath> Paths;
        TArray<TArray<FTransform>> Kits;
        TSharedPtr<FStreamableHandle> Ticket;
        TArray<TWeakObjectPtr<UStaticMeshComponent>> Parts;
        bool Broken=false;
        void Release();
        bool Register(AActor* Host);
    };
    TArray<FCell> Cells;
    float Next=0;
    bool Active=false;
};

namespace ThamesWest
{
    inline constexpr const TCHAR* Names[]={
        TEXT("帝国理工正门"),TEXT("女王塔草坪"),TEXT("南肯辛顿站入口"),
        TEXT("展览路"),TEXT("阿尔伯特纪念碑"),TEXT("肯辛顿花园北门"),
        TEXT("贝斯沃特"),TEXT("怀特利百货旧址"),TEXT("皮卡迪利线西行站台")
    };
    inline constexpr const TCHAR* English[]={
        TEXT("Imperial College London"),TEXT("Queen’s Lawn"),TEXT("South Kensington Station"),
        TEXT("Exhibition Road"),TEXT("Albert Memorial"),TEXT("Kensington Gardens"),
        TEXT("Bayswater • Queensway"),TEXT("The Whiteley"),TEXT("Piccadilly • Westbound")
    };
    static_assert(UE_ARRAY_COUNT(Names)==FThamesKensington::Count&&UE_ARRAY_COUNT(English)==FThamesKensington::Count);
}
