// Independent path cross-check against the actual converted collision tiles.
#include "visibility.cpp"
TH_EXTERN int th_trace(const V* start, const V* end, int n, float* result) {
    for (int i=0; i<n; ++i) {
        const V v=end[i]-start[i];
        RTCRayHit q{};
        q.ray.org_x=start[i].x; q.ray.org_y=start[i].y; q.ray.org_z=start[i].z;
        q.ray.dir_x=v.x; q.ray.dir_y=v.y; q.ray.dir_z=v.z;
        q.ray.mask=0xffffffff; q.ray.tnear=1.e-7f; q.ray.tfar=1.f;
        q.hit.geomID=RTC_INVALID_GEOMETRY_ID;
        rtcIntersect1(world,&q);
        result[5*i]=-1;
        if(q.hit.geomID!=RTC_INVALID_GEOMETRY_ID){
            result[5*i]=q.ray.tfar;
            V normal=V{q.hit.Ng_x,q.hit.Ng_y,q.hit.Ng_z}.unit();
            result[5*i+1]=normal.x;result[5*i+2]=normal.y;result[5*i+3]=normal.z;
            result[5*i+4]=float(q.hit.geomID);
        }
    }
    return int(rtcGetDeviceError(dev));
}

// Wind shelter and sky visibility at mean tide. The four channels are
// geometry-only directional access, never baked reflection or lighting.
TH_EXTERN int th_channel(int w,int h,float* result) {
    std::atomic<int> start{0};
    auto worker=[&]{
        RTCRayHit query{};
        while (true) {
            int j=start.fetch_add(1);
            if (j>=h)break;
            float y=-960.f+1536.f*(j+.5f)/h;
            for (int i=0;i<w;++i) {
                float x=-352.f+768.f*(i+.5f)/w;
                float* out=result+4*(i+j*w);
                float a=0,b=0,c=0,d=0;
                for (int k=0;k<nsamples;++k) {
                    RTCRay& ray=query.ray;
                    ray.org_x=x;ray.org_y=y;ray.org_z=1.322f;
                    ray.mask=0xffffffffU;ray.tnear=.035f;ray.tfar=167.f;
                    V u=samples[k];
                    bool horizontal=(k%3==0);
                    if (horizontal){u.z*=.073f;u=u.unit();}
                    ray.dir_x=u.x;ray.dir_y=u.y;ray.dir_z=u.z;
                    query.hit.geomID=RTC_INVALID_GEOMETRY_ID;
                    rtcIntersect1(world,&query);
                    if(query.hit.geomID==RTC_INVALID_GEOMETRY_ID)continue;
                    float t=ray.tfar;
                    if (horizontal) {
                        c+=std::clamp(1.f-t/167.f,0.f,1.f);
                        d+=std::clamp(1.f-t/8.f,0.f,1.f);
                    } else {
                        a+=std::clamp(1.f-t/8.f,0.f,1.f);
                        b+=std::clamp(1.f-t/64.f,0.f,1.f);
                    }
                }
                int hn=(nsamples+2)/3;
                out[0]=a/(nsamples-hn);
                out[1]=b/(nsamples-hn);
                out[2]=c/hn;
                out[3]=d/hn;
            }
        }
    };
    std::vector<std::thread> threads;
    for(int j=1;j<nthreads;j++)threads.emplace_back(worker);
    worker();
    for(auto& t:threads)t.join();
    return int(rtcGetDeviceError(dev));
}

// Geometric visibility over a horizontal plane, sampled at four altitudes.
// The cosine hemisphere is mixed with a uniform hemisphere, to include the
// horizontal contribution of the bright overcast sky to vertical masonry.
// The mask remains independent of weather, lamps, material and sun direction.
TH_EXTERN int th_courts_ext(int w,int h,float* result,float east,float north,float size) {
    constexpr float levels[4]={5.51f,7.38f,11.05f,19.8f};
    std::atomic<int> nextRow{0};
    auto worker=[&] {
        RTCRayHit q{};
        RTCRay& r=q.ray;
        r.mask=0xffffffffU;r.tnear=.0625f;
        for (;;) {
            int j=nextRow.fetch_add(1);
            if(j>=h)break;
            r.org_y=north+size*(j+.5f)/h;
            for(int i=0;i<w;++i) {
                r.org_x=east+size*(i+.5f)/w;
                // Decorrelate the azimuth between nearby columns.
                unsigned v=unsigned(i)*1302797u+unsigned(j)*1895323u;
                v^=v>>17;
                float a=6.2831853f*float(v&65535u)/65536.f;
                float co=std::cos(a),si=std::sin(a);
                V dirs[64];
                for (int k=0;k<nsamples;++k) {
                    V u=samples[k];
                    dirs[k]=V{u.x*co-u.y*si,u.y*co+u.x*si,u.z*.739f}.unit();
                }
                for(int level=0;level<4;level++) {
                    r.org_z=levels[level];
                    float blocked=0;
                    for(int k=0;k<nsamples;k++) {
                        r.tfar=58.f;
                        r.dir_x=dirs[k].x;r.dir_y=dirs[k].y;r.dir_z=dirs[k].z;
                        q.hit.geomID=RTC_INVALID_GEOMETRY_ID;
                        rtcIntersect1(world,&q);
                        if(q.hit.geomID!=RTC_INVALID_GEOMETRY_ID) {
                            float t=std::clamp((r.tfar-3.1f)/54.9f,0.f,1.f);
                            blocked+=1.f-t*t*(3.f-2.f*t);
                        }
                    }
                    result[4*(j*w+i)+level]=blocked/float(nsamples);
                }
            }
        }
    };
    std::vector<std::thread> threads;
    for(int i=1;i<nthreads;i++)threads.emplace_back(worker);
    worker();
    for(auto& t:threads)t.join();
    return int(rtcGetDeviceError(dev));
}

TH_EXTERN int th_courts(int w,int h,float* result) {return th_courts_ext(w,h,result,-896.f,-960.f,1536.f);}
