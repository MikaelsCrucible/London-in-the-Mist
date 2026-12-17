// Piecewise affine vertical grading of London's public realm.
// Split convex faces in barycentric space and triangulate only after the
// three families of grid lines. Co-located paving and paint acquire the
// same height, even if their input triangulations used different vertices.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <vector>
#include <stdexcept>
namespace {
struct Vertex {
    double x,y,w[3];
    double axis(int i) const { return i==0?x:i==1?y:x-y; }
};
Vertex interp(const Vertex& a,const Vertex& b,double f) {
    Vertex p;
    p.x=a.x+(b.x-a.x)*f;p.y=a.y+(b.y-a.y)*f;
    for(int j=0;j<3;j++)p.w[j]=a.w[j]+f*(b.w[j]-a.w[j]);
    return p;
}
struct Face {
    int idx;
    double w[9];
};
static std::vector<Face> data;
struct Polygon {
    int n=0;
    Vertex p[16];
    void add(const Vertex& v) {
        if(n>=16)throw std::runtime_error("Drape: invalid clipping");
        p[n++]=v;
    }
};
void grid(const Polygon& p,int axis,double length,int face,int depth=0){
    if(depth>72)throw std::runtime_error("Drape: split depth");
    if(p.n<3)return;
    for(;axis<3;++axis) {
        double v[16];
        double low=1.e60,high=-1.e60;
        for(int i=0;i<p.n;i++) {
            v[i]=p.p[i].axis(axis);
            low=std::min(low,v[i]);high=std::max(high,v[i]);
        }
        double plane=std::round((high+low)*.5/length)*length;
        if(plane>=high-1.e-5||plane<=low+1.e-5)continue;
        Polygon left,right;
        for(int i=0;i<p.n;i++) {
            int j=(i+1)%p.n;
            const Vertex& a=p.p[i];
            const Vertex& b=p.p[j];
            double da=v[i]-plane,db=v[j]-plane;
            if(std::abs(da)<1.e-9)da=0.;
            if(std::abs(db)<1.e-9)db=0.;
            if(da<=0)left.add(a);
            if(da>=0)right.add(a);
            if(da*db<0.){
                const Vertex mid=interp(a,b,da/(da-db));
                left.add(mid);right.add(mid);
            }
        }
        grid(left,axis,length,face,depth+1);grid(right,axis,length,face,depth+1);
        return;
    }
    auto& a=p.p[0];
    for(int j=2;j<p.n;j++){
        auto& b=p.p[j-1];
        auto& c=p.p[j];
        // Signed relative area. Keep vertical wall faces as well.
        double area=(b.w[1]-a.w[1])*(c.w[2]-a.w[2])-(c.w[1]-a.w[1])*(b.w[2]-a.w[2]);
        if(area<=1.e-13)continue;
        Face out;out.idx=face;
        for(int k=0;k<3;k++){
            out.w[k]=a.w[k];out.w[3+k]=b.w[k];out.w[6+k]=c.w[k];
        }
        data.push_back(out);
    }
}
}
extern "C" __declspec(dllexport) int th_grade(const double* pts,int count,double tile,int* source,double* weights,int maxout){
    try{
        if(pts){
            data.clear();
            if(!std::isfinite(tile)||tile<2.||count<=0)return -1;
            for(int i=0;i<count;i++){
                Polygon p;
                for(int j=0;j<3;j++){
                    auto v=pts+i*6+j*2;
                    Vertex a{};a.x=v[0];a.y=v[1];a.w[j]=1.;
                    p.add(a);
                }
                grid(p,0,tile,i);
            }
        }
        if(source&&weights&&int(data.size())<=maxout) {
            for(size_t i=0;i<data.size();i++){
                source[i]=data[i].idx;
                std::copy(data[i].w,data[i].w+9,weights+9*i);
            }
        }
        return static_cast<int>(data.size());
    }catch(...){return -2;}
}
