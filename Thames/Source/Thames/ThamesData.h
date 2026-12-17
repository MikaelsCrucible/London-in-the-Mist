#pragma once
#include "CoreMinimal.h"
#include "Dom/JsonObject.h"

struct FThamesLens
{
    int Number=0;
    FString Name;
    FVector Centre=FVector::ZeroVector;
    FVector Capsule=FVector::ZeroVector;
    FQuat Q=FQuat::Identity;
    float Fov=72;
    FVector2D Shift=FVector2D::ZeroVector;
    bool bAboard=false;
};
struct FThamesKnot
{
    double Distance=0;
    FVector Feet;
    FVector Tangent;
};
struct FThamesPath
{
    FString Name;
    TArray<FThamesKnot> Steps;
    double Length() const {return Steps.IsEmpty()?0:Steps.Last().Distance;}
    FThamesKnot Sample(double S) const;
    double Nearest(const FVector& Position,double* OutDistance=nullptr) const;
};
struct FThamesSurvey
{
    TArray<FThamesLens> Lenses;
    TArray<FThamesPath> Routes;
    bool bPilot=false;
    using FEntry=TSharedPtr<FJsonObject>;
    using FNumbers=TArray<TSharedPtr<FJsonValue>>;
    static FString Asset(const FString& Name);
    static FEntry Read(const FString& Name);
    static FVector V(const FNumbers& D,int Offset=0);
    static FQuat Q(const FNumbers& D,int Offset=0);
    bool Open();
};
