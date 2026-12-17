// Per-corner hemispherical accessibility, evaluated in metres. No lighting, albedo or texture data.
// Built with the copy of Embree supplied with UE for content authoring. No runtime dependency.
#include <embree4/rtcore.h>
#include <array>
#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <thread>
#include <vector>
#define TH_EXTERN extern "C" __declspec(dllexport)
namespace {
struct V {
    float x,y,z;
    V operator+(V o) const {return {x+o.x,y+o.y,z+o.z};}
    V operator-(V o) const {return {x-o.x,y-o.y,z-o.z};}
    V operator*(float k) const {return {x*k,y*k,z*k};}
    float dot(V o) const {return x*o.x+y*o.y+z*o.z;}
    V cross(V o) const {return {y*o.z-z*o.y,z*o.x-x*o.z,x*o.y-y*o.x};}
    float mag2() const {return dot(*this);}
    V unit() const {return *this*(1.f/std::sqrt(std::max(mag2(),1.e-20f)));}
};
static_assert(sizeof(V)==12);
struct F { uint32_t a,b,c; };
RTCDevice dev=nullptr;
RTCScene world=nullptr;
int nthreads;
std::array<V,64> samples;
int nsamples;
float coverage(const V& position, const V& normal, const V& faceN, float radius) {
    const V ref=std::abs(normal.z)<.93f?V{0,0,1}:V{1,0,0};
    const V u=normal.cross(ref).unit(),v=normal.cross(u);
    int hits=0;
    RTCRay ray{};
    ray.mask=0xffffffffU;
    ray.tnear=.00041f;
    ray.org_x=position.x;ray.org_y=position.y;ray.org_z=position.z;
    for (int i=0;i<nsamples;++i) {
        const V& h=samples[i];
        const V dir=(u*h.x)+(v*h.y)+(normal*h.z);
        if(dir.dot(faceN)<.004f)continue;
        ray.dir_x=dir.x; ray.dir_y=dir.y; ray.dir_z=dir.z;
        // Balanced micro-cavity and street-scale visibility. The two subsets sample
        // the entire hemisphere, irrespective of up, time of day and light direction.
        ray.tfar=(i&1)?radius:1.24f;
        rtcOccluded1(world,&ray,nullptr);
        hits+=ray.tfar<0.f;
    }
    return float(hits)/float(nsamples);
}
}
TH_EXTERN int th_start(int n, int samplesPerCorner){
    nthreads=std::clamp(n,1,32);nsamples=std::clamp(samplesPerCorner,4,64);
    dev=rtcNewDevice("threads=14");if(!dev)return 1;
    world=rtcNewScene(dev);if(!world)return 2;
    rtcSetSceneBuildQuality(world,RTC_BUILD_QUALITY_MEDIUM);
    for(int i=0;i<nsamples;i++){
        double az=2.39996322972865332*i;
        double r=std::sqrt((i+.5)/nsamples);
        samples[i]={float(std::cos(az)*r),float(std::sin(az)*r),float(std::sqrt(1-r*r))};
    }
    return int(rtcGetDeviceError(dev));
}
TH_EXTERN int th_add(const V* p,int count,const F* tri,int faces){
    RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_TRIANGLE);
    auto points=rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,sizeof(V),count);
    auto indices=rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,sizeof(F),faces);
    if(!points||!indices)return 1;
    std::memcpy(points,p,size_t(count)*sizeof(V));
    std::memcpy(indices,tri,size_t(faces)*sizeof(F));
    rtcCommitGeometry(g);
    rtcAttachGeometry(world,g);
    rtcReleaseGeometry(g);
    return int(rtcGetDeviceError(dev));
}
TH_EXTERN int th_commit(){rtcCommitScene(world);return int(rtcGetDeviceError(dev));}
TH_EXTERN int th_sample(const V* p,const F* tri,int count,const int16_t* normals,uint8_t* result){
    std::atomic<int> start{0};
    auto worker=[&]{
        while(true){
            int first=start.fetch_add(128);
            if(first>=count)return;
            for(int f=first;f<std::min(first+128,count);f++){
                F t=tri[f];
                V vertices[3]={p[t.a],p[t.b],p[t.c]};
                V edge0=vertices[1]-vertices[0],edge1=vertices[2]-vertices[0];
                V fn=edge0.cross(edge1).unit();
                if(fn.mag2()<.5f)continue;
                V center=vertices[0]+(edge0+edge1)*(1.f/3.f);
                float scale=std::sqrt(std::max(edge0.mag2(),edge1.mag2()));
                const float bias=std::clamp(.0021f+.0015f*scale,.002f,.027f);
                for(int j=0;j<3;j++){
                    const int idx=3*f+j;
                    const int16_t* a=normals+3*idx;
                    V n=V{float(a[0]),float(a[1]),float(a[2])}.unit();
                    if(n.dot(fn)<.58f)n=fn;
                    V inset=center-vertices[j];
                    float dist=std::sqrt(inset.mag2());
                    // Sample inside the actual polygon. Around very long quads the
                    // energy estimate comes predominantly from its interior.
                    float insetRatio=std::clamp(.034f/std::max(.001f,dist),.083f,.427f);
                    V pos=vertices[j]+inset*insetRatio+fn*bias;
                    float dark=coverage(pos,n,fn,13.6f);
                    result[idx]=uint8_t(std::clamp(std::lround(dark*255.f),0L,255L));
                }
            }
        }
    };
    std::vector<std::thread> threads;
    for(int i=1;i<nthreads && i*512<count;i++)threads.emplace_back(worker);
    worker();
    for(auto& t:threads)t.join();
    return int(rtcGetDeviceError(dev));
}
TH_EXTERN void th_end(){
    if(world)rtcReleaseScene(world);
    if(dev)rtcReleaseDevice(dev);
    world=nullptr;dev=nullptr;
}
