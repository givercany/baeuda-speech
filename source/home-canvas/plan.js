/* 이 프로그램이 지키는 믿음 여섯 (서원, 2026-12-30). 기능을 더하거나 고칠 때 먼저 봅니다. 자세히: 프로젝트 문서 '배우다스피치-핵심철학'
   1 사람은 변화할 수 있다 → scale, ending / 2 모든 사람에게는 자기만의 이야기가 있다 → story / 3 실수할 수 있는 환경에서 새로운 시도가 가능해진다 → again
   4 좋은 소통은 자신과 상대방을 함께 존중한다 → both / 5 말하기를 배우며 자신을 더 깊이 이해한다 → learned / 6 배운 것은 실제 삶에서 쓸 수 있어야 한다 → TODAY, MISSION */
/* 내 고민 풀기 · practice.js 안에 들어갑니다 (build_home.py 가 넣어 줍니다)
   순서: 고민 고르기 → 몸·마음·말 가운데 먼저 막히는 곳 → 지금 어려운 정도 → 1분 훈련 → 다시 재기
         나아졌으면 7일 계획, 그대로면 푸는 곳을 바꿔서 다시. 7일째에 또 재고, 그대로면 순서를 바꿔 새 7일을 짭니다.
   답과 계획은 이 기기에만 저장합니다. 계획 주소(?p=)에는 고민 번호와 숫자만 들어갑니다. */
var CARES = [
  /* 번호, 고민, 연습할 상황, [몸 훈련, 마음 훈련, 말 훈련], (따로 쓰는 문장, 그 순서) */
  ['w1', '목소리가 떨려요', 'w2', ['br', 'gi', 'od']], ['w2', '말하다 머리가 하얘져요', 'w4', ['ft', 'er', 'ke']], ['w3', '말이 길어지고 정리가 안 돼요', 'w3', ['br', 'gi', 'od']], ['w4', '갑자기 물으면 횡설수설해요', 'w1', ['sh', 'na', 'ti']],
  ['t1', '할 말이 없어서 대화가 끊겨요', 't8', ['sh', 'na', 'od']], ['t2', '거절을 못 해요', 't4', ['ft', 'na', 'od']], ['t3', '서운한 말을 꺼내면 싸움이 돼요', 't3', ['br', 'na', 'ps']], ['t4', '말하고 나서 자꾸 후회해요', 't5', ['br', 'do', 'od'], ['나는 오늘 할 말을 했다.', '오늘 대화는 여기까지.', '괜찮아. 다시 하면 돼.'], ['한 일', '여기까지', '나에게 한마디']],
  ['k1', '발표할 때 목소리가 작아져요', 'k8', ['vo', 'na', 'od']], ['k2', '손을 못 들고 질문을 못 해요', 'k4', ['ft', 'na', 'od']], ['k3', '틀릴까 봐 말을 안 해요', 'k1', ['br', 'er', 'od']], ['k4', '친구에게 싫다는 말을 못 해요', 'k5', ['ft', 'na', 'od']],
  ['i1', '첫 질문부터 목소리가 떨려요', 'i2', ['br', 'gi', 'od']], ['i2', '외운 답이 다 날아가요', 'i1', ['sh', 'er', 'ke']], ['i3', '모르는 질문이 무서워요', 'i5', ['br', 'na', 'ti']], ['i4', '답이 길어지고 횡설수설해요', 'i4', ['sh', 'gi', 'ps']]
];
/* 6일째, 진짜 사람에게 한 번 써 보기 */
var MISSION = {
  w1: '오늘 전화 한 통이나 아침 인사에서, 길게 내쉰 다음 첫 문장을 말해 보세요.',
  w2: '가까운 사람에게 오늘 있었던 일을 말하다가 일부러 멈춰 보세요. "잠시만요"라고 한 다음 이어 가면 됩니다.',
  w3: '오늘 누가 무엇을 물으면, 답을 한 문장으로 먼저 말하고 멈춰 보세요.',
  w4: '오늘 질문을 하나 받으면 "잠시만요, 정리해서 말씀드릴게요"를 먼저 써 보세요.',
  t1: '오늘 대화가 조용해지면, 상대가 아까 한 말 하나로 돌아가 보세요.',
  t2: '오늘 작은 부탁을 받으면 고마움을 먼저 말하고, "이번에는 어려워"를 끝까지 말해 보세요.',
  t3: '가까운 사람에게 작은 일 하나를 "나는"으로 시작해서 말해 보세요.',
  t4: '오늘 대화가 끝나고 같은 장면이 떠오르면, "오늘 대화는 여기까지"라고 소리 내어 말해 보세요.',
  k1: '거실 끝과 끝에 서서 아이와 한 문장씩 주고받아 보세요.',
  k2: '저녁 먹을 때 아이가 손을 들고 질문을 하나 하게 해 주세요. 부모님은 "좋은 질문이야"부터 말해 주세요.',
  k3: '부모님이 먼저 일부러 틀리고 "다시 말할게"라고 해 보세요. 그다음이 아이 차례입니다.',
  k4: '부모님이 친구 역할을 하고, 아이가 "나는 안 할래"를 세 번 말하게 해 주세요. 역할을 바꿔서도 해 보세요.',
  i1: '가족이나 친구에게 면접관이 되어 달라고 부탁하고, 문을 열고 들어오는 것부터 첫 문장까지 해 보세요.',
  i2: '친구에게 내 장점 이야기를 종이 없이 들려주세요. 순서 이름 세 개만 떠올리면 됩니다.',
  i3: '친구에게 내가 모를 만한 질문을 하나 부탁하고, "정확히는 알지 못합니다"로 시작해 대답해 보세요.',
  i4: '친구에게 지원한 까닭을 세 문장으로만 말하고, 무엇이 기억에 남는지 물어보세요.'
};
/* 첫날부터 실제 삶에서 써 본다. 없으면 상황의 '오늘 써 볼 것'을 쓴다 */
var TODAY = { t4: '오늘 한 말 가운데 잘한 말 하나를 떠올리고, "나는 오늘 말을 꺼냈다"라고 말해 보세요.', k1: '오늘 인사할 때 아이와 함께 두 걸음 멀리까지 들리게 말해 보세요.', k4: '오늘 아이가 싫다고 말하면, 까닭을 묻기 전에 "말해 줘서 고마워"라고 먼저 해 주세요.' };
/* 하루 끝에 나에 대해 알게 된 것 */
var KNOW = {
  몸: ['숨을 내쉬면 말이 조금 편해진다', '어깨나 목에 먼저 힘이 들어간다', '천천히 말해도 괜찮다', '몸을 움직이면 목소리도 달라진다'], 마음: ['감정을 말하면 조금 가벼워진다', '틀려도 이어 갈 수 있다', '나는 남의 눈을 많이 신경 쓴다', '나는 잘하고 싶은 마음이 크다'],
  말: ['순서가 있으면 말하기 쉽다', '첫마디만 나오면 이어진다', '짧게 말해도 뜻이 전해진다', '나는 말을 길게 하는 편이다'], 실전: ['생각보다 말이 잘 나왔다', '질문을 들으면 마음이 급해진다', '내 이야기를 할 때 더 편하다']
};
var KNOWK = {
  몸: ['숨을 내쉬면 말이 편해진다', '몸에 먼저 힘이 들어간다', '기다려 주면 말을 꺼낸다', '서서 말하면 목소리가 커진다'], 마음: ['감정을 말하면 가벼워진다', '틀려도 이어 갈 수 있다', '다른 사람의 눈을 신경 쓴다', '잘하고 싶은 마음이 크다'],
  말: ['순서가 있으면 말하기 쉽다', '첫마디만 나오면 이어진다', '자기 이야기를 할 때 잘 말한다', '생각할 시간이 필요하다'], 실전: ['생각보다 말을 잘한다', '질문을 들으면 마음이 급해진다', '좋아하는 이야기에서 말이 많아진다']
};
var AT = ['몸', '마음', '말'];
var ASK2 = [['몸이 먼저 굳어요', '숨이 차거나 어깨, 목, 손에 힘이 들어갑니다'], ['걱정이 먼저 들어요', '실수할까 봐, 이상하게 볼까 봐 신경이 쓰입니다'], ['할 말이 안 떠올라요', '첫마디를 못 찾거나 말의 순서가 엉킵니다']];
var ASK2K = [['몸이 먼저 굳어요', '숨을 참거나 고개를 숙이고 몸을 움츠립니다'], ['걱정부터 해요', '"틀리면 어떡해", "못 하겠어"라고 말합니다'], ['무슨 말을 할지 몰라 해요', '"몰라"라고 하거나 가만히 있습니다']];
var FIRST = [['몸이 먼저 굳는', '숨이 얕아지고 힘이 들어가면 소리를 밀어 줄 숨이 모자랍니다. 그래서 몸부터 풉니다.'], ['걱정이 먼저 오는', '걱정에 신경이 쏠리면 할 말을 떠올릴 힘이 줄어듭니다. 그래서 마음부터 가볍게 합니다.'], ['첫마디가 먼저 막히는', '순서가 없으면 문장을 찾느라 말이 늦어집니다. 그래서 말할 순서부터 정합니다.']];
/* 수업에서는 어떻게 하는지 (홈페이지 '수업 방식'에 있는 내용만 씁니다) */
var LESSON = ['호흡과 움직임으로 몸의 긴장을 풀고, 목소리를 멀리 보내는 연습을 함께 합니다.', '비난과 공격이 없는 자리에서 눈을 맞추고 말을 주고받습니다. 떨려도 끝까지 말해 봅니다.', '내 실제 발표, 대화, 면접 내용으로 순서를 정하고 그 자리에서 소리 내어 말합니다.'];
var SAID = {
  w: ['즉석으로 말할 때 실수할까 봐 긴장되고 머리가 하얘졌는데 이제는 두려움이 많이 사라졌어요.', '최** 님 · 단체 클래스 5주'], t: ['사람들과 대화하는 게 어려워서 문의했는데, 수업을 마치고 제게 가장 큰 변화는 제가 행복해졌다는 거예요.', '김** 님 · 소통 수업'],
  k: ['몸을 사용하여 발성하는 커리큘럼으로 진행해 주셨고, 아이가 몸으로 그걸 느끼고 배우더라고요.', '학부모 · 숨고 리뷰'], i: ['면접에 두려움이 가득했던 지난 과거에서 지금은 면접이 두근대고 설레게 만들어 주셔서 너무 감사드립니다.', '기업 면접 최종 합격 · 숨고 리뷰']
};
/* 수강료를 바꾸면 여기도 바꿉니다 */
var FIT = { w: '', t: '여럿과 함께 연습하고 싶다면 단체 클래스 5주(50만 원)도 있습니다.', k: '', i: '면접 날짜가 정해졌다면 1:1 레슨 4시간(38만 원)부터 맞춰 드립니다.' };
/* 1분 훈련. 순서: ['b', 숨 횟수], ['d', 할 일, 초, 도움말], ['s', 말할 문장, 도움말], ['n', 순서 번호] 문장 대신 순서 이름만 보고 말하기
   {a}{b}{c} 자리에는 고른 고민의 문장이 들어갑니다 */
/* 훈련 이름은 배우다 앱의 핵심 훈련과 같게 씁니다. 도움말의 출처 (녹취 원음과는 아직 맞춰 보지 않음)
   수업 기록 · 어깨를 올렸다가 천천히 끌어내려요 / 천천히 숨을 내쉬어 봅시다 / 상대방이 알아들을 수 있게 / 틀려도 괜찮아, 다시 하면 돼 / 끝까지 듣고 끝까지 말한다 / 끝까지 밀어붙여야 돼요 / 모르면 꼭 확인하겠습니다 / 상대방에게 이야기하듯 / 답을 먼저, 이유는 그다음
   서원 이론 · 기버(주는 사람), 감정은 신호등, 공간 확보 / 서원 책 · 상대가 이해할 틈을 줘요, 거절해도 관계는 지켜요, 쏟아 내지 말고 순서대로, 부탁은 하나 선택은 상대에게, 핵심은 하나 이유도 하나 */
var TR = {
  br: ['4초 들숨, 6초 날숨', [['b', 2], ['s', '{a}', '새로 숨을 채우고 천천히 말하세요'], ['b', 1], ['s', '{a} {b}', '이번에는 두 문장을 이어서 말하세요']]],
  sh: ['어깨 들었다 놓기', [['d', '어깨를 위로<br>올리세요', 4, '코로 숨을 들이쉬며 올립니다', 'up'], ['d', '천천히<br>끌어내리세요', 5, '숨을 내쉬며 내립니다', 'down'], ['d', '한 번 더<br>위로 올리세요', 4, '어디에 힘이 들어가는지 느껴 보세요', 'up'], ['d', '천천히<br>끌어내리세요', 5, '팔까지 무거워지게 둡니다', 'down'], ['s', '{a}', '어깨를 내린 채로 말하세요'], ['s', '{a} {b}', '두 문장을 이어서 말하세요']]],
  ft: ['발바닥 느끼기', [['d', '일어나서 두 발을<br>어깨너비로 벌리세요', 5, '내 자리가 넓으면 마음도 넓어집니다', 'stand'], ['d', '발바닥으로 바닥을<br>꾹 누르세요', 5, '앉아 있다면 두 발을 바닥에 붙이고 누르세요', 'press'], ['d', '천천히<br>숨을 내쉬세요', 6, '발바닥은 그대로 닿아 있습니다', 'out'], ['s', '{a}', '발바닥의 느낌 그대로 한 문장만 말하세요'], ['s', '{a} {b}', '두 문장을 이어서 말하세요']]],
  vo: ['상대까지 전하기', [['s', '{a}', '바로 앞사람에게 말하세요'], ['s', '{a}', '건너편 사람에게 공을 던지듯 말하세요'], ['s', '{a}', '맨 뒤 친구가 알아들을 수 있게 멀리 보내세요. 소리치지 않습니다'], ['s', '{a} {b}', '맨 뒤까지, 말끝까지 밀어붙이세요']]],
  er: ['실수 뒤 다음 문장', [['s', '어… {again}', '일부러 틀려 봅니다. 틀려도 괜찮습니다. 다시 하면 됩니다'], ['s', '{again} {a}', '틀린 다음 바로 이어서 말하세요'], ['s', '{a} {again} {b}', '가운데에서 막혀도 이렇게 이어 가면 됩니다']]],
  na: ['내 감정 먼저 알아주기', [['s', '{feel}', '감정은 신호등입니다. 지금 켜진 불을 그대로 말하세요'], ['d', '그 느낌이 있는 곳에<br>손을 얹으세요', 6, '가슴, 배, 어깨 어디든 괜찮습니다', 'heart'], ['s', '{still}', '없애려 하지 말고 알아주기만 하세요'], ['s', '{a}', '손을 내리고 실제로 할 말을 하세요'], ['s', '{a} {b}', '두 문장을 이어서 말하세요']]],
  gi: ['주는 사람으로 말하기', [['d', '내 말을 들을<br>한 사람을 떠올리세요', 6, '그 사람에게 줄 수 있는 것 하나를 생각합니다', 'think'], ['s', '나는 이것 하나를 주러 왔다.', '평가받는 사람에서 주는 사람으로 자리를 바꿉니다'], ['s', '{a}', '떠올린 그 사람에게 이야기하듯 하세요'], ['s', '{a} {b}', '두 문장을 이어서 말하세요']]],
  do: ['한 일만 말하기', [['s', '나는 오늘 말을 꺼냈다.', '잘했는지 못했는지는 빼고, 한 일만 말하세요'], ['d', '어깨를 내리고<br>천천히 숨을 내쉬세요', 6, '대화는 끝났습니다', 'down'], ['s', '오늘 대화는 여기까지.', '같은 장면이 떠오를 때마다 이 말로 멈춥니다'], ['s', '괜찮아. 다시 하면 돼.', '나에게 말해 주세요']]],
  od: ['순서대로 말하기', [['s', '{a}', '첫째, {1}'], ['s', '{b}', '둘째, {2}'], ['s', '{c}', '셋째, {3}'], ['s', '{a} {b} {c}', '{line}']]],
  ti: ['끝까지 듣고 하나만 말하기', [['s', '{wait}', '질문을 끝까지 듣고 이 말부터 하세요'], ['d', '하나를 세며<br>쉬세요', 3, '쉬는 동안 할 말을 하나만 고릅니다', 'rest'], ['s', '{wait} {a}', '답을 먼저 말하세요'], ['s', '{a} {b}', '이유는 그다음입니다']]],
  ps: ['한 박자 쉬기', [['s', '{a}', '말끝까지 밀어붙이세요'], ['d', '하나를 세며<br>쉬세요', 2, '상대가 이해할 틈을 줍니다', 'rest'], ['s', '{b}', '서두르지 말고 말하세요'], ['d', '하나를 세며<br>쉬세요', 2, '문장이 끝날 때마다 쉽니다', 'rest'], ['s', '{c}', '여기서 끝냅니다. 더 붙이지 않습니다'], ['s', '{a} {b} {c}', '{line}']]],
  ke: ['문장 대신 순서만 들고 가기', [['s', '{a}', '이 문장의 자리는 "{1}"입니다'], ['s', '{b}', '이 문장의 자리는 "{2}"입니다'], ['s', '{c}', '이 문장의 자리는 "{3}"입니다'], ['n', 0], ['n', 1], ['n', 2]]]
};
/* 셋을 이어 말할 때 기억할 한 줄 */
var LINE = { w3: '답을 먼저, 이유는 그다음입니다', t2: '거절해도 관계는 지켜집니다. 셋을 이어서 말하세요', t3: '쏟아 내지 말고, 하나씩 쉬며 이어서 말하세요', k2: '부탁은 하나, 고르는 것은 상대에게 맡깁니다', i4: '핵심은 하나, 이유도 하나입니다' };
var WORDS = {
  w: { again: '다시 말씀드리겠습니다.', wait: '잠시만요, 정리해서 말씀드릴게요.', feel: '나는 지금 조금 떨린다.', still: '떨려도 첫 문장은 말할 수 있다.' }, t: { again: '아, 다시 말할게.', wait: '잠깐만, 생각하고 말할게.', feel: '나는 지금 조금 불편하다.', still: '불편해도 내 마음은 말할 수 있다.' },
  k: { again: '다시 말할게요.', wait: '잠깐 생각하고 말할게요.', feel: '나는 지금 조금 떨려.', still: '떨려도 말할 수 있어.' }, i: { again: '다시 말씀드리겠습니다.', wait: '잠시 생각을 정리하겠습니다.', feel: '나는 지금 조금 떨린다.', still: '떨려도 첫 문장은 말할 수 있다.' }
};
/* 고민마다 다른 마음의 이름, 그 고민에만 쓰는 훈련 */
var FEELS = {
  w4: ['나는 지금 조금 당황했다.', '당황해도 하나는 말할 수 있다.'], t1: ['나는 지금 조금 어색하다.', '어색해도 한마디는 할 수 있다.'], t2: ['나는 지금 거절하기가 미안하다.', '미안해도 내 사정은 말할 수 있다.'], t3: ['나는 지금 조금 서운하다.', '서운해도 탓하지 않고 말할 수 있다.'],
  k2: ['나는 지금 조금 부끄러워.', '부끄러워도 물어볼 수 있어.'], k4: ['나는 지금 마음이 불편해.', '불편하면 싫다고 말해도 돼.'], i3: ['나는 지금 조금 당황했다.', '모르는 것은 모른다고 말할 수 있다.']
};
TR.tii3 = [TR.ti[0], TR.ti[1].slice(0, 3).concat([['s', '{a} {c}', '모르면 꼭 확인하겠다고 말합니다']])];
TR.erw2 = ['실수 뒤 다음 문장', [['s', '어… 다음이 뭐였더라.', '일부러 멈춰 봅니다. 멈춰도 괜찮습니다. 다시 하면 됩니다'], ['s', '{a}', '멈춘 다음 바로 이 말을 하세요'], ['s', '어… {a} {b}', '멈추고, 말하고, 이어 가면 됩니다']]];
/* 몸으로 하는 일은 3D 인물이 먼저 보여 준다 */
var POSE = {
  up: function (e) { return { sh: Math.min(1.25, e * 2), mood: 'worry', hl: 'side', hr: 'side' }; }, down: function (e) { return { sh: Math.max(-.25, 1.2 - e * .45), puff: Math.max(-.4, .5 - e * .3), mood: e > 2.5 ? 'happy' : 'flat', hl: 'side', hr: 'side' }; },
  stand: function (e) { return { ft: e < .8 ? 0 : .075, hl: 'side', hr: 'side', mood: 'flat', bend: 0 }; }, press: function (e) { return { ft: .075, sq: .28 + .16 * Math.sin(e * 3), hl: 'low', hr: 'low', mood: 'flat' }; },
  out: function (e) { return { ft: .075, sq: .1, hl: 'belly', hr: 'belly', puff: Math.max(-.6, .8 - e * .28), sh: -.1, mood: 'shy', eye: .25 }; }, heart: function () { return { hl: 'belly', hr: 'heart', mood: 'shy', hp: .12 }; },
  think: function () { return { hr: 'chin', hl: 'fold', hp: -.1, hz: .1, b: 'heart', mood: 'shy' }; }, rest: function () { return { hl: 'clasp', hr: 'clasp', mood: 'flat', hp: .03, b: 'wait' }; }
};
function solo(k) { return { f: function (e) { return [Object.assign({ x: 0, z: 0, yaw: .18 }, POSE[k](e))]; }, w: .7, names: ['나'], still: 2 }; }
/* 계획 {w 고민, o 순서, s 처음 어려움, l 지금 어려움, n 마친 날, d 마친 날짜, r 몇 번째 7일} */
var PL = load('baeuda-plan');
function care(id) { return CARES.filter(function (c) { return c[0] === id; })[0]; }
function okPlan(p) { return !!(p && care(p.w) && p.o && p.o.slice().sort().join('') === '012' && p.s >= 1 && p.s <= 5 && p.l >= 1 && p.l <= 5 && p.n >= 0 && p.n <= 7); }
var OLD = load('baeuda-plans');
function keepPlan() { save('baeuda-plan', PL); OLD[PL.w] = PL; save('baeuda-plans', OLD); }
function kid() { return PL.w[0] === 'k'; }
function today() { var n = new Date(); return n.getFullYear() + '-' + (n.getMonth() + 1) + '-' + n.getDate(); }
function lines() { var c = care(PL.w), t = TALK.T.filter(function (z) { return z[0] === c[2]; })[0]; var m = PL.me && !c[4] && MINE[t[0]] || []; return { say: c[4] || [t[7], t[8], t[9]].map(function (z, i) { return m[i] ? esc(m[i]) : z; }), part: c[5] || TALK.P[t[1]], t: t, me: !!m.join('') }; }
function fill(s) { var L = lines(), W = WORDS[PL.w[0]]; if (s === '{line}') return LINE[PL.w] || '셋을 이어서 말하세요'; var F = FEELS[PL.w]; return s.replace(/\{(\w+)\}/g, function (m, k) { return F && k === 'feel' ? F[0] : F && k === 'still' ? F[1] : k in W ? W[k] : /[abc]/.test(k) ? L.say['abc'.indexOf(k)] : '<b style="display:inline;font-size:inherit;padding:0">' + L.part[+k - 1] + '</b>'; }); }
function trOf(at) { var k = care(PL.w)[3][at]; return TR[k + PL.w] || TR[k]; }

/* 1 고민 고르기 */
function cares(g) {
  var L = typeof g === 'number' ? [g] : [0, 1, 2, 3];
  show(0, '<h2>무엇이 가장<br>힘드세요?</h2><p class="t-sub">하나만 누르세요.</p>' + L.map(function (i) { return (L.length > 1 ? '<p class="t-k" style="margin:22px 0 0">' + D[i].tag + '</p>' : '') + '<div class="t-list">' + CARES.slice(i * 4, i * 4 + 4).map(function (c) { return '<button type="button" class="t-pick" data-w="' + c[0] + '">' + c[1] + '</button>'; }).join('') + '</div>'; }).join('') + '<div class="t-act"><button type="button" class="b2 m">내 상황 직접 쓰기</button></div>');
  [].forEach.call(box.querySelectorAll('[data-w]'), function (b) { b.addEventListener('click', function () { startCare(b.dataset.w); }); }); on('.m', own);
}
/* 하던 계획이 있으면 이어서 한다 */
function startCare(w) { if (okPlan(OLD[w]) && OLD[w].n > 0 && OLD[w].n < 7) { PL = OLD[w]; keepPlan(); plan(); return; } PL = { w: w, o: [0, 1, 2], s: 0, l: 0, n: 0, d: '', r: 1 }; log('care'); askWhere(); }
/* 2 먼저 막히는 곳 */
function askWhere() {
  var A = kid() ? ASK2K : ASK2;
  show(1, '<p class="t-k">' + care(PL.w)[1] + '</p><h2>' + (kid() ? '말하기 바로 전,<br>아이는 어떤가요?' : '말하기 바로 전,<br>무엇이 먼저 오나요?') + '</h2><p class="t-sub">가장 먼저 오는 것 하나만 누르세요.</p><div class="t-list">' + A.map(function (a, i) { return '<button type="button" class="t-pick" data-i="' + i + '">' + a[0] + '<small style="color:#5F534A;font-weight:500">' + a[1] + '</small></button>'; }).join('') + '</div>', function () { cares('wtki'.indexOf(PL.w[0])); });
  $('.t-list').addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var f = +b.dataset.i; PL.o = [f].concat([0, 1, 2].filter(function (z) { return z !== f; })); scale(false); });
}
/* 3 어려운 정도 1~5 */
function scale(again, then) {
  show(again ? 5 : 2, '<p class="t-k">' + care(PL.w)[1] + '</p><h2>' + (again ? '지금 다시 말한다면<br>얼마나 어려울까요?' : '지금은 얼마나<br>어려우세요?') + '</h2><p class="t-sub">' + (kid() ? '아이와 같이 골라 보세요.' : '떠오르는 대로 누르세요.') + ' 정답은 없습니다.</p><div class="t-five">' + [1, 2, 3, 4, 5].map(function (n) { return '<button type="button" class="t-pick" data-n="' + n + '" aria-label="어려움 ' + n + '">' + n + '</button>'; }).join('') + '</div><div class="t-ends"><span>할 만해요</span><span>아주 어려워요</span></div>', again ? null : askWhere);
  $('.t-five').addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var n = +b.dataset.n; if (then) { then(n); return; } PL.s = PL.l = n; keepPlan(); found(); });
}
/* 4 막히는 곳과 순서 */
function found() {
  var f = FIRST[PL.o[0]];
  show(3, '<p class="t-k">' + care(PL.w)[1] + '</p><h2>' + f[0] + '<br>' + (kid() ? '아이입니다' : '분입니다') + '</h2><p>' + f[1] + '</p><div class="t-road">' + PL.o.map(function (a, i) { return (i ? '<div class="t-ar" aria-hidden="true">↓</div>' : '') + '<div class="t-step' + (i ? '' : ' on') + '"><span>' + AT[a] + '</span><b>' + trOf(a)[0] + '</b></div>'; }).join('') + '</div><div class="t-act"><button type="button" class="b1 a">첫 훈련 1분 해 보기</button></div>', function () { scale(false); });
  on('.a', function () { train(PL.o[0], []); });
}
/* 5 훈련 · 다 하면 done 으로 */
function train(at, tried, done, back) {
  var T = trOf(at), Q = T[1], i = 0, L = lines(); ST = fresh('wtki'.indexOf(L.t[0][0])); ST.t = L.t[0];
  if (!done) done = function () { check1(at, tried); };
  function dots() { return '<div class="t-dot" aria-hidden="true" style="justify-content:center;margin:14px 0 0">' + Q.map(function (z, k) { return '<i' + (k < i ? ' class="on"' : '') + '></i>'; }).join('') + '</div>'; }
  function next() { i++; if (i < Q.length) cue(); else done(); }
  function before() { if (i) { i--; cue(); } else (back || found)(); }
  function head() { return '<p class="t-k">' + AT[at] + ' · ' + T[0] + '</p>'; }
  /* 틀리는 것도 연습이다. 같은 문장에 머물고, 다시 한 것을 세어 준다 */
  function again() { PL.f = (PL.f || 0) + 1; if (PL.s) keepPlan(); $('h2').innerHTML = '괜찮습니다.<br>다시 하면 됩니다'; $('.t-sub').textContent = '틀린 다음 이어 가는 것까지가 연습입니다.'; $('.z').textContent = '한 번 더 할게요'; }
  function cue() {
    var c = Q[i], born = performance.now(), tap = function () { if (performance.now() - born > 450) next(); };
    if (c[0] === 'b') {
      show(4, head() + '<h2>천천히 숨을<br>내쉬어 봅시다</h2><p class="t-sub" style="margin:0">공이 커지면 들이쉬고, 작아지면 내쉽니다.</p><div class="t-br"><div class="t-ball"><span role="status">준비</span></div></div>' + dots() + '<div class="t-act"><button type="button" class="b2 a">다음으로</button></div>', before);
      var st = { dir: 0, at: 0, ms: 1 }, lab = $('.t-ball span'), n = 0; breathScene($('.t-ball'), st);
      var count = function (w, s, f) { (function z() { lab.innerHTML = w + '<small>' + s + '</small>'; if (s-- > 1) later(z, 1000); else later(f, 1000); })(); };
      var go = function () { if (n++ === c[1]) { next(); return; } st.dir = 1; st.at = performance.now(); st.ms = 4000; count('들이쉬기', 4, function () { st.dir = -1; st.at = performance.now(); st.ms = 6000; count('내쉬기', 6, go); }); };
      later(go, 900);
    } else if (c[0] === 'd') {
      show(4, head() + '<h2>' + c[1] + '</h2><p class="t-sub">' + c[3] + '</p><div class="t-cnt" role="timer"><b>' + c[2] + '</b></div><div class="t-ppl"></div>' + dots() + '<div class="t-act"><button type="button" class="b2 a">다음으로</button></div>', before);
      var s = c[2]; people(null, function () { return solo(c[4]); }); (function z() { $('.t-cnt b').textContent = s; if (s-- > 0) later(z, 1000); else next(); })();
    } else {
      var say = c[0] === 'n' ? '<em>' + (c[1] + 1) + '. 순서 이름만 보고</em><b>' + L.part[c[1]] + '</b><b class="t-pk" hidden style="font-size:18px;color:#5F534A">' + L.say[c[1]] + '</b>' : '<em>소리 내어 말할 문장</em><b>' + fill(c[1]) + '</b>';
      show(4, head() + '<h2>' + (c[0] === 'n' ? '문장을 떠올려<br>말해 보세요' : '이렇게 말해 보세요') + '</h2><p class="t-sub">' + (c[0] === 'n' ? '똑같지 않아도 됩니다. 뜻이 같으면 됩니다.' : fill(c[2])) + '</p>' + (!care(PL.w)[4] && !L.me && (c[0] === 'n' || /\{[abc]\}/.test(c[1])) ? '<p class="t-ctx">' + L.t[3] + '<b>"' + L.t[4] + '"</b></p>' : '') + '<div class="t-say live">' + say + '</div>' + (c[0] === 'n' ? '<button type="button" class="b2 h" style="min-height:48px">막히면 문장 보기</button>' : '') + '<div class="t-ppl"></div>' + dots() + '<div class="t-act"><button type="button" class="b1 a">말했어요</button>' + (care(PL.w)[3][at] === 'er' ? '' : '<button type="button" class="b2 z">틀렸어요. 다시 할게요</button>') + '</div>', before);
      on('.z', again);
      people(null); on('.h', function () { $('.t-pk').hidden = false; $('.h').remove(); });
    }
    on('.a', tap);
  }
  cue();
}
/* 6 첫날 다시 재기: 그대로면 푸는 곳을 바꾼다. tried 는 오늘 해 본 곳 */
function check1(at, tried) {
  tried = tried.concat(at);
  scale(true, function (n) {
    PL.l = n; var rest = PL.o.filter(function (z) { return tried.indexOf(z) < 0; });
    if (n < PL.s) { PL.o = [at].concat(PL.o.filter(function (z) { return z !== at; })); finish1(n); return; }
    if (!rest.length) { hard(); return; }
    var to = rest[0];
    show(3, '<h2>아직 그대로군요.<br>푸는 곳을 바꿔 봅니다</h2><p>한 번에 맞는 훈련을 못 찾을 수도 있습니다.<br>이번에는 <b>' + AT[to] + '부터</b> 풀어 보겠습니다.</p><div class="t-road"><div class="t-step"><span>방금 · ' + AT[at] + '</span><b>' + trOf(at)[0] + '</b></div><div class="t-ar" aria-hidden="true">↓</div><div class="t-step on"><span>이번 · ' + AT[to] + '</span><b>' + trOf(to)[0] + '</b></div></div><div class="t-act"><button type="button" class="b1 a">1분 더 해 보기</button><button type="button" class="b2 b">오늘은 여기까지</button></div>');
    on('.a', function () { train(to, tried); }); on('.b', function () { PL.o = rest.concat(tried); day1(); plan(); });
  });
}
function day1() { PL.n = Math.max(PL.n, 1); PL.d = today(); keepPlan(); log('plan'); }
function finish1(n) {
  day1();
  show(6, '<h2>해내셨습니다</h2><div class="t-big"><span>어려움</span><b>' + PL.s + ' → ' + n + '</b></div><p>' + (kid() ? '우리 아이에게는' : '지금 나에게는') + ' <b>' + AT[PL.o[0]] + '부터 푸는 방법</b>이 맞는 시작점으로 보입니다.</p><div class="t-note" style="margin:0"><b>오늘 여기서 써 보세요</b><br>' + (TODAY[PL.w] || lines().t[11]) + '</div><div class="t-act"><button type="button" class="b1 a">내 7일 계획 보기</button></div>');
  on('.a', plan);
}
/* 세 곳을 다 해도 그대로일 때: 있는 그대로 말한다 */
function hard() {
  day1();
  show(6, '<h2>혼자서는 안 보이는 곳이<br>있을 수 있습니다</h2><p>몸, 마음, 말을 모두 해 보셨습니다.<br>오늘 그대로인 것은 노력이 부족해서가 아닙니다. 말하는 모습을 옆에서 봐야 찾을 수 있는 것도 있습니다.</p><div class="t-note">상담에서는 짧게 말해 보고 어디서 시작할지 함께 찾습니다.</div><p class="t-sm" style="margin-top:16px">불안이 너무 커서 일상이 힘들다면 병원이나 전문 상담 기관의 도움을 먼저 받아 주세요.</p><div class="t-act"><button type="button" class="b1 go a">상담 신청하기</button><button type="button" class="b2 b">그래도 7일 해 보기</button></div>');
  on('.a', toApply); on('.b', plan);
}
/* 7일 계획 */
function days() {
  var o = PL.o, L = lines();
  return [[AT[o[0]], trOf(o[0])[0]], [AT[o[0]], care(PL.w)[4] ? '같은 훈련 한 번 더' : (kid() ? '아이 이야기로' : '내 이야기로') + ' 한 번 더'], [AT[o[1]], trOf(o[1])[0]], ['실전', '"' + L.t[2] + '" 상황으로 말하기'], [AT[o[2]], trOf(o[2])[0]], ['사람', kid() ? '아이와 집에서 해 보기' : '진짜 사람에게 한 번 써 보기'], ['확인', '처음과 다시 견주기']];
}
function plan() {
  var A = days(), n = PL.n, rest = PL.d === today() && n > 0, over = n >= 7;
  if (over) { ending(); return; }
  show(6, '<p class="t-k">' + care(PL.w)[1] + '</p><h2>' + (rest ? '오늘 몫을<br>마쳤습니다' : (kid() ? '우리 아이' : '나의') + ' 7일 계획') + '</h2><p class="t-sub">' + (rest ? '내일은 ' + (n + 1) + '일째입니다. 이 화면을 다시 열면 이어집니다.' : '오늘은 ' + (n + 1) + '일째입니다. 1분에서 2분이면 됩니다.') + '</p><ol class="t-days">' + A.map(function (a, i) { return '<li class="' + (i < n ? 'ok' : i === n ? 'now' : '') + '"><i>' + (i < n ? '✓' : i + 1) + '</i><span>' + a[0] + '</span><b>' + a[1] + '</b></li>'; }).join('') + '</ol><div class="t-act">'
    + (rest ? '<button type="button" class="b1 l">수업에서는 어떻게 하나요?</button><div class="t-half"><button type="button" class="b2 s">나에게 보내기</button><button type="button" class="b2 a">지금 이어서 하기</button></div>' : '<button type="button" class="b1 a">' + (n + 1) + '일째 시작하기</button><div class="t-half"><button type="button" class="b2 s">나에게 보내기</button><button type="button" class="b2 l">수업 방식 보기</button></div>')
    + '<button type="button" class="b2 w">다른 고민 고르기</button><p class="t-sm" role="status" style="margin:4px 0 0">계획은 이 기기에 저장됩니다. 다른 기기에서 보려면 나에게 보내 두세요.</p></div>');
  on('.a', day); on('.l', lesson); on('.w', function () { cares(); }); on('.s', send);
}
function tick1() { PL.n = Math.min(7, PL.n + 1); PL.d = today(); keepPlan(); log('day' + PL.n); }
function day() {
  var n = PL.n, o = PL.o, L = lines(), fin = function () { tick1(); done1(); };
  if (n === 1 && !care(PL.w)[4]) story(function () { train(o[0], 0, fin, plan); }); else if (n === 0 || n === 1) train(o[0], 0, fin, plan); else if (n === 2) train(o[1], 0, fin, plan); else if (n === 4) train(o[2], 0, fin, plan);
  else if (n === 3) { ST = fresh('wtki'.indexOf(L.t[0][0])); ST.t = L.t[0]; ST.plan = true; first(); }
  else if (n === 5) {
    show(3, '<p class="t-k">6일째 · 사람</p><h2>오늘 한 번만<br>써 보세요</h2><div class="t-note" style="margin:0 0 16px;font-size:18px">' + MISSION[PL.w] + '</div><p class="t-sub">잘하지 않아도 됩니다. 해 본 것만으로 오늘은 끝입니다.</p><div class="t-act"><button type="button" class="b1 a">해 봤어요</button><button type="button" class="b2 b">아직이에요</button></div>', plan);
    on('.a', function () { if (PL.w === 't4') fin(); else both(); }); on('.b', plan);
  } else scale(true, function (k) { PL.l = k; tick1(); ending(); });
}
/* 둘째 날: 예시를 내 이야기로 바꾼다. '내가 쓴 대답 모음'과 같은 곳에 저장한다 */
function story(go) {
  var L = lines(), key = L.t[0], m = MINE[key] || [];
  show(3, '<p class="t-k">2일째 · ' + AT[PL.o[0]] + '</p><h2>' + (kid() ? '아이의 이야기로<br>바꿔 보세요' : '내 이야기로<br>바꿔 보세요') + '</h2><p class="t-sub">' + (kid() ? '아이가 말하고 부모님이 받아 적어도 좋습니다.' : '잘 쓰지 않아도 됩니다. 떠오르는 대로 한 줄씩 적으세요.') + '</p>'
    + L.part.map(function (p, i) { return '<label>' + (i + 1) + '. ' + p + '<small>예 · ' + L.t[7 + i] + '</small><textarea rows="2" maxlength="90" data-i="' + i + '">' + esc(m[i] || '') + '</textarea></label>'; }).join('')
    + '<p class="t-w" role="status" style="font-weight:700;color:#A94B27;margin:14px 0 0"></p><p class="t-sm" style="margin:0">비워 둔 칸에는 예시 문장을 넣어 드립니다. 쓴 글은 이 기기에만 저장됩니다.</p><div class="t-act"><button type="button" class="b1 a">이 말로 연습하기</button><button type="button" class="b2 b">예시 문장으로 하기</button></div>', plan);
  var f = [].slice.call(box.querySelectorAll('textarea'));
  function keep() { MINE[key] = f.map(function (t) { return t.value.trim().replace(/\s+/g, ' '); }); save('baeuda-mine', MINE); }
  f.forEach(function (t) { t.addEventListener('input', keep); });
  on('.a', function () { keep(); if (!MINE[key].join('')) { $('.t-w').textContent = '한 칸만이라도 적어 주세요.'; f[0].focus(); return; } PL.me = 1; keepPlan(); go(); });
  on('.b', function () { PL.me = 0; keepPlan(); go(); });
}
/* 여섯째 날: 나와 상대를 함께 존중했는지 돌아본다 */
function both() {
  var A = kid() ? ['아이가 하고 싶은 말을 했어요', '아이 말을 끝까지 들어 주었어요'] : ['하고 싶은 말을 했어요', '상대 말을 끝까지 들었어요'], N = kid() ? ['아이가 하고 싶은 말을 꺼낼 시간을', '아이 말을 끝까지 듣는 것을'] : ['하고 싶은 말을 꺼내는 것을', '상대 말을 끝까지 듣는 것을'];
  show(5, '<h2>말해 보니<br>어땠나요?</h2><p class="t-sub">해낸 것을 모두 누르세요.</p><div class="t-list">' + A.map(function (x, i) { return '<button type="button" class="t-pick" data-b="' + i + '" aria-pressed="false">' + x + '</button>'; }).join('') + '</div><div class="t-act"><button type="button" class="b1 a">다음으로</button></div>', day);
  $('.t-list').addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var v = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', v); b.classList.toggle('on', v); });
  on('.a', function () {
    var v = [].map.call(box.querySelectorAll('[data-b]'), function (b) { return b.getAttribute('aria-pressed') === 'true'; }); tick1();
    done2(v[0] && v[1] ? '나와 상대를 함께 존중한 대화였습니다.' : v[0] || v[1] ? '하나를 해내셨습니다. 다음에는 ' + N[v[0] ? 1 : 0] + ' 더해 보세요.' : '말을 꺼내 본 것만으로 오늘은 충분합니다.');
  });
}
/* 둘째 날부터 다섯째 날: 나에 대해 알게 된 것 하나 */
function done1() { if (PL.n >= 2 && PL.n <= 5 && !(PL.k || []).some(function (z) { return z[0] === PL.n; })) learned(); else done2(); }
function learned() {
  var n = PL.n, at = n === 4 ? '실전' : AT[PL.o[n === 2 ? 0 : n === 3 ? 1 : 2]], old = (PL.k || []).map(function (z) { return z[1]; });
  show(5, '<h2>오늘 ' + (kid() ? '우리 아이' : '나') + '에 대해<br>알게 된 것은?</h2><p class="t-sub">가장 가까운 것 하나만 누르세요.</p><div class="t-list">' + (kid() ? KNOWK : KNOW)[at].filter(function (x) { return old.indexOf(x) < 0; }).slice(0, 3).map(function (x) { return '<button type="button" class="t-pick" data-k>' + x + '</button>'; }).join('') + '</div><label>직접 쓰기<textarea rows="2" maxlength="60"></textarea></label><div class="t-act"><button type="button" class="b1 a">남기기</button><button type="button" class="b2 b">아직 모르겠어요</button></div>', null);
  var put = function (x) { PL.k = (PL.k || []).concat([[n, x]]); keepPlan(); done2(); };
  [].forEach.call(box.querySelectorAll('[data-k]'), function (b) { b.addEventListener('click', function () { put(b.textContent); }); });
  on('.a', function () { var t = $('textarea').value.trim().replace(/\s+/g, ' '); if (t) put(t); else { $('.t-sub').textContent = '하나를 누르거나 직접 적어 주세요.'; $('textarea').focus(); } }); on('.b', function () { done2(); });
}
function done2(msg) { show(6, '<h2>' + PL.n + '일째를<br>해내셨습니다</h2><div class="t-week" role="img" aria-label="7일 중 ' + PL.n + '일 했습니다">' + [1, 2, 3, 4, 5, 6, 7].map(function (k) { return '<i' + (k <= PL.n ? ' class="on"' : '') + '></i>'; }).join('') + '</div><p>' + (msg ? msg + '<br>' : '') + ['', '', (PL.me ? (kid() ? '아이의' : '나의') + ' 이야기로 말해 보셨습니다.' : '같은 훈련을 두 번 해내셨습니다.') + ' 내일은 다른 곳을 풉니다.', '내일은 실제 상황으로 말해 봅니다.', '실제 상황에서도 말해 보셨습니다.', '내일은 진짜 사람에게 한 번 써 봅니다.', '내일은 처음과 지금을 견줘 봅니다.'][PL.n] + '</p><div class="t-act"><button type="button" class="b1 a">내 계획 보기</button></div>'); on('.a', plan); }
/* 7일째: 나아졌으면 축하, 그대로면 순서를 바꿔 새로 짠다 */
function ending() {
  var up = PL.l < PL.s, nx = AT[PL.o[1]];
  show(6, '<h2>' + (up ? '7일을 끝까지<br>해내셨습니다' : '7일을 끝까지<br>오셨습니다') + '</h2><div class="t-big"><span>어려움</span><b>' + PL.s + ' → ' + PL.l + '</b></div><p>' + (up ? '스스로 바꾼 결과입니다. 이제 다른 고민도 같은 방법으로 풀 수 있습니다.' : '그대로여도 괜찮습니다. 이번 7일로 ' + AT[PL.o[0]] + '부터는 아니라는 것을 알았습니다. 다음은 <b>' + nx + '부터</b> 다시 짜 드리겠습니다.') + '</p>' + (PL.k && PL.k.length ? '<div class="t-know"><b>7일 동안 알게 된 ' + (kid() ? '우리 아이' : '나') + '</b>' + PL.k.map(function (z) { return '<p>' + esc(z[1]) + '</p>'; }).join('') + '</div>' : '') + (PL.f ? '<p>틀린 다음 다시 말한 횟수는 ' + PL.f + '번입니다. 멈추지 않고 이어 가셨습니다.</p>' : '') + '<div class="t-act">' + (up ? '<button type="button" class="b1 w">다음 고민 고르기</button>' : '<button type="button" class="b1 r">' + nx + '부터 새 7일 시작하기</button>') + '<button type="button" class="b2 l">수업에서는 어떻게 하나요?</button></div>');
  on('.w', function () { cares(); }); on('.l', lesson); on('.r', function () { PL.o = [PL.o[1], PL.o[2], PL.o[0]]; PL.s = PL.l; PL.n = 0; PL.d = ''; PL.r = (PL.r || 1) + 1; PL.k = []; PL.f = 0; keepPlan(); plan(); });
}
/* 이 고민을 수업에서는 */
function lesson() {
  var g = PL.w[0], q = SAID[g];
  show(6, '<p class="t-k">' + care(PL.w)[1] + '</p><h2>수업에서는<br>이렇게 풉니다</h2><div class="t-road">' + PL.o.map(function (a, i) { return (i ? '<div class="t-ar" aria-hidden="true">↓</div>' : '') + '<div class="t-step' + (i ? '' : ' on') + '"><span>' + AT[a] + '</span><p>' + LESSON[a] + '</p></div>'; }).join('') + '</div><div class="t-say" style="margin:18px 0 0;padding:16px 20px"><em>★★★★★ · ' + q[1] + '</em><p style="margin:0">"' + q[0] + '"</p></div><p style="margin:18px 0 0"><b>처음이라면 1:1 레슨 1시간, 10만 원</b><br>첫 수업이 마음에 들지 않으면 전부 돌려드립니다.' + (FIT[g] ? '<br>' + FIT[g] : '') + '</p><p class="t-sm" style="margin:4px 0 0">부가세 10%가 따로 붙습니다</p><div class="t-act"><button type="button" class="b1 go a">상담 신청하기</button><button type="button" class="b2 b">내 계획으로 돌아가기</button></div>', plan);
  on('.a', toApply); on('.b', plan);
}
/* 상담으로 가기: 진단을 복사해 두면 신청서에 붙여 넣을 수 있다 */
function planText(full) {
  var A = days(), s = '[배우다스피치 · 내 고민]\n고민 · ' + care(PL.w)[1] + '\n먼저 막히는 곳 · ' + AT[PL.o[0]] + '\n어려움 · 처음 ' + PL.s + ', 지금 ' + PL.l + ' (5가 가장 어려움)\n연습한 날 · ' + PL.n + '일' + (PL.k && PL.k.length ? '\n알게 된 것 · ' + PL.k.map(function (z) { return z[1]; }).join(', ') : '');
  return full ? s + '\n\n7일 계획\n' + A.map(function (a, i) { return (i + 1) + '일째 · ' + a[0] + ' · ' + a[1]; }).join('\n') : s;
}
function planUrl() { return 'https://givercany.github.io/baeuda-speech/home/?p=' + [PL.w, PL.o.join(''), PL.s, PL.l, PL.n].join('-'); }
function copy(txt, ok) {
  var old = function () { var a = d.createElement('textarea'); a.value = txt; a.style.cssText = 'position:fixed;opacity:0'; root.appendChild(a); a.select(); try { if (d.execCommand('copy')) ok(); } catch (z) {} a.remove(); };
  try { navigator.clipboard.writeText(txt).then(ok, old); } catch (z) { old(); }
}
function toApply() {
  log('apply'); copy(planText(), function () {}); close(false); if (pushed) { try { history.replaceState(null, '', '#apply'); } catch (z) {} }
  try { window.dispatchEvent(new Event('baeuda-plan')); } catch (z) {}
  var s = d.getElementById('apply'), m = d.getElementById('planmsg'), h = s && s.querySelector('h2');
  if (h && !d.getElementById('myplan') && !m) { m = d.createElement('p'); m.id = 'planmsg'; m.setAttribute('role', 'status'); m.style.cssText = 'background:#FBF0E8;color:#241E1A;border-radius:14px;padding:16px 20px;font-weight:700;margin:0 0 20px'; m.textContent = '내 고민을 복사했습니다. 신청서에 붙여 넣으면 상담이 빨라집니다.'; h.after(m); }
  if (s) s.scrollIntoView(); else location.href = (window.BAEUDA_BASE || '') + 'index.html#apply';
}
function send() {
  var t = planText(true), u = planUrl(), b = $('.s'), ok = function () { b.textContent = '복사했습니다'; var m = $('.t-sm'); m.textContent = '카카오톡 "나와의 채팅"에 붙여 넣어 두면 어디서든 이어서 할 수 있습니다.'; };
  if (navigator.share && matchMedia('(pointer:coarse)').matches) navigator.share({ title: '내 7일 말하기 계획', text: t + '\n\n이어서 하기', url: u }).catch(function (e) { if (!e || e.name !== 'AbortError') copy(t + '\n\n이어서 하기\n' + u, ok); }); else copy(t + '\n\n이어서 하기\n' + u, ok);
}
function openPlan(s) {
  if (s && s !== 'plan') { var m = /^p:([wtki][1-4])-([012]{3})-([1-5])-([1-5])-([0-7])$/.exec(s); if (m) { var q = { w: m[1], o: m[2].split('').map(Number), s: +m[3], l: +m[4], n: +m[5], d: '', r: 1 }; if (okPlan(q) && !(okPlan(PL) && PL.w === q.w && PL.n >= q.n)) { PL = q; keepPlan(); } } }
  if (okPlan(PL) && (PL.n > 0 || PL.r > 1)) plan(); else cares();
}
