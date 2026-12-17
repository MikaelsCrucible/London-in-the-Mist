#pragma once
#include "ThamesAtlas.h"
// Search-only destinations have their own IDs so the original walkable
// premises, journey bookmarks and illustrated cards never change numbering.
namespace ThamesLocalGuide
{
    struct FEntry
    {
        const TCHAR* Title;
        const TCHAR* English;
        const TCHAR* Category;
        const TCHAR* Address;
        const TCHAR* Note;
        const TCHAR* Aliases;
        const TCHAR* Query;
        const TCHAR* Site;
        int32 Type;
        double East,North,Height,Yaw,Pitch;
        FVector Feet() const {return FVector(100.*North,100.*East,100.*Height);}
    };
    inline constexpr FEntry Landings[]={
        {TEXT("伦敦眼码头"),TEXT("London Eye Pier"),TEXT("游船 · 登船口"),TEXT("The Queen’s Walk, South Bank"),TEXT("面向跳板按 E 登船，再按 E 出发。可在上层甲板走动，按 B 返回码头。"),TEXT("Waterloo Pier River Cruises 船票 泰晤士河 泰晤士游船 轮渡 登船"),
            TEXT("London%20Eye%20Waterloo%20Pier"),TEXT("https://www.cityexperiences.com/london/city-cruises/london-eye-pier/"),1,48.50446,-50.9469,2.66,-84.018,-6},
        {TEXT("银禧花园"),TEXT("Jubilee Gardens"),TEXT("公园 · 步道"),TEXT("Belvedere Road, South Bank"),TEXT("从河边的花园入口沿石边小径散步，也可以直接走上草坡。"),TEXT("朱比利花园 金禧花园 城市公园 南岸 草坪 花园"),
            TEXT("Jubilee%20Gardens%20London%20Eye"),TEXT("https://jubileegardens.org.uk/visiting-jubilee-gardens/"),1,148.008,10.739,5.135,94.97,-2.61},
        {TEXT("南岸旋转木马"),TEXT("Golden Carousel"),TEXT("游乐设施 · 外观"),TEXT("The Queen’s Walk, South Bank"),TEXT("临河的传统旋转木马。可以走近看彩绘和雕花，游戏中暂未开放乘坐。"),TEXT("悬览木马 旋转木馬 马车 旋转木马 女王步道 South Bank"),
            TEXT("Golden%20Carousel%20Queens%20Walk%20London%20Eye"),TEXT("https://southbank.london/see-and-do/queens-walk"),1,159.08589,117.44793,5.134,92.89,3.94},
        {TEXT("桥间市集"),TEXT("Between the Bridges"),TEXT("露天餐饮 · 季节场地"),TEXT("The Queen’s Walk, South Bank"),TEXT("旋转木马旁的彩色入口通往露天座位区。这里还原了夏季布置，现实活动会随季节改变。"),TEXT("酒吧 夏季 市场 南岸 夜市 啤酒花园 演出 红伞"),
            TEXT("Between%20the%20Bridges%20South%20Bank"),TEXT("https://www.betweenthebridges.co.uk/"),2,170.821,126.237,5.114,106.57,5.6},
        {TEXT("La Cocinita"),TEXT("La Cocinita"),TEXT("街头小吃 · 售卖窗"),TEXT("Between the Bridges, South Bank"),TEXT("桥头的绿色食品摊，主营热狗和西班牙油条。可以走到窗口看餐牌。"),TEXT("油条 冰淇淋 热狗 甜品 小吃摊 绿亭 churros hot dogs"),
            TEXT("Between%20the%20Bridges%20South%20Bank"),TEXT("https://www.betweenthebridges.co.uk/eat-food"),2,190.641,147.708,5.133,108.89,3.69},
        {TEXT("院长庭院"),TEXT("Dean’s Yard"),TEXT("庭院 · 拱门"),TEXT("The Sanctuary, Westminster"),TEXT("沿草坪走向北侧石拱门，可穿过门洞回到威斯敏斯特教堂前的广场。"),TEXT("修道院 庭院 西敏寺 石门 门楼 迪恩 Dean Yard"),
            TEXT("Deans%20Yard%20Westminster"),TEXT("https://www.westminster-abbey.org/visit-us"),1,-546.87817,-564.12728,3.952,-0.48,14.82},
        {TEXT("伦敦水族馆"),TEXT("SEA LIFE London Aquarium"),TEXT("景点 · 河岸入口"),TEXT("County Hall, Westminster Bridge Road"),TEXT("郡政厅临河的蓝色入口。可以走近查看石拱、门廊和橱窗，馆内展区未开放。"),TEXT("海洋馆 水族馆 Aquarium SEA LIFE 海洋世界"),
            TEXT("SEA%20LIFE%20London%20Aquarium"),TEXT("https://www.visitsealife.com/london/plan-your-visit/before-you-visit/directions-parking/"),1,102.82167,-236.0232,5.134,80.48,9.61},
        {TEXT("伦敦地牢"),TEXT("The London Dungeon"),TEXT("景点 · 河岸入口"),TEXT("County Hall, Westminster Bridge Road"),TEXT("沿郡政厅的河畔步道可以找到地牢招牌。可在门前探索，馆内展演未开放。"),TEXT("伦敦地窖 鬼屋 探险 地牢"),
            TEXT("The%20London%20Dungeon"),TEXT("https://www.thedungeons.com/london/plan-your-visit/information/faqs/"),1,108.75617,-166.47021,5.134,82.104,4.974},
        {TEXT("伦敦眼售票处"),TEXT("London Eye Ticket Office"),TEXT("游客服务 · 售票口"),TEXT("County Hall, South Bank"),TEXT("售票和咨询窗口在郡政厅一侧。游戏中乘坐伦敦眼可以直接前往登舱处。"),TEXT("游客中心 售票大厅 咨询台 Tickets office"),
            TEXT("London%20Eye%20ticket%20office%20County%20Hall"),TEXT("https://www.londoneye.com/plan-your-visit/before-you-visit/directions/"),1,120.85775,-92.26744,5.134,117.596,4.641},
        {TEXT("伦敦眼登舱处"),TEXT("London Eye Boarding"),TEXT("摩天轮 · 登舱处"),TEXT("The Queen’s Walk, South Bank"),TEXT("抵达平台后按 E 登舱。登舱后可以自由走动，空格调整转速，再按 E 回到平台。"),TEXT("上摩天轮 摩天轮乘坐 胶囊 登轮 登舱 轿厢 观景舱"),
            TEXT("London%20Eye%20boarding%20South%20Bank"),TEXT("https://www.londoneye.com/plan-your-visit/on-arrival/"),1,110.80727,-57.49648,7.083,-84.14,-4},
        {TEXT("郡政厅桥头门廊"),TEXT("County Hall Bridge Entrance"),TEXT("建筑 · 门厅外观"),TEXT("Westminster Bridge Road, South Bank"),TEXT("威斯敏斯特桥南端的河岸入口。阶前能看到金属门框、扇形窗和门厅灯。"),TEXT("郡政厅 主入口 桥头 接待处 大厅"),
            TEXT("County%20Hall%20Westminster%20Bridge"),TEXT(""),1,98.30869,-305.51069,5.134,109.467,5.83},
        {TEXT("黑格元帅骑马像"),TEXT("Earl Haig Memorial"),TEXT("纪念碑 · 白厅"),TEXT("Whitehall, Westminster"),TEXT("面向白厅道路中央的青铜骑马像。可以绕到对面观察马身轮廓和石座铭文。"),TEXT("海格 纪念像 雕塑 纪念碑 骑兵 骑士 骑马 Field Marshal Earl Haig"),
            TEXT("Statue%20of%20Field%20Marshal%20Earl%20Haig%20Whitehall"),TEXT("https://historicengland.org.uk/listing/the-list/list-entry/1066109"),1,-345.09978,35.80485,4.079,-90.459,9.48},
        {TEXT("Beany Green"),TEXT("Beany Green Coffee"),TEXT("咖啡与甜点 · 外带窗口"),TEXT("Riverside Terrace, Southbank Centre"),TEXT("步行桥旁的彩绘集装箱咖啡亭。到淡蓝色雨篷下可以看到咖啡机、糕点和手写餐牌。"),TEXT("咖啡 咖啡亭 澳式咖啡 香蕉面包 桥下 咖啡摊 Beany Green Southbank"),
            TEXT("Beany%20Green%20Southbank%20Centre"),TEXT("https://www.southbankcentre.co.uk/food-and-drink/beany-green/"),4,203.6718,202.9568,5.1,-155.096,1.31},
        {TEXT("Truffle Burger"),TEXT("Truffle Burger Southbank"),TEXT("餐厅 · 夏季摊位"),TEXT("Hungerford Bridge, South Bank"),TEXT("木檐下的汉堡窗口，旁边是饮品吧。这里保留了 2026 年夏季的市集布置。"),TEXT("松露 汉堡 薯条 桥下 市集 季节美食 burger food"),
            TEXT("Truffle%20Burger%20Southbank"),TEXT("https://www.southbankcentre.co.uk/food-and-drink/truffle-burger/"),2,197.4315,189.0263,5.1,24.904,1.61},
        {TEXT("Puzzles Bar"),TEXT("Puzzles at Southbank Centre"),TEXT("饮品 · 夏季摊位"),TEXT("Hungerford Bridge, South Bank"),TEXT("在松露汉堡和热狗摊之间。柜台陈列冰沙机和饮品，场景按 2026 年夏季布置。"),TEXT("桥下 饮品 鸡尾酒 冰沙 酒吧 露天果汁 甜品 bar"),
            TEXT("Puzzles%20Bar%20Southbank%20Centre"),TEXT("https://www.southbankcentre.co.uk/food-and-drink/puzzles-bar/"),2,198.89305,187.78105,5.13,99.334,3.81},
        {TEXT("Frank!"),TEXT("Frank! Hot Dogs"),TEXT("餐厅 · 夏季摊位"),TEXT("Hungerford Bridge, South Bank"),TEXT("红白条纹雨篷下的热狗摊。这里还原了 2026 年夏季桥下餐区，现实摊位随季节变化。"),TEXT("热狗 红白条纹 汉堡 桥下 薯条 热狗摊 Hot Dogs"),
            TEXT("Frank%20Hot%20Dogs%20Southbank%20Centre"),TEXT("https://www.southbankcentre.co.uk/food-and-drink/frank/"),2,193.7713,182.5934,5.1,100.26,1.69},
        {TEXT("金禧桥无障碍电梯"),TEXT("Golden Jubilee Bridge Lift"),TEXT("交通 · 三层电梯"),TEXT("The Queen’s Walk, South Bank"),TEXT("按 E 呼叫并进轿厢。数字 0 回河岸，1 到露台，2 到桥面，B 可取消。游戏中电梯的运行状态独立于现实。"),TEXT("楼梯 升降机 金禧步行桥 Jubilee Footbridge Lift Elevator Step free Riverside"),
            TEXT("Golden%20Jubilee%20Bridge%20Lift%20South%20Bank"),TEXT("https://www.accessable.co.uk/london-south-bank/london-south-bank-streets-public-spaces-and-parks/access-guides/the-queen-s-walk-between-golden-jubilee-bridges-and-waterloo-bridge"),1,202.04778,210.60593,5.118,114.9036,-2.77},
        {TEXT("节日音乐厅餐吧"),TEXT("Festival Bar & Kitchen"),TEXT("餐厅 · 皇家节日音乐厅"),TEXT("Royal Festival Hall, Level 2"),TEXT("河景露台玻璃门内的餐吧。沿木饰面长吧台走向任一组感应门，就能回到露台。"),TEXT("餐厅 酒吧 餐吧 咖啡馆 披萨 南岸中心 Royal Festival Hall GF Festival Bar Kitchen Pizza"),
            TEXT("Festival%20Bar%20and%20Kitchen%20Royal%20Festival%20Hall"),TEXT("https://www.southbankcentre.co.uk/food-and-drink/festival-bar-kitchen/"),2,263.90485,236.98662,8.377,99.59285,-6.9962},
        {TEXT("南岸河景露台"),TEXT("Riverside Terrace"),TEXT("公共露台 · 观景"),TEXT("Royal Festival Hall, Level 2"),TEXT("沿河的上层平台。穿过遮阳伞和吧台可以远望国会大厦方向，两座宽梯通往楼下餐厅和书店。"),TEXT("河岸露台 金禧桥 音乐会 南岸中心 酒吧 Terrace Bar Southbank Centre Summer"),
            TEXT("Riverside%20Terrace%20Southbank%20Centre"),TEXT("https://www.southbankcentre.co.uk/venues/outdoor-spaces/riverside-terrace/"),1,251.35333,233.67923,8.379,-96.67741,1.84},
        {TEXT("露台夏季喷泉"),TEXT("Riverside Summer Fountain"),TEXT("季节活动 · 亲水广场"),TEXT("Riverside Terrace, Southbank Centre"),TEXT("音乐厅前的戏水区。游戏中的喷流编排是原创的，可随时穿行。现实开放时间随季节和天气变化。"),TEXT("喷泉 水池 喷水 音乐厅 南岸 戏水 Appearing Rooms Fountain Summer"),
            TEXT("Appearing%20Rooms%20Southbank%20Centre"),TEXT("https://www.southbankcentre.co.uk/whats-on/jeppe-heins-appearing-rooms/"),1,265.04646,264.07265,8.381,-160.80251,-8.68914},
        {TEXT("墨西哥冰棒车"),TEXT("Paletas"),TEXT("甜品 · 夏季摊位"),TEXT("The Queen’s Walk by Jubilee Gardens"),TEXT("旋转木马靠河一侧的粉色双轴冰棒车。这里采用 2026 年夏季的布置，实际摊位随季节变化。"),TEXT("Paletas Ice Lollies 水果冰棒 冰棍 甜品 冰糕 粉色 餐车"),
            TEXT("Paletas%20Queens%20Walk%20Southbank%20Centre"),TEXT("https://www.southbankcentre.co.uk/food-and-drink/paletas/"),2,158.82079,122.313,5.133,-72.12525,1.18875},
        {TEXT("马厢鸡尾酒吧"),TEXT("The Thirsty Farrier"),TEXT("酒吧 · 夏季摊位"),TEXT("The Queen’s Walk, South Bank"),TEXT("薄荷绿马厢改装的露天酒吧，旁边有白色围栏和花拱门。游戏采用夏季场景，现实开放情况以官网为准。"),TEXT("Cocktail Gin Thirsty Farrier Garden 马车 餐车 花园酒吧 鸡尾酒"),
            TEXT("The%20Thirsty%20Farrier%20Southbank%20Centre"),TEXT("https://www.southbankcentre.co.uk/food-and-drink/the-thirsty-farrier/"),2,165.57939,139.4292,5.137,-72.60405,-1.19665},
        {TEXT("金禧桥上游电梯"),TEXT("Upstream Jubilee Lift"),TEXT("交通 · 两层电梯"),TEXT("The Queen’s Walk, London Eye side"),TEXT("从伦敦眼一侧按 E 进轿厢，再按 E 往返步道和桥面。通往音乐厅露台的是铁路桥另一侧的三层电梯。"),TEXT("升降机 电梯 上游 轮椅 通道 过桥 Jubilee Footbridge Lift London Eye"),
            TEXT("Golden%20Jubilee%20Bridges%20lift%20London%20Eye%20South%20Bank"),TEXT("https://www.accessable.co.uk/london-south-bank/london-south-bank-streets-public-spaces-and-parks/access-guides/the-queen-s-walk-between-golden-jubilee-bridges-and-waterloo-bridge"),1,190.44989,167.08944,5.131,-65.09639,-2.52949},
        {TEXT("女王步道"),TEXT("The Queen’s Walk"),TEXT("滨河步道 · 南岸"),TEXT("Jubilee Gardens to Golden Jubilee Bridges"),TEXT("沿河栏杆往铁路桥方向，可以看到夏季餐车、桥下市集和音乐厅露台。反向走可到旋转木马和伦敦眼。"),TEXT("Queen Walk Thames Footpath Riverside QueensWalk 河岸步道 泰晤士河 皇后步道 南岸"),
            TEXT("The%20Queens%20Walk%20Jubilee%20Gardens%20South%20Bank%20London"),TEXT("https://southbank.london/see-and-do/queens-walk"),1,165.22955,130.2321,5.139,-19.91713,-1.24039},
        {TEXT("海事用品店旧址"),TEXT("Ocean Leisure · former shop"),TEXT("街景 · 已停业"),TEXT("Northumberland Ave / Victoria Embankment"),TEXT("这家店已在 2023 年停业。游戏保留了 2025 年夏天还能看到的拱形店招、海报和卷帘。"),TEXT("海洋 潜水 航海 海事 游泳 OceanLeisure Chandlery Marine Boating Yeti 海事旧址"),
            TEXT("Ocean%20Leisure%20Northumberland%20Avenue%20London"),TEXT("https://divernet.com/scuba-news/londons-ocean-leisure-store-closes/"),1,-93.51404,312.56979,5.133,-23.8596,4.71033},
        {TEXT("英国礼品盒"),TEXT("Gift Box Britain"),TEXT("纪念品 · 橱窗"),TEXT("23–26 Embankment Place, WC2N 6NN"),TEXT("沿拱廊找带王冠图案的黑色招牌，橱窗里的双层巴士和红色电话亭是纪念品展架。可在店外欣赏。"),TEXT("Gifts Shop British Souvenirs Postcards GiftBoxBritain 纪念品 伴手礼 英国礼品店 礼品盒 双层巴士 电话亭"),
            TEXT("Gift%20Box%20Britain%2023%2026%20Embankment%20Place"),TEXT("https://www.allinlondon.co.uk/directory/gift-shops/237681-gift-box-britain"),2,-137.6889,344.52146,5.133,-117.38235,3.05929},
        {TEXT("AP 便利店"),TEXT("A P Food Express"),TEXT("便利店 · 橱窗"),TEXT("21–22 Embankment Place, WC2N 6NN"),TEXT("铁路桥下的两间拱窗，蓝色大字和红色小字是这家店的标志。店外能看到饮料柜、零食架和成排的旅行箱。"),TEXT("AP Food Express APFoodExpress Snacks Grocery 便利店 杂货铺 零食 饮料"),
            TEXT("A%20P%20Food%20Express%2021%2022%20Embankment%20Place"),TEXT("https://ratings.food.gov.uk/business/414754"),2,-135.39328,350.04322,5.133,-98.17094,7.36218},
        {TEXT("赛百味 · 堤岸广场"),TEXT("Subway · Embankment Place"),TEXT("三明治 · 橱窗"),TEXT("19–20 Embankment Place, London"),TEXT("门面横跨拱廊北端的两个开间。绿色弧形招牌下能看到临窗座位和三明治柜台。店外可查看，营业信息见门店网页。"),TEXT("Subway Sandwiches EmbankmentPlace 赛百味 堤岸广场 堤岸坊 三明治"),
            TEXT("Subway%2019%2020%20Embankment%20Place"),TEXT("https://restaurants.subway.com/united-kingdom/en/london/19-20-embankment-place"),2,-132.89247,353.62741,5.133,-29.44262,2.95531},
        {TEXT("金禧桥北岸电梯"),TEXT("Embankment Jubilee Lift"),TEXT("交通 · 北岸电梯"),TEXT("Victoria Embankment / Northumberland Avenue"),TEXT("靠近楼梯上端的玻璃电梯。地面按 E 进入，再按 E 前往桥面。走楼梯也可到达同一地点。"),TEXT("EmbankmentLift 北岸升降机 金禧北岸 过街天桥 北岸楼梯 金禧北梯"),
            TEXT("Golden%20Jubilee%20Bridges%20Northumberland%20Ave%20Embankment%20London"),TEXT("https://www.accessable.co.uk/london-south-bank/london-south-bank-streets-public-spaces-and-parks/access-guides/the-queen-s-walk-between-westminster-bridge-and-golden-jubilee-bridges"),1,-110.57792,310.98049,5.134,114.90361,-2.55939},
        {TEXT("堤岸街桥下通道"),TEXT("Embankment Place"),TEXT("街景 · 铁路桥下"),TEXT("Embankment Place, London WC2N"),TEXT("石质门楣上刻有街名。沿左侧人行道往里走，依次能看到纪念品橱窗、食品店和三明治店。这里可沿街参观。"),TEXT("EmbankmentArch 站前通道 桥洞 石门 门廊 堤岸广场 查令十字 Charing Cross Shops"),
            TEXT("Embankment%20Place%20London%20WC2N"),TEXT("https://historicengland.org.uk/listing/the-list/list-entry/1496366"),1,-146.81332,325.661,5.134,51.73283,18.05073},
        {TEXT("亨格福德铁路桥"),TEXT("Hungerford Railway Bridge"),TEXT("建筑 · 桥面观景"),TEXT("Golden Jubilee Bridges / Charing Cross"),TEXT("站在靠伦敦眼一侧的金禧人行桥上，可以近看铁路桥的红砖墩、石拱和铆接钢梁。转身能看到泰晤士河。"),TEXT("HungerfordPier 铁路桥 红砖墩 金禧桥 亨格福德 铁轨 火车 拱券"),
            TEXT("Hungerford%20Bridge%20London"),TEXT("https://historicengland.org.uk/images-books/photos/item/EHC01/314/45/23"),1,-71.32271,289.07122,11.847,40.18249,3.78701},
        {TEXT("巴泽尔杰特纪念碑"),TEXT("Sir Joseph Bazalgette Memorial"),TEXT("纪念碑 · 维多利亚堤岸"),TEXT("Victoria Embankment, SW1"),TEXT("白色石雕中间的青铜半身像纪念主持伦敦主要排水工程和堤岸建设的工程师。碑面朝向步道，背后就是河面。"),TEXT("Bazalgette 铜像 堤墙 下水道 排水 工程师 巴扎尔杰特 Victoria Quay"),
            TEXT("Sir%20Joseph%20Bazalgette%20Memorial%20London"),TEXT("https://historicengland.org.uk/listing/the-list/list-entry/1357347"),1,-81.44071,277.00929,5.135,111.1427,0.48596}
    };
    inline constexpr int32 First=32;
    inline constexpr int32 GalleryCount=First+UE_ARRAY_COUNT(Landings);
    static_assert(ThamesPlan::Count+20==First);
    inline int32 Total(int32 Shops)
    {
        return Shops==20?GalleryCount:ThamesPlan::Count+Shops;
    }
    inline const FEntry* Find(int32 Index)
    {
        return Index>=First&&Index<GalleryCount?Landings+(Index-First):nullptr;
    }
}
