#pragma once
#include "ThamesWalker.h"
#include "Engine/Canvas.h"
#include "Engine/Engine.h"
#include "Engine/Texture2D.h"
#include "CanvasItem.h"
#include "Styling/CoreStyle.h"

// The press provides high-DPI lettering at the physical output resolution.
// Design coordinates, font metrics and mouse targets deliberately coincide.
struct FThamesInk
{
    AThamesHUD& Sheet;
    UCanvas& Canvas;
    ThamesUI::FPage& U;
    UTexture2D* Masks;
    float S,X,Y;
    FThamesInk(AThamesHUD& H,UCanvas& C,ThamesUI::FPage& Page,UTexture2D* M):
        Sheet(H),Canvas(C),U(Page),Masks(M)
    {
        S=FMath::Max(.1f,FMath::Min(Canvas.SizeX/1600.f,Canvas.SizeY/1000.f));
        X=Canvas.SizeX/S;Y=Canvas.SizeY/S;
        U.Size=FVector2D(X,Y);
        U.Scale=FMath::Max(X/1440.f,Y/900.f);
        U.Hot.Reset();
    }
    static FLinearColor Hue(uint32 RGB,float Opacity=1.f)
    {
        FLinearColor C=FLinearColor::FromSRGBColor(FColor((RGB>>16)&255,(RGB>>8)&255,RGB&255));
        C.A=Opacity;return C;
    }
    bool Hot(int32 Code)const{return U.Hover==Code;}
    void Hit(int32 Code,double L,double T,double W,double H){U.Add(Code,L,T,W,H);}
    void Box(double L,double T,double W,double H,uint32 RGB,float A=1.f)
    {
        if(W>0&&H>0)Sheet.DrawRect(Hue(RGB,A),L*S,T*S,W*S,H*S);
    }
    void Line(double X0,double Y0,double X1,double Y1,uint32 C,float Weight=1.f,float Opacity=1.f)
    {
        Sheet.DrawLine(X0*S,Y0*S,X1*S,Y1*S,Hue(C,Opacity),FMath::Max(.76f,Weight*S));
    }
    void Dot(double L,double T,double R,uint32 C,float A=1.f)
    {
        if(Masks&&R>0)Sheet.DrawTexture(Masks,(L-R)*S,(T-R)*S,2*R*S,2*R*S,0,0,.5f,.5f,Hue(C,A));
    }
    void Round(double L,double T,double W,double H,double R,uint32 C,float A=1.f)
    {
        R=FMath::Min3(R,W*.5,H*.5);
        if(R<.5||!Masks){Box(L,T,W,H,C,A);return;}
        // Round all shared boundaries in physical pixels to avoid seams.
        double xx[4]={L,L+R,L+W-R,L+W},yy[4]={T,T+R,T+H-R,T+H};
        for(auto& V:xx)V=FMath::RoundToDouble(V*S);
        for(auto& V:yy)V=FMath::RoundToDouble(V*S);
        const auto Ink=Hue(C,A);
        for(int32 i=0;i<3;++i)for(int32 j=0;j<3;++j)
        {
            if(xx[i+1]<=xx[i]||yy[j+1]<=yy[j])continue;
            Sheet.DrawTexture(Masks,xx[i],yy[j],xx[i+1]-xx[i],yy[j+1]-yy[j],
                i==0?0.f:.25f,j==0?0.f:.25f,i==1?.0001f:.25f,j==1?.0001f:.25f,Ink);
        }
    }
    void Paper(double L,double T,double W,double H,double R,uint32 C=0xffffff)
    {
        Round(L-3,T-1,W+6,H+8,R+3,0x243746,.048f);
        Round(L-1,T,W+2,H+4,R+1,0x203347,.105f);
        Round(L-.5,T-.6,W+1,H+1.7,R+.6,0x142641,.137f);
        Round(L,T,W,H,R,C);
    }
    void Veil(uint32 C,float Opacity,float Size,bool Vertical=false,bool Flip=false)
    {
        if(!Masks)return;
        const double W=Vertical?X:Size,H=Vertical?Size:Y;
        Sheet.DrawTexture(Masks,(Flip?X-W:0)*S,(Flip?Y-H:0)*S,W*S,H*S,Vertical?.502f:Flip?.999f:.502f,
            Vertical?(Flip?.999f:.502f):.002f,Vertical?.45f:(Flip?-.497f:.497f),Vertical?(Flip?-.497f:.497f):.45f,Hue(C,Opacity));
    }
    struct FType : public FCanvasTextItem
    {
        using FCanvasTextItem::FCanvasTextItem;
        using FCanvasTextItem::GetTextSize;
    };
    FVector2D Print(const FString& Text,double L,double T,float Cap,uint32 C,int32 Anchor=0,bool Strong=false,
                    bool Keyline=false,float MaxWidth=0.f,float Opacity=1.f)
    {
        if(Text.IsEmpty())return FVector2D::ZeroVector;
        const float H=Cap*S;
        auto Font=FCoreStyle::GetDefaultFontStyle(Strong?"Bold":"Regular",FMath::Max(7,FMath::RoundToInt(H*.723f)));
        // Canvas in 5.8 reads UFont::FontCacheType even when Slate metrics are supplied.
        UFont* RuntimeFont=GEngine?GEngine->GetLargeFont():nullptr;
        if(!RuntimeFont)return FVector2D::ZeroVector;
        FType Glyph(FVector2D::ZeroVector,FText::FromString(Text),RuntimeFont,Hue(C,Opacity));
        Glyph.SlateFontInfo=Font;
        FVector2D Size=Glyph.GetTextSize(1.f);
        if(MaxWidth>0.f&&Size.X>MaxWidth*S)
        {
            Glyph.Scale=FVector2D(MaxWidth*S/Size.X);
            Size*=Glyph.Scale;
        }
        Glyph.Position=FVector2D(FMath::RoundToDouble(L*S-.5*Anchor*Size.X),FMath::RoundToDouble(T*S-Size.Y*.5));
        if(Keyline){Glyph.bOutlined=true;Glyph.OutlineColor=Hue(0xffffff,.94f);}
        Canvas.DrawItem(Glyph);
        return Size/S;
    }
    void Icon(int32 Type,double L,double T,double Radius,uint32 C);
};
