# # 幸运数=1
# # # print(幸运数)
# # 幸运数=2
# # print(幸运数)
#
# #
# # x=1
# # y=2
# # x,y=y,x
# # print(x,y)
#
# 转移符与字符串
# # print('"l""et"‘s go')  引号重要的是成双成对
#print('"xxx,"\n"let\'s go"') # 使用\+引号可避免单引号导致的错乱
#
# #print("D:\three\two\one\now")  意外错误使用转义符
# print("D:\\three\\two\\one\\now")  \前加\,使之无效化
#print(r"D:\three\two\one\now")  字符串前加r表示原始字符串，转义字符均不再生效
# x= '''
#    豫章故郡，洪都新府。星分翼轸(zhěn)，地接衡庐。襟三江而带五湖，控蛮荆而引瓯（ōu）越。物华天宝，龙光射牛斗之墟；人杰地灵，徐孺下陈蕃(fān)之榻。雄州雾列，俊采星驰，台隍(huáng)枕夷夏之交，宾主尽东南之美。都督阎公之雅望，棨(qǐ )戟遥临；宇文新州之懿(yì)范，襜(chān )帷(wéi)暂驻。十旬休假，胜友如云；千里逢迎，高朋满座。腾蛟起凤，孟学士之词宗；紫电清霜，王将军之武库。家君作宰，路出名区；童子何知，躬逢胜饯。
# 　　时维九月，序属三秋。潦（lǎo）水尽而寒潭清，烟光凝而暮山紫。俨(yǎn)骖騑(cān fēi)于上路，访风景于崇阿(ē)。临帝子之长洲，得天人之旧馆。层峦耸翠，上出重霄；飞阁流（一作 翔）丹，下临无地。鹤汀（tīng）凫(fú )渚（zhǔ），穷岛屿之萦(yíng)回；桂殿兰宫，即（一作 列）冈峦之体势。
# 　　披绣闼（tà），俯雕甍(méng )。山原旷其盈视，川泽纡(yū)其骇瞩。闾(lǘ)阎(yán) 扑地，钟鸣鼎食之家；舸（gě)舰弥津，青雀黄龙之舳（zhú）。云销雨霁(jì)，彩彻区明（或作 虹销雨霁，彩彻云衢 qú）。落霞与孤鹜(wù)齐飞，秋水共长天一色。渔舟唱晚，响穷彭蠡（l ǐ）之滨；雁阵惊寒，声断衡阳之浦。
# 　　遥襟甫畅，逸兴遄(chuán)飞。爽籁发而清风生，纤歌凝而白云遏(è)。睢(suī)园绿竹，气凌彭泽之樽；邺(yè)水朱华，光照临川之笔。四美具，二难并。穷睇眄(dì miǎn)于中天，极娱游于暇日。天高地迥(jiǒng)，觉宇宙之无穷；兴尽悲来，识盈虚之有数。望长安于日下，目吴会（kuài）于云间。地势极而南溟(míng)深，天柱高而北辰远。关山难越，谁悲失路之人；萍水相逢，尽是他乡之客。怀帝阍(hūn)而不见，奉宣室以何年。
# 　　嗟(jiē)乎！时运不齐，命途多舛(chuǎn)；冯唐易老，李广难封。屈贾谊（yì）于长沙，非无圣主；窜梁鸿于海曲，岂乏明时？所赖君子见机，达人知命。老当益壮，宁移白首之心？穷且益坚，不坠青云之志。酌贪泉而觉爽，处涸辙（hé zhé）以犹欢。北海虽赊（shē），扶摇可接；东隅(yú)已逝，桑榆非晚。孟尝高洁，空余报国之情；阮籍猖狂，岂效穷途之哭！
# 　　勃，三尺微命，一介书生。无路请缨，等终军之弱冠（guàn）；有怀投笔，慕宗悫（què）之长风。舍簪（zān）笏（hù）于百龄，奉晨昏于万里。非谢家之宝树，接孟氏之芳邻。他日趋庭，叨(tāo)陪鲤对；今兹捧袂(mèi)，喜托龙门。杨意不逢，抚凌云而自惜；钟期既遇，奏流水以何惭？
# 　　呜呼！胜地不常，盛筵(yán)难再；兰亭已矣，梓(zǐ) 泽丘墟。临别赠言，幸承恩于伟饯；登高作赋，是所望于群公。敢竭鄙怀，恭疏短引；一言均赋，四韵俱成。请洒潘江，各倾陆海云尔。'''
# print(x)     '''和"""均构成三引号，可直接用于长字符串，注意成双成对
import random
from ctypes import HRESULT


#字符串和数字的区别
#print(1111+1122)
# x='1111'+'1122'
# print(x,type(x))
# x='1122'+'1111'
# print(x,type(x))  二者不同，且字符串加法的顺序影响结果
# print("nothing is new!\n"*100)  字符串的乘法即字符串的重复

# 比较符  输出为布尔型
# x=-5
# y=-3
# z=-3
# print(x<y)  #小于
# print(x>y)  #大于
# print(x==y)   #等于
# print(x!=y)    #不等于
# print(x>=y)     #大于等于
# print(x<=y)     #小于等于
# print(z is y)   #两对象id是否相等
# print(x is not y)   #两对象id不相等


#if判断语法
# x=input("请输入：")
# x=int(x)
# if x>0:
#     print('+')
# else:
#     if x==0:
#         print('0')
#     elif x<0:
#         print('-')
# print('武运昌隆')

#while循环语法
# x=input("请输入循环次数:")
# x=int(x)
# while x > 0:
#         print('no back')
#         x -= 1          #有限次数循环
##假设循环两次，x-=1的位置不同导致循环的对象不同 break语法使用  随机数
# x=2
# while x>0:
#     y=input("put in something:")
#     guess=int(y)
#     import random
#     z=random.randint(2,3)  #此处保证随机数在2到3之间
#     if guess==z:
#         print("you win")
#         break  #break可跳出  一层  循环，在该语境下跳出循环
#     #break 此处会破坏else与if的缩进一致
#     else:
#         if guess<z:
#             print("small")
#         else:
#             print("big")
#     x-=1  #在这个位置，<z>z=z均只有两次
            # x-=1   #在这个位置下，<=z情况的次数将可以无限循环
         # x-=1    #在这个位置下，<z和>z均只能进行两次，=z可以循环无数次


#随机数及其复现
# y=5
# while y > 0:
#     x=random.randint(1,10)
#     print(x)
#     y-=1
#     state=random.getstate()
#     random.setstate(state)
#     z=random.randint(1,10)
#     print(z)

# import random
#
# # ========== 第一步：生成随机数并保存状态 ==========
# generated_states = []  # 保存每次生成后的状态
# generated_x = []  # 保存生成的x（可选，用于验证）
# generated_z = []  # 保存生成的z（可选，用于验证）
#
# y = 5
# while y > 0:
#     # 保存“生成x前”的状态（这样重现时能从相同状态开始）
#     state_before_x = random.getstate()
#     x = random.randint(1, 10)
#     print(f"生成阶段 x: {x}")
#     generated_x.append(x)
#
#     # 保存“生成z前”的状态（可选，根据需求）
#     state_before_z = random.getstate()
#
#     z = random.randint(1, 10)
#     print(f"生成阶段 z: {z}")
#     generated_z.append(z)
#
#     # 保存“生成z后”的状态（用于下一次循环的起点）
#     generated_states.append(state_before_x)  # 选state_before_x或state_before_z，根据需求
#
#     y -= 1
#
# # ========== 第二步：重现随机数 ==========
# print("\n===== 重现阶段 =====")
# y = 5
# index = 0  # 用于从generated_states中取状态
# while y > 0:
#     # 恢复“生成x前”的状态
#     random.setstate(generated_states[index])
#
#     x = random.randint(1, 10)
#     print(f"重现阶段 x: {x}")  # 应该和generated_x[index]一致
#
#     z = random.randint(1, 10)
#     print(f"重现阶段 z: {z}")  # 应该和generated_z[index]一致
#
#     index += 1
#     y -= 1

##引入数学库的语法，精确计算浮点数
# print(0.3==0.2+0.1)  #运算false
# print(0.1*0.2)   #运算结果不精准
# import decimal
# x=decimal.Decimal('0.1')
# y=decimal.Decimal('0.2')  #使用decimal.Decimal('x')函数，即可实现准确的浮点数运算
# print(x+y)  #结果为精确的0.3
# print(x*y)  #结果为精准的0.02

#求虚数的虚部实部
# x=1+2j
# print(x.real)
# print(x.imag)
# print(-3//2)  #答案应为-1.5，但向下取整
# print(divmod(10,2))  ##使用divmod函数能对两个数相除取整取余

# x=5
# x=-x
# print(x)  #-x为x的相反数

#类  对象是类的实例化
#对象=属性+方法
#方法实际上是函数
# class Xxxxx   默认类的首字母大写

# #面向对象的特征：封存
# list1=[2,3,5,1]
# list1.sort()
# print(list1)
# #面向对象的特征：继承
# class Mylist(list):  #此处Mylist继承了list的方法，使得出现了列表
#     pass
# list2=Mylist()
# list2.append(1)
# list2.append(2)
# list2.append(3)
# print(list2)  #list2是列表

#面向对象的特征：多态
#不同对象对同一方法响应不同的行动
# class A:
#     def fun(self):
#         print('A')
# class B:
#     def fun(self):
#         print('B')
# a=A()
# b=B()
# print(a.fun())
# print(b.fun())

#self
# class Ball:
#     def setName(self,name):
#         self.name=name
#     def kick(self):
#         print('%s' % self.name)
# a=Ball()
# a.setName('A')
# b=Ball()
# b.setName('B')
# c=Ball()
# c.setName('C')
# a.kick()
# b.kick()
# c.kick()  #注意到此处，()内未加入变量，但.前方的变量进入了括号中
#
# class Ball2:
#     def __init__(self,name):
#         self.name=name
#     def kick(self):
#         print('%s' % self.name)
# b=Ball2('B')
# b.kick()

# def jiecheng(num):
#     n=num
#     for i in range(1,n):
#         n *=i
#     return n
# x=int(input())
# y=jiecheng(x)
# print(y)   ##迭代

# def jiecheng(n):
#     if n==1:
#         return 1
#     else:
#         return n * jiecheng(n-1)  #递归的关键结构
# num=int(input())
# result=jiecheng(num)
# print(result)   ##递归

#斐波那契数列
#迭代
# def x(n):
#     n1=1
#     n2=1
#     n3=1  #定义n1n2n3
#     if n==1:
#         return n1
#     elif n==2:
#         return n2  #两种特殊情况单独列出
#     while (n-2)>0:  #循环条件设置
#         n3=n1+n2
#         n1=n2
#         n2=n3    #原理是求和后再替换
#         n-=1
#     return n3
# num=int(input())
# result = x(num)
# print(result)

#递归
# def x(n):
#     if n == 1 or n == 2:
#         return 1
#     else:
#         return x(n-1) + x(n-2)
# num=int(input())
# result=x(num)
# print(result)
##虽然递归更简单，不涉及动态地替换，但是因为任意数都需要回到1+1的问题上，导致效率降低
#以40为例，迭代能迅速算出，但后者需要很久