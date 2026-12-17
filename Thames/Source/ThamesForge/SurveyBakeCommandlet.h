#pragma once
#include "CoreMinimal.h"
#include "Commandlets/Commandlet.h"
#include "SurveyBakeCommandlet.generated.h"

UCLASS()
class THAMESFORGE_API USurveyBakeCommandlet : public UCommandlet
{
    GENERATED_BODY()
public:
    USurveyBakeCommandlet();
    virtual int32 Main(const FString& Params) override;
};
