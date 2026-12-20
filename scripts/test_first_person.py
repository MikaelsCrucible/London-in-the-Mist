"""Exercise the C++ pose clock on a host without a UE installation."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class BodyTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which('c++'), 'C++ compiler unavailable')
    def test_view_and_motion(self):
        source = r"""
#include "ThamesBody.h"
#include <cassert>
#include <initializer_list>
using namespace ThamesBody;

int main()
{
    assert(View(false,0,false,true)==EView::First);
    assert(View(false,0,false,false)==EView::Hidden);
    assert(View(true,46,false,true)==EView::Hidden);
    assert(View(true,50,false,false)==EView::Third);
    assert(View(false,0,true,true)==EView::Hidden);
    assert(View(true,325,true,true)==EView::Hidden);

    FGait gait;
    for(int rate : {24,60,144})
    {
        for(int sign : {-1,1})
        {
            gait={};
            const double initial=gait.Phase;
            int contacts=0;
            for(int frame=0;frame<rate;++frame)
            {
                gait.Advance(EView::First,1./rate,CycleCm,sign,0,false,0);
                assert(gait.Phase>=0 && gait.Phase<Period);
                assert(gait.First && gait.Weight>=0 && gait.Weight<=1);
                if(frame==0)assert((gait.Phase-initial)*sign>0);
                if(gait.Contact)++contacts;
            }
            assert(contacts==2 && std::abs(gait.Phase-initial)<1.e-6);
            assert(gait.Weight>.99);
        }
    }
    gait.Advance(EView::First,.1,438,1,0,false,0);
    const auto jump=gait;
    for(int i=0;i<60;++i)
    {
        gait.Advance(EView::First,1./60,300,1,0,true,1);
        assert(gait.Phase==jump.Phase && gait.Weight==jump.Weight && !gait.Contact);
    }
    for(int i=0;i<60;++i)
    {
        gait.Advance(EView::First,1./60,162,0,-1,false,0);
        assert(gait.Turn>=-18 && gait.Turn<0);
    }
    assert(gait.Turn<-17);
    for(int i=0;i<60;++i)
    {
        gait.Advance(EView::First,1./60,0,0,0,false,0);
        assert(!gait.Contact);
    }
    assert(gait.Weight==0 && gait.Turn==0);
    gait.Advance(EView::Third,.1,127,0,1,false,0);
    assert(gait.Weight>0 && !gait.First && !gait.Contact && gait.Turn==0);
    gait.Advance(EView::Hidden,.1,127,0,1,false,0);
    assert(gait.Weight==0 && !gait.Contact && !gait.First);

    // At a 76 degree horizontal FOV, looking down on a 16:9 display,
    // both gloves and toes project inside the viewport. The face stays behind it.
    const double vertical=std::tan(38.*3.14159265/180.)*9./16.;
    assert(19.2*.965+5.<EyeLead);
    assert(std::abs(EyeLead-7.)<(168.2-81.)*vertical);
    assert(std::abs(EyeLead-16.)<(168.2-8.)*vertical);
    assert(35.<(168.2-81.)*vertical*16./9.);
}
"""
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temp:
            binary = Path(temp)/'body'
            subprocess.run(['c++', '-std=c++20', '-Wall', '-Wextra', '-Werror',
                            '-I', root/'Thames/Source/Thames', '-x', 'c++', '-',
                            '-o', binary], input=source, text=True, check=True)
            subprocess.run([binary], check=True)


if __name__ == '__main__':
    unittest.main()
