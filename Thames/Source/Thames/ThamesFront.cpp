#include "ThamesWalker.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/PlayerInput.h"
#include "Kismet/KismetSystemLibrary.h"

void AThamesWalker::PointerMode(APlayerController* PC,bool bOpen)
{
    if(!PC||bBatch)return;
    PC->bShowMouseCursor=bOpen;
    PC->CurrentMouseCursor=EMouseCursor::Default;
    if(bOpen)
        PC->SetInputMode(FInputModeGameAndUI().SetLockMouseToViewportBehavior(EMouseLockMode::DoNotLock).SetHideCursorDuringCapture(false));
    else PC->SetInputMode(FInputModeGameOnly().SetConsumeCaptureMouseDown(false));
}

void AThamesWalker::Welcome(APlayerController* PC,bool Open)
{
    if(Open)
    {
        if(Riding())Leave(true);
        StopJump();bFlying=bCamera=bStop=bTour=false;
        Speed=FVector::ZeroVector;
        LensDial=-1;LatchedSpeed=0;UI.Focus=ThamesUI::Play;
        if(!Options.BeforeTitle)
        {
            Options.BeforeTitle=Options.Weather;SetWeather(3);
            TeleportLens(Survey.bPilot?212:1,false);
        }
    }
    else if(Options.BeforeTitle)
    {
        const int W=Options.BeforeTitle;
        Options.BeforeTitle=0;SetWeather(W);
    }
    bHelp=false;bAtlas=false;UI.bTitle=Open;UI.bConfirm=false;UI.bKeys=false;UI.Begin();
    IntroTime=Open?0:4.6f;HintTime=0;
    PointerMode(PC,Open);
    if(PC&&PC->PlayerCameraManager)PC->PlayerCameraManager->SetGameCameraCutThisFrame();
    UE_LOG(LogTemp,Display,TEXT("THAMES_WELCOME title=%d"),int(Open));
}

void AThamesWalker::SampleInterface(APlayerController* PC)
{
    UI.Hover=0;
    if(!(bAtlas||bHelp||UI.bTitle||UI.bConfirm)||!PC)return;
    int32 W,H;PC->GetViewportSize(W,H);
    const float S=FMath::Max(.1f,FMath::Min(W/1600.f,H/1000.f));
    UI.Size=FVector2D(W/S,H/S);
    UI.Scale=FMath::Max(UI.Size.X/1440.,UI.Size.Y/900.);
    float A=0,B=0;
    UI.bCursor=!bBatch&&PC->GetMousePosition(A,B);
    if(!UI.bCursor)return;
    UI.Pointer=FVector2D(A/S,B/S);
    UI.Hover=UI.At(UI.Pointer);
    PC->CurrentMouseCursor=UI.Hover==ThamesUI::Find?EMouseCursor::TextEditBeam:
        UI.Hover?EMouseCursor::Hand:bAtlas?EMouseCursor::GrabHand:EMouseCursor::Default;
    if(FVector2D::Distance(UI.Pointer,LastMouse)>.68&&UI.bTitle&&!bHelp&&
        UI.Hover>=ThamesUI::Play&&UI.Hover<=ThamesUI::Exit)UI.Focus=UI.Hover;
    LastMouse=UI.Pointer;
}

FKey AThamesWalker::MenuInput(APlayerController* PC)
{
    using namespace ThamesUI;
    auto Key=[PC](const FKey& K){return PC->WasInputKeyJustPressed(K);};
    int32 Code=UI.Deferred;
    UI.Deferred=0;
    if(Key(EKeys::LeftMouseButton))Code=UI.Hover;
    const bool Back=Key(EKeys::Escape)||Key(EKeys::RightMouseButton);
    const bool Choose=Key(EKeys::Enter)||Key(EKeys::SpaceBar);
    if(UI.bConfirm)
    {
        if(Back||Code==Cancel){UI.bConfirm=false;UI.Begin();}
        else if(Code==Confirm||Choose)
        {
            Options.Write();
            if(!bBatch)UKismetSystemLibrary::QuitGame(this,PC,EQuitPreference::Quit,false);
        }
        return FKey();
    }
    if(Back||Key(EKeys::F1))
    {
        if(UI.bKeys)UI.bKeys=false;
        else if(bHelp)HelpScreen(PC,false);
        else HelpScreen(PC,true);
        return FKey();
    }
    if(Key(EKeys::M))Code=City;
    if(Key(EKeys::X))Code=ThamesUI::Exit;
    if(bHelp)
    {
        if(Choose)Code=Resume;
        if(Key(EKeys::Tab))Code=Controls;
        static const FKey Switches[]={EKeys::F2,EKeys::F3,EKeys::F4,EKeys::F5,EKeys::F6,EKeys::F7,EKeys::F8,EKeys::F9,EKeys::F10};
        static const FKey Climate[]={EKeys::One,EKeys::Two,EKeys::Three,EKeys::Four,EKeys::Five,EKeys::Six};
        if(Code>=MenuSky&&Code<MenuSky+6)
        {
            Options.BeforeTitle=0;SetWeather(Code-MenuSky+1);return FKey();
        }
        for(int J=0;J<6;J++)if(Key(Climate[J])){Options.BeforeTitle=0;SetWeather(J+1);return FKey();}
        for(int J=0;J<9;J++)if(Code==Setup+J||Key(Switches[J]))
        {
            if(J==5&&UI.bTitle)return FKey();
            return Switches[J];
        }
        if(Code==ThamesUI::Slower||Key(EKeys::Hyphen))return EKeys::Hyphen;
        if(Code==ThamesUI::Faster||Key(EKeys::Equals))return EKeys::Equals;
        if(Code==ToggleMini||Key(EKeys::I))return EKeys::I;
        if(Code==Legends||Key(EKeys::H))return EKeys::H;
        if(Code==ThamesUI::Camera||Key(EKeys::V)){Options.bThird=!Options.bThird;Options.Write();return FKey();}
        if(!UI.bTitle&&Key(EKeys::G))Code=Guided;
        if(!UI.bTitle&&Key(EKeys::F))Code=Vista;
    }
    else if(UI.bTitle)
    {
        if(Key(EKeys::W)||Key(EKeys::Up))UI.Focus=UI.Focus<=Play?int(ThamesUI::Exit):UI.Focus-1;
        if(Key(EKeys::S)||Key(EKeys::Down))UI.Focus=UI.Focus>=ThamesUI::Exit?int(Play):UI.Focus+1;
        if(Choose)Code=UI.Focus;
    }
    if(Code==Play)Welcome(PC,false);
    else if(Code==City){ShowPlan(PC,true);}
    else if(Code==Guided)
    {
        if(UI.bTitle)Welcome(PC,false);
        if(bHelp)HelpScreen(PC,false);
        if(Riding())Leave(true);
        EnterTour(14,0.);
    }
    else if(Code==Configure)HelpScreen(PC,true);
    else if(Code==Resume)HelpScreen(PC,false);
    else if(Code==Controls)UI.bKeys=!UI.bKeys;
    else if(Code==ThamesUI::Home)Welcome(PC,true);
    else if(Code==Vista&&!UI.bTitle){HelpScreen(PC,false);return EKeys::F;}
    else if(Code==ThamesUI::Exit){UI.bConfirm=true;UI.Begin();}
    return FKey();
}
