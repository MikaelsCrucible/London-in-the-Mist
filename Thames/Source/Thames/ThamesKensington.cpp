#include "ThamesKensington.h"
#include "ThamesData.h"
#include "ThamesWalker.h"
#include "ThamesDistrict.h"
#include "Components/StaticMeshComponent.h"
#include "Components/InstancedStaticMeshComponent.h"
#include "Engine/AssetManager.h"
#include "Components/PointLightComponent.h"
#include "Engine/StaticMesh.h"
#include "GameFramework/PlayerController.h"
#include "Misc/FileHelper.h"
#include "Serialization/JsonReader.h"
#include "Serialization/JsonSerializer.h"

bool FThamesKensington::Open()
{
    FString Text;
    const FString File=FPaths::ProjectContentDir()/TEXT("KensingtonData/district.json");
    if(!FFileHelper::LoadFileToString(Text,*File))return false;
    FThamesSurvey::FEntry Doc;
    auto Reader=TJsonReaderFactory<>::Create(Text);
    if(!FJsonSerializer::Deserialize(Reader,Doc)||!Doc||Doc->GetIntegerField(TEXT("version"))!=1)return false;
    if(Doc->GetStringField(TEXT("collision"))!=TEXT("63a45ceabc956ea7dc56c30dbe0f394225d77c2f815d20083ff25853a7dd38cd"))
        return false;
    for(const auto& It:Doc->GetArrayField(TEXT("stops")))
    {
        const auto& P=It->AsArray();
        if(P.Num()!=5)return false;
        Stops.Add(FStop{FThamesSurvey::V(P),FRotator(P[4]->AsNumber(),P[3]->AsNumber(),0)});
    }
    for(const auto& It:Doc->GetArrayField(TEXT("cells")))
    {
        const auto& Row=It->AsObject();
        if(!Row)return false;
        auto& Cell=Cells.AddDefaulted_GetRef();
        const auto& O=Row->GetArrayField(TEXT("origin"));
        const auto& B=Row->GetArrayField(TEXT("bounds"));
        if(O.Num()!=3||B.Num()!=4)return false;
        Cell.Origin=FThamesSurvey::V(O);
        Cell.Min=FVector2D(Cell.Origin)+FVector2D(B[0]->AsNumber(),B[1]->AsNumber());
        Cell.Max=FVector2D(Cell.Origin)+FVector2D(B[2]->AsNumber(),B[3]->AsNumber());
        for(const auto& Light:Row->GetArrayField(TEXT("lamps")))
        {
            const auto& Values=Light->AsArray();
            if(Values.Num()!=8)return false;
            auto& L=Cell.Lamps.AddDefaulted_GetRef();
            L.Position=FThamesSurvey::V(Values);
            L.Hue=FLinearColor(Values[3]->AsNumber(),Values[4]->AsNumber(),Values[5]->AsNumber());
            L.Day=Values[6]->AsNumber();
            L.Dusk=Values[7]->AsNumber();
        }
        auto Add=[&](const FString& Name)
        {
            Cell.Paths.Emplace(FString(TEXT("/Game/Kensington/Mesh/"))+Name+TEXT(".")+Name);
        };
        const FString ID=Row->GetStringField(TEXT("id"));
        Add(TEXT("View")+ID);
        Add(TEXT("Foot")+ID);
        const auto& Groups=Row->GetObjectField(TEXT("kits"));
        if(!Groups)return false;
        for(const auto& Pair:Groups->Values)
        {
            Add(Pair.Key);
            auto& Batch=Cell.Kits.AddDefaulted_GetRef();
            for(const auto& Item:Pair.Value->AsArray())
            {
                const auto& T=Item->AsArray();
                if(T.Num()!=10)return false;
                Batch.Emplace(FThamesSurvey::Q(T,3),FThamesSurvey::V(T)-Cell.Origin,FThamesSurvey::V(T,7));
            }
        }
    }
    return Stops.Num()==Count&&Cells.Num()==370;
}

void FThamesKensington::FCell::Release()
{
    for(auto& Lamp:Lamps)if(auto* Light=Lamp.Light.Get()){Light->DestroyComponent();Lamp.Light.Reset();}
    for(auto& Part:Parts)if(auto* C=Part.Get())C->DestroyComponent();
    Parts.Reset();
    if(Ticket)Ticket->CancelHandle();
    Ticket.Reset();
    Broken=false;
}

FThamesKensington::~FThamesKensington()
{
    for(auto& C:Cells)C.Release();
}

bool FThamesKensington::FCell::Register(AActor* Host)
{
    // Validate every dependency before publishing a cell. A missing wall must not
    // leave a walkable invisible street, or a visible street without its floor.
    TArray<UStaticMesh*> Meshes;
    for(const auto& Path:Paths)
    {
        auto* Mesh=Cast<UStaticMesh>(Path.ResolveObject());
        if(!Mesh)return false;
        Meshes.Add(Mesh);
    }
    for(int32 I=0;I<Meshes.Num();++I)
    {
        const bool Foot=I==1;
        auto* Group=I>=2?NewObject<UInstancedStaticMeshComponent>(Host,NAME_None,RF_Transient):nullptr;
        UStaticMeshComponent* C=Group?static_cast<UStaticMeshComponent*>(Group):
            NewObject<UStaticMeshComponent>(Host,NAME_None,RF_Transient);
        C->SetMobility(EComponentMobility::Movable);
        C->SetCanEverAffectNavigation(false);
        C->SetGenerateOverlapEvents(false);
        C->SetStaticMesh(Meshes[I]);
        C->SetCollisionEnabled(Foot?ECollisionEnabled::QueryOnly:ECollisionEnabled::NoCollision);
        C->SetCollisionResponseToAllChannels(ECR_Ignore);
        if(Foot)C->SetCollisionResponseToChannel(ECC_Visibility,ECR_Block);
        C->SetHiddenInGame(Foot);
        C->SetVisibility(!Foot);
        C->SetCastShadow(!Foot);
        C->SetWorldLocation(Origin);
        if(Group)Group->AddInstances(Kits[I-2],false,false,false);
        C->RegisterComponent();
        Parts.Add(C);
    }
    return true;
}

void FThamesKensington::FCell::LightStreet(AActor* Host,const FVector& Feet,bool Night)
{
    // The Thames sky is already active. Approximate only nearby practical lights,
    // especially the underground platforms, using the project's low exposure scale.
    for(auto& Lamp:Lamps)
    {
        const float Power=Night?Lamp.Dusk:Lamp.Day;
        const double Limit=Lamp.Light.IsValid()?4800.:4000.;
        if(Power<=0||FVector::DistSquared(Feet,Lamp.Position)>Limit*Limit)
        {
            if(auto* L=Lamp.Light.Get()){L->DestroyComponent();Lamp.Light.Reset();}
            continue;
        }
        if(!Lamp.Light.IsValid())
        {
            auto* L=NewObject<UPointLightComponent>(Host,NAME_None,RF_Transient);
            L->SetMobility(EComponentMobility::Movable);
            L->SetWorldLocation(Lamp.Position);
            L->SetCastShadows(false);
            L->SetIntensityUnits(ELightUnits::Candelas);
            L->SetLightColor(Lamp.Hue,false);
            L->SetAttenuationRadius(720.f);
            L->SetSourceRadius(22.f);
            L->SetVolumetricScatteringIntensity(0.f);
            L->SetIntensity(Power*.016f);
            L->RegisterComponent();
            Lamp.Light=L;
        }
        else Lamp.Light->SetIntensity(Power*.016f);
    }
}

void FThamesKensington::Update(AActor* Host,const FVector& Feet,bool Waiting,float Delta,int32 Weather)
{
    if(!West(Feet))
    {
        if(Active)for(auto& C:Cells)C.Release();
        Next=0;Active=Failed=false;Ready=true;
        return;
    }
    if(!Waiting&&(Next-=Delta)>0)return;
    Active=true;Next=.08f;
    Ready=true;Failed=false;
    if(!Host){Ready=false;Failed=true;return;}
    const FVector2D P(Feet);
    int32 Loading=0,Registered=0;
    TArray<TPair<double,int32>> Queue;
    for(int32 I=0;I<Cells.Num();++I)
    {
        auto& Cell=Cells[I];
        const FVector2D Closest(FMath::Clamp(P.X,Cell.Min.X,Cell.Max.X),FMath::Clamp(P.Y,Cell.Min.Y,Cell.Max.Y));
        const double D=(P-Closest).SizeSquared();
        if(D>39000.*39000.)
        {
            if(Cell.Ticket||Cell.Broken)Cell.Release();
            continue;
        }
        if(Cell.Ticket&&Cell.Parts.IsEmpty())
        {
            if(!Cell.Ticket->HasLoadCompleted()||Registered>=(Waiting?4:1))++Loading;
            else
            {
                ++Registered;
                if(!Cell.Register(Host))
                {
                    UE_LOG(LogTemp,Error,TEXT("Kensington missing assets in %s"),*Cell.Paths[0].ToString());
                    Cell.Release();Cell.Broken=true;
                }
            }
        }
        if(!Cell.Parts.IsEmpty()&&!Cell.Lamps.IsEmpty())Cell.LightStreet(Host,Feet,Weather==4||Weather==5);
        if(D<11500.*11500.&&Cell.Parts.IsEmpty())
        {
            Ready=false;
            Failed|=Cell.Broken;
        }
        if(!Cell.Ticket&&!Cell.Broken&&D<31000.*31000.)Queue.Emplace(D,I);
    }
    Queue.Sort([](const auto& A,const auto& B){return A.Key<B.Key;});
    for(const auto& Item:Queue)
    {
        if(Loading>=(Waiting?6:2))break;
        auto& Cell=Cells[Item.Value];
        Cell.Ticket=UAssetManager::GetStreamableManager().RequestAsyncLoad(
            Cell.Paths,FStreamableDelegate(),FStreamableManager::DefaultAsyncLoadPriority);
        if(!Cell.Ticket)Cell.Broken=true;
        ++Loading;
    }
}

void AThamesWalker::VisitKensington(APlayerController* PC,int32 Index)
{
    if(!Kensington||!Kensington->Stops.IsValidIndex(Index))return;
    UI.bFromSetup=false;
    if(bAtlas)ShowPlan(PC,false);
    if(UI.bTitle)Welcome(PC,false);
    if(Riding())Leave(false);
    bTour=bFlying=bCamera=bStop=false;
    LensShift=FVector2D::ZeroVector;
    Fov=GoalFov=79;
    WestStop=Index;
    const auto& Target=Kensington->Stops[Index];
    Look=Target.Look;
    Preload(Target.Feet,true);
    IntroTime=0;
    Notify(ThamesWest::Names[Index],4.f);
}

void AThamesWalker::WestKeys(APlayerController* PC)
{
    const auto Press=[PC](FKey Key){return PC->WasInputKeyJustPressed(Key);};
    constexpr int32 NumStops=FThamesKensington::Count;
    const int32 Click=Press(EKeys::LeftMouseButton)?UI.Hover:0;
    if(Press(EKeys::Escape)||Press(EKeys::RightMouseButton)||Press(EKeys::M)||Click==ThamesUI::MapExit)
    {
        ShowPlan(PC,false);return;
    }
    if(Press(EKeys::Tab)||Click==ThamesUI::WestPage)
    {
        UI.Begin();bWestPage=false;
        UI.Centre=FVector2D(450,405);UI.Zoom=1.04;UI.Bounds();return;
    }
    if(Press(EKeys::Down)||Press(EKeys::S))WestStop=(WestStop+1)%NumStops;
    if(Press(EKeys::Up)||Press(EKeys::W))WestStop=(WestStop+NumStops-1)%NumStops;
    if(Press(EKeys::Enter)){VisitKensington(PC,WestStop);return;}
    static const FKey Digits[]={EKeys::One,EKeys::Two,EKeys::Three,EKeys::Four,EKeys::Five,
        EKeys::Six,EKeys::Seven,EKeys::Eight,EKeys::Nine};
    for(int32 I=0;I<NumStops;++I)
        if(Press(Digits[I])||Click==ThamesUI::WestPin+I){VisitKensington(PC,I);return;}
}
