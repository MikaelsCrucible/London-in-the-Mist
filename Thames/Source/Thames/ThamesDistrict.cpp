#include "ThamesDistrict.h"
#include "Components/SceneComponent.h"
#include "Engine/StaticMesh.h"
#include "Engine/TextureCube.h"
#include "Materials/MaterialParameterCollection.h"
AThamesDistrict::AThamesDistrict()
{
    PrimaryActorTick.bCanEverTick=false;
    USceneComponent* Base=CreateDefaultSubobject<USceneComponent>(TEXT("Origin"));
    SetRootComponent(Base);
    Base->SetMobility(EComponentMobility::Static);
}
void AThamesDistrict::BeginPlay()
{
    Super::BeginPlay();
    if(Layer==TEXT("Drops"))SetActorHiddenInGame(true);
}
AThamesBindings::AThamesBindings()
{
    PrimaryActorTick.bCanEverTick=false;
    USceneComponent* Base=CreateDefaultSubobject<USceneComponent>(TEXT("Projection"));
    SetRootComponent(Base);
    Base->SetMobility(EComponentMobility::Static);
    bEnableAutoLODGeneration=false;
}
