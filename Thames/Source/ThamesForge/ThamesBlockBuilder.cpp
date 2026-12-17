#include "ThamesBlockBuilder.h"
#include "ForgeIO.h"
#include "Components/InstancedStaticMeshComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/StaticMesh.h"

TArray<UActorComponent*> UThamesBlockBuilder::Build(const FHLODBuildContext& Context,const TArray<UActorComponent*>& Input) const
{
    TMap<FString,TArray<FTransform>> Groups;
    int64 Count=0;
    for(UActorComponent* Component:Input)
    {
        UStaticMeshComponent* Source=Cast<UStaticMeshComponent>(Component);
        if(!Source)continue;
        FString Proxy;
        for(FName Tag:Source->ComponentTags)
        {
            FString Value=Tag.ToString();
            if(Value.RemoveFromStart(TEXT("THLOD_"))){Proxy=Value;break;}
        }
        if(Proxy.IsEmpty())continue;
        auto& Transforms=Groups.FindOrAdd(Proxy);
        if(auto* ISM=Cast<UInstancedStaticMeshComponent>(Source))
        {
            Transforms.Reserve(Transforms.Num()+ISM->GetInstanceCount());
            for(int j=0;j<ISM->GetInstanceCount();++j)
            {
                FTransform T;
                if(ISM->GetInstanceTransform(j,T,true))Transforms.Add(T);
            }
        }
        else Transforms.Add(Source->GetComponentTransform());
    }
    TArray<UActorComponent*> Result;
    for(auto& It:Groups)
    {
        if(It.Value.IsEmpty())continue;
        const FString Asset=FString(TEXT("/Game/Thames/Mesh/"))+It.Key.Mid(2,2)+TEXT("/")+It.Key;
        UStaticMesh* LOD=Survey::Get<UStaticMesh>(Asset);
        if(!LOD)
        {
            UE_LOG(LogThamesForge,Error,TEXT("HLOD proxy missing %s"),*Asset);continue;
        }
        const bool bISM=It.Value.Num()>1;
        UStaticMeshComponent* Out=bISM?static_cast<UStaticMeshComponent*>(NewObject<UInstancedStaticMeshComponent>()):NewObject<UStaticMeshComponent>();
        Out->SetMobility(EComponentMobility::Static);
        Out->SetStaticMesh(LOD);
        Out->SetCollisionEnabled(ECollisionEnabled::NoCollision);
        Out->SetGenerateOverlapEvents(false);
        Out->SetCanEverAffectNavigation(false);
        Out->SetCastShadow(false);
        Out->SetAffectDistanceFieldLighting(false);
        Out->SetEvaluateWorldPositionOffset(false);
        Out->SetWorldTransform(bISM?FTransform(Context.WorldPosition):It.Value[0]);
        if(bISM)CastChecked<UInstancedStaticMeshComponent>(Out)->AddInstances(It.Value,false,true,false);
        Result.Add(Out);
        Count+=It.Value.Num();
    }
    UE_LOG(LogThamesForge,Display,TEXT("HLOD sector %s, %d source components > %d components (%lld placements)"),*Context.AssetsBaseName,Input.Num(),Result.Num(),Count);
    return Result;
}
