#pragma once
#include "CoreMinimal.h"
#include "WorldPartition/HLOD/HLODBuilder.h"
#include "ThamesBlockBuilder.generated.h"

/** The proxy assets have been reduced component by component from the exact survey geometry.
 * Builder tags are content hashes rather than hard references to the source mesh.
 */
UCLASS()
class THAMESFORGE_API UThamesBlockBuilder : public UHLODBuilder
{
    GENERATED_BODY()
public:
    using UHLODBuilder::Build;
    virtual bool RequiresWarmup() const override { return false; }
    virtual bool ShouldIgnoreBatchingPolicy() const override { return true; }
    virtual TArray<UActorComponent*> Build(const FHLODBuildContext& Context,const TArray<UActorComponent*>& Input) const override;
};
