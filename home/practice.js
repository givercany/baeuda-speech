/* 말하기 상황 40가지 · 홈페이지 체험, 상황별 글, 콘텐츠 공방이 모두 이 파일 하나를 씁니다
   [번호, 말 순서, 상황, 누가, 묻는 말, 흔한 대답, 막히는 까닭, 말1, 말2, 말3, 몸으로 하는 한 가지, 오늘 써 볼 것] */
var TALK = {
  G: [['w', '직장인', '발표·보고가 떨려요'], ['t', '성인', '대화가 어색해요'], ['k', '청소년·학부모', '아이가 발표 앞에서 작아져요'], ['i', '면접 준비생', '면접에서 말이 안 나와요']],
  P: {
    op: ['결론', '이유', '예시'], rep: ['결론', '이유', '다음 할 일'], start: ['인사', '주제', '걸리는 시간'], stuck: ['잠깐 멈추기', '핵심 다시 잡기', '이어 가기'],
    no: ['고마움', '거절', '다음 약속'], diff: ['알아주기', '내 생각', '이어 가기'], ask: ['상황', '부탁', '선택'], fix: ['인정', '고치기', '앞으로'], hon: ['솔직하게', '언제까지', '확인하기'],
    me: ['하는 일', '좋아하는 것', '듣고 싶은 것'], em: ['마음 알아주기', '내 마음 전하기', '물어보기'], hi: ['함께 보는 것', '내 이야기', '물어보기'], feel: ['있었던 일', '내 느낌', '바라는 것'],
    sorry: ['내 잘못', '상대 마음', '앞으로'], thx: ['고맙게 받기', '내 느낌', '물어보기'], back: ['앞 이야기', '내 이야기', '물어보기'], like: ['좋아하는 것', '까닭', '있었던 일'],
    kme: ['좋아하는 것', '요즘 하는 것', '바라는 것'], kask: ['어려운 것', '부탁', '선택'], kno: ['거절', '까닭', '다른 놀이'], book: ['내 생각', '까닭', '내 이야기'], vote: ['할 일', '방법', '해 본 일'],
    st: ['장점', '까닭', '있었던 일'], one: ['나는 누구', '해 본 일', '여기서 할 일'], weak: ['단점', '고치는 법', '달라진 점'], why: ['하고 싶은 일', '이유', '해 본 일'], ihon: ['솔직하게', '아는 만큼', '앞으로'],
    clash: ['있었던 일', '내가 한 일', '달라진 점'], press: ['인정', '내가 가진 것', '할 일'], last: ['느낀 점', '내 강점', '바라는 것'], bow: ['인사', '고마움', '부탁']
  },
  T: [
    ['w1', 'op', '회의에서 갑자기 의견을 물을 때', '팀장님이 갑자기 묻습니다', '점심시간을 30분 늘리면 어떨까요?', '어… 괜찮을 것 같기도 하고요…', '틀리면 안 된다는 생각에 결론을 뒤로 미룹니다.', '저는 찬성입니다.', '잘 쉬고 나면 오후에 더 집중할 수 있습니다.', '저도 잠깐 걷고 온 날은 일이 더 잘됐습니다.', '대답하기 전에 어깨를 한 번 툭 내립니다.', '오늘 회의에서 첫 문장을 "저는"으로 시작해 보세요. 이유는 그다음에 말해도 늦지 않습니다.'],
    ['w2', 'start', '발표를 시작하는 첫 10초', '사회자가 말합니다', '발표 시작해 주세요.', '아, 네… 제가 준비가 좀 부족한데요…', '떨리는 마음에 변명부터 나옵니다.', '안녕하세요. 오늘 발표를 맡았습니다.', '새 제품을 알리는 방법을 말씀드리겠습니다.', '5분이면 충분합니다.', '첫 문장을 말하기 전에 발바닥으로 바닥을 꾹 누릅니다.', '다음 발표의 첫 세 문장을 이 순서로 적어 보세요. 첫 세 문장만 외우면 됩니다.'],
    ['w3', 'rep', '보고가 자꾸 길어질 때', '팀장님이 묻습니다', '그래서 일정은 어떻게 됐어요?', '그게요, 업체에 전화를 했는데 담당자가 자리에 없어서…', '있었던 순서대로 말하면 결론이 맨 뒤로 갑니다.', '납품이 이틀 늦어집니다.', '업체에 재고가 부족해서입니다.', '급한 20개는 내일 먼저 받기로 했습니다.', '말하기 전에 숨을 길게 한 번 내쉽니다.', '오늘 보고 하나를 결론부터 말해 보세요. 상대가 더 물으면 그때 자세히 말하면 됩니다.'],
    ['w4', 'stuck', '발표하다 머리가 하얘졌을 때', '말하다가 갑자기 멈췄습니다', '다음이 뭐였더라…?', '아, 죄송해요. 어떡하지. 죄송합니다…', '멈춘 시간은 말하는 나에게 훨씬 길게 느껴집니다.', '잠시 정리하고 말씀드리겠습니다.', '지금까지 말씀드린 핵심은 하나입니다.', '이어서 다음 내용을 보시겠습니다.', '멈췄을 때 코로 한 번 들이쉬고 길게 내쉽니다.', '"잠시 정리하고 말씀드리겠습니다"를 세 번 소리 내어 말해 두세요. 막혔을 때 꺼내 쓸 문장입니다.'],
    ['w5', 'no', '일을 더 부탁받아 거절해야 할 때', '동료가 말합니다', '이것도 오늘까지 해 줄 수 있어요?', '아… 네, 해 볼게요…', '거절하면 사이가 나빠질까 봐 "네"가 먼저 나옵니다.', '저를 믿고 말씀해 주셔서 고마워요.', '오늘은 맡은 일이 있어서 어렵습니다.', '내일 오전이면 도울 수 있어요.', '고개를 끄덕이지 말고 상대 눈을 봅니다.', '부탁을 받으면 바로 대답하지 말고 하나를 세어 보세요. 그다음 고마움부터 말합니다.'],
    ['w6', 'diff', '회의에서 의견이 다를 때', '동료가 말합니다', '그냥 작년이랑 똑같이 하죠.', '그건 아닌 것 같은데요.', '아니라는 말을 먼저 들으면 상대는 내용보다 기분을 먼저 듣습니다.', '작년 방식이 편한 건 맞습니다.', '저는 신청 방법만 바꾸면 좋겠습니다.', '어느 부분이 걱정되는지 듣고 싶어요.', '팔짱을 풀고 손바닥이 보이게 둡니다.', '오늘 다른 의견을 말하기 전에 "그 부분은 맞습니다"를 먼저 붙여 보세요.'],
    ['w7', 'ask', '상사에게 부탁해야 할 때', '팀장님이 말합니다', '무슨 일이에요?', '저… 바쁘신데 죄송한데요, 혹시 시간 되시면…', '미안한 마음이 앞서면 무엇을 부탁하는지 안 들립니다.', '내일 낼 제안서를 다 썼습니다.', '3쪽만 한 번 봐 주실 수 있을까요?', '오늘 4시와 내일 10시 중 언제가 편하세요?', '말끝을 삼키지 말고 "까요?"까지 또렷하게 보냅니다.', '부탁할 일을 한 문장으로 줄여 보세요. 부탁은 하나, 고르는 것은 상대에게 맡깁니다.'],
    ['w8', 'fix', '실수를 보고해야 할 때', '팀장님이 묻습니다', '이 숫자, 왜 다르죠?', '그게 제가 한 게 아니라, 자료가 원래…', '혼날까 봐 걱정되면 설명이 변명처럼 길어집니다.', '제가 숫자를 잘못 옮겼습니다.', '10분 안에 고쳐서 다시 드리겠습니다.', '다음부터는 보내기 전에 한 번 더 맞춰 보겠습니다.', '두 발을 어깨너비로 벌리고 섭니다.', '작은 실수 하나를 "인정, 고치기, 앞으로" 세 문장으로 적어 보세요.'],
    ['w9', 'hon', '모르는 질문을 받았을 때', '고객이 묻습니다', '이 제품, 물에 젖어도 되나요?', '아마… 괜찮을걸요?', '모른다고 하면 못나 보일까 봐 얼버무립니다.', '그 부분은 지금 정확히 모르겠습니다.', '확인해서 오늘 5시까지 알려 드리겠습니다.', '문자와 전화 중 무엇이 편하세요?', '모르겠다고 말할 때 말끝을 또렷하게 내립니다.', '모르는 질문을 받으면 "언제까지"를 꼭 붙여 보세요. 믿음은 거기서 생깁니다.'],
    ['w10', 'me', '모임에서 자기소개를 할 때', '사회자가 말합니다', '돌아가면서 소개 부탁드려요.', '저는 뭐, 별거 없고요… 그냥 회사 다닙니다.', '잘 보이고 싶은 마음이 크면 오히려 나를 작게 말합니다.', '저는 제주에서 작은 빵집을 합니다.', '새벽에 나는 빵 냄새를 제일 좋아합니다.', '오늘은 여러분의 단골 가게 이야기를 듣고 싶습니다.', '일어나서 한 바퀴 둘러본 다음 말을 시작합니다.', '내가 하는 일과 좋아하는 것을 한 문장씩 적어 보세요. 그 두 문장이 자기소개가 됩니다.'],

    ['t1', 'em', '친구가 힘들다고 할 때', '친구가 말합니다', '나 요즘 너무 힘들어.', '야, 다 그래. 힘내.', '빨리 낫게 해 주고 싶어서 해결책이 먼저 나옵니다.', '많이 힘들었겠다.', '네 이야기를 더 듣고 싶어.', '요즘 어떤 게 제일 힘들어?', '휴대폰을 내려놓고 몸을 상대 쪽으로 돌립니다.', '오늘 누가 힘들다고 하면, 해결책보다 "많이 힘들었겠다"를 먼저 말해 보세요.'],
    ['t2', 'hi', '처음 만난 사람과 할 말이 없을 때', '옆자리 사람이 말합니다', '안녕하세요.', '아, 네… 안녕하세요…', '재미있는 말을 해야 한다고 생각하면 첫마디가 막힙니다.', '안녕하세요. 여기 창가 자리가 참 좋네요.', '저는 이 모임이 처음이라 조금 떨려요.', '여기는 어떻게 알고 오셨어요?', '몸을 상대 쪽으로 조금 돌리고 앉습니다.', '오늘 처음 만난 사람에게, 함께 보고 있는 것 하나를 말해 보세요.'],
    ['t3', 'feel', '늦은 친구에게 서운할 때', '친구가 말합니다', '미안, 또 늦었네.', '너는 맨날 그래.', '"맨날"이라는 말을 들으면 상대는 사과보다 변명을 먼저 찾습니다.', '30분 동안 혼자 기다렸어.', '조금 서운했어.', '다음에는 늦을 것 같으면 먼저 알려 줘.', '말하기 전에 길게 한 번 내쉽니다.', '서운한 일이 있으면 "너는" 대신 "나는"으로 시작해 보세요.'],
    ['t4', 'no', '가기 싫은 모임을 거절할 때', '친구가 말합니다', '이번 주말에 꼭 와야 돼!', '어… 시간 되면 갈게…', '흐리게 말하면 상대는 온다는 말로 듣습니다.', '불러 줘서 고마워.', '이번 주말은 쉬어야 해서 못 가.', '다음 달에 내가 먼저 연락할게.', '웃으면서 말하되 말끝은 또렷하게 끝냅니다.', '거절할 일이 있으면 "못 가"를 먼저 분명히 말하고, 다음 약속을 붙여 보세요.'],
    ['t5', 'sorry', '제대로 사과하고 싶을 때', '서먹해진 친구가 말합니다', '…왔어?', '기분 나빴다면 미안해.', '"기분 나빴다면"을 붙이면 잘못을 상대에게 돌리는 말로 들립니다.', '어제 네 말을 끊어서 미안해.', '많이 속상했을 것 같아.', '오늘은 끝까지 들을게.', '상대와 눈높이를 맞춰 앉습니다.', '사과할 때 "무엇을" 잘못했는지 한 문장으로 말해 보세요.'],
    ['t6', 'em', '가족이 퉁명스럽게 말할 때', '가족이 말합니다', '됐어, 말해도 몰라.', '왜 말을 그렇게 해?', '말투에 먼저 반응하면 마음을 들을 기회가 사라집니다.', '말하기 싫을 만큼 답답했구나.', '나는 알고 싶어.', '지금 말고 저녁에 들려줄래?', '한 걸음 물러서서 나란히 섭니다.', '오늘 퉁명스러운 말을 들으면, 말투 말고 마음에 대답해 보세요.'],
    ['t7', 'thx', '칭찬받으면 어색할 때', '동료가 말합니다', '오늘 정말 멋졌어요!', '아니에요, 별거 아니에요…', '겸손하려던 말이 칭찬한 사람의 마음을 돌려보냅니다.', '고맙습니다.', '그 말을 들으니 힘이 나요.', '어떤 부분이 좋았는지 궁금해요.', '손사래를 치지 말고 가슴에 손을 얹습니다.', '오늘 칭찬을 들으면 "아니에요" 대신 "고맙습니다"로 받아 보세요.'],
    ['t8', 'back', '대화가 끊겨 조용해졌을 때', '상대가 말합니다', '음… 그렇군요.', '하하… 네…', '조용한 시간을 내 탓으로 느끼면 아무 말이나 하게 됩니다.', '아까 여행 이야기가 재미있었어요.', '저도 바다를 좋아하거든요.', '그때 어디가 제일 좋았어요?', '조용할 때 속으로 셋을 세며 숨을 쉽니다.', '대화가 끊기면 새 이야기를 찾지 말고, 상대가 아까 한 말로 돌아가 보세요.'],
    ['t9', 'ask', '빌려준 돈 이야기를 꺼낼 때', '친구가 묻습니다', '할 말이 뭔데?', '아니… 뭐, 별건 아니고…', '사이가 어색해질까 봐 본론을 숨깁니다.', '지난달에 빌려준 5만 원 이야기야.', '이번 주 안에 보내 줄 수 있을까?', '어려우면 되는 날을 알려 줘.', '목소리를 높이지 말고 평소 빠르기로 말합니다.', '어려운 말일수록 첫 문장에 본론을 넣어 보세요.'],
    ['t10', 'feel', '화가 나서 말이 세게 나갈 때', '상대가 말합니다', '별것도 아닌데 왜 그래?', '뭐가 별게 아니야!', '화가 나면 숨이 짧아지고 목소리부터 커집니다.', '방금 별것 아니라고 했잖아.', '나는 그 말이 속상했어.', '10분만 쉬고 다시 이야기하자.', '6초 동안 길게 내쉬고 나서 말합니다.', '화가 날 때 "10분만 쉬자"를 먼저 말해 보세요. 쉬는 것도 대화입니다.'],

    ['k1', 'like', '좋아하는 것을 발표할 때', '선생님이 묻습니다', '좋아하는 것을 하나 말해 볼까요?', '어… 그냥요…', '틀릴까 봐 걱정되면 말이 짧아집니다.', '저는 강아지를 좋아합니다.', '같이 있으면 웃게 되기 때문입니다.', '어제도 강아지와 공원에서 뛰었습니다.', '두 발을 바닥에 딱 붙이고 섭니다.', '오늘 저녁 밥 먹을 때 "오늘 좋았던 것 하나"를 물어봐 주세요. 아이가 까닭까지 말하면 끝까지 들어 주세요.'],
    ['k2', 'kme', '새 학기에 자기소개를 할 때', '선생님이 말합니다', '앞에 나와서 소개해 볼까요?', '저는… 그냥… 없어요.', '친구들이 모두 쳐다보면 몸이 먼저 작아집니다.', '안녕하세요. 저는 그림 그리기를 좋아합니다.', '요즘은 고래를 자주 그립니다.', '같이 그릴 친구를 만나고 싶습니다.', '교실 맨 뒤 시계를 보고 인사합니다.', '아이와 번갈아 자기소개를 해 보세요. 부모님이 먼저 하면 아이가 따라 하기 쉽습니다.'],
    ['k3', 'op', '모둠에서 의견을 말할 때', '친구가 묻습니다', '우리 뭐 만들까?', '아무거나.', '내 생각이 이상해 보일까 봐 "아무거나"라고 합니다.', '나는 종이 다리를 만들고 싶어.', '재료가 종이뿐이라 쉬워.', '지난번에 접어 보니 책도 올라갔어.', '고개를 들고 친구 얼굴을 봅니다.', '오늘 저녁 메뉴를 아이에게 물어봐 주세요. "아무거나"가 나오면 둘 중 하나를 고르게 하고 까닭을 물어봐 주세요.'],
    ['k4', 'kask', '모르는 것을 질문할 때', '선생님이 묻습니다', '질문 있는 사람?', '…없어요.', '나만 모르는 것 같아서 손이 안 올라갑니다.', '선생님, 3번 문제가 어려워요.', '한 번만 더 설명해 주세요.', '지금이 어려우면 쉬는 시간에 갈게요.', '손을 귀 옆까지 쭉 올립니다.', '아이가 모르는 것을 물으면 "좋은 질문이야"라고 먼저 말해 주세요.'],
    ['k5', 'kno', '하기 싫은 장난을 거절할 때', '친구가 말합니다', '야, 쟤 놀려 보자.', '어… 그래…', '친구를 잃을까 봐 싫어도 고개를 끄덕입니다.', '나는 안 할래.', '그러면 쟤가 속상할 것 같아.', '우리 축구하러 가자.', '허리를 펴고 배에서 소리를 냅니다.', '"나는 안 할래"를 아이와 세 번 말해 보세요. 역할을 바꿔서도 해 보세요.'],
    ['k6', 'sorry', '친구와 화해하고 싶을 때', '친구가 말합니다', '왜 불렀어?', '네가 먼저 그랬잖아.', '억울한 마음이 앞서면 사과보다 따지는 말이 나옵니다.', '아까 밀어서 미안해.', '많이 아팠지?', '다음에는 말로 할게.', '친구 옆에 나란히 섭니다.', '집에서 부모님이 먼저 사과하는 모습을 보여 주세요. "아까 큰 소리 내서 미안해"면 됩니다.'],
    ['k7', 'book', '책 읽은 느낌을 말할 때', '선생님이 묻습니다', '이 책 어땠어요?', '재밌었어요. 끝.', '무엇을 말할지 몰라서 한마디로 끝냅니다.', '저는 주인공이 용감하다고 생각합니다.', '무서워도 친구를 구하러 갔기 때문입니다.', '저도 동생 손을 잡고 병원에 간 적이 있습니다.', '책을 내려놓고 두 손을 자유롭게 둡니다.', '책을 읽고 나면 "누가 제일 마음에 들어?"라고 물어봐 주세요. 줄거리보다 말하기 쉽습니다.'],
    ['k8', 'like', '발표할 때 목소리가 작아질 때', '선생님이 말합니다', '뒤에서도 들리게 말해 볼까요?', '…네.', '고개를 숙이면 소리도 바닥으로 갑니다.', '저는 봄을 좋아합니다.', '꽃이 피고 날이 따뜻하기 때문입니다.', '봄에는 할머니와 산책을 갑니다.', '맨 뒤 친구에게 공을 던지듯 소리를 보냅니다.', '거실 끝과 끝에 서서 한 문장씩 주고받아 보세요. 큰 소리보다 멀리 보내는 느낌이 먼저입니다.'],
    ['k9', 'feel', '부모님께 속상한 마음을 말할 때', '부모님이 묻습니다', '왜 문을 닫고 있어?', '아, 몰라!', '마음을 나타내는 말을 못 고르면 짜증이 먼저 나옵니다.', '아까 동생 앞에서 혼났잖아요.', '많이 창피했어요.', '다음에는 둘이 있을 때 말해 주세요.', '문을 조금 열고 얼굴을 보고 말합니다.', '아이가 "몰라"라고 하면 "속상한 거야, 창피한 거야?"처럼 마음 이름을 두 개 건네주세요.'],
    ['k10', 'vote', '반장 선거에 나갈 때', '선생님이 말합니다', '후보는 나와서 말해 주세요.', '뽑아 주시면 열심히 하겠습니다.', '모두 하는 말이라 친구들 기억에 안 남습니다.', '저는 쉬는 시간 다툼을 줄이겠습니다.', '공을 차례대로 쓰는 표를 만들겠습니다.', '우리 모둠에서 해 보니 싸움이 줄었습니다.', '첫 문장을 말하고 하나를 세며 쉽니다.', '아이가 반에서 바꾸고 싶은 것 하나를 물어봐 주세요. 그 하나가 연설의 첫 문장이 됩니다.'],

    ['i1', 'st', '면접에서 장점을 물을 때', '면접관이 묻습니다', '본인의 장점을 말해 보세요.', '저는 성실하고 책임감이 강합니다.', '누구나 하는 말이라 나만의 모습이 안 보입니다.', '제 장점은 맡은 일을 끝까지 해내는 것입니다.', '약속을 지켜야 함께 일할 수 있다고 생각합니다.', '가게에서 일한 여섯 달 동안 한 번도 늦지 않았습니다.', '의자 등받이에서 등을 떼고 앉습니다.', '오늘 내가 끝까지 해 본 일 하나를 적어 보세요. 그 일이 면접에서 말할 "있었던 일"이 됩니다.'],
    ['i2', 'one', '1분 자기소개를 할 때', '면접관이 말합니다', '자기소개 해 보세요.', '저는 화목한 가정에서 태어나…', '처음부터 다 말하려 하면 무엇을 잘하는 사람인지 안 남습니다.', '저는 고객의 불편을 먼저 찾는 사람입니다.', '카페에서 일하며 주문 실수를 줄였습니다.', '이곳에서도 불편을 먼저 찾아 고치겠습니다.', '첫 문장을 말하고 하나를 세며 쉽니다.', '"저는 ~하는 사람입니다"를 한 문장으로 적어 보세요. 자기소개는 그 문장에서 시작합니다.'],
    ['i3', 'weak', '면접에서 단점을 물을 때', '면접관이 묻습니다', '본인의 단점은 무엇인가요?', '너무 꼼꼼한 게 단점입니다.', '약점을 보이면 떨어질까 봐 장점처럼 꾸밉니다.', '저는 일을 혼자 끝내려는 편이었습니다.', '지금은 하루에 한 번 진행 상황을 나눕니다.', '덕분에 지난 과제는 이틀 먼저 끝냈습니다.', '단점을 말할 때 시선을 떨구지 않습니다.', '단점 하나와 요즘 고치고 있는 방법 하나를 짝지어 적어 보세요.'],
    ['i4', 'why', '지원한 까닭을 물을 때', '면접관이 묻습니다', '왜 우리 회사인가요?', '어릴 때부터 꿈꿔 온 회사입니다.', '회사를 칭찬하는 말만 하면 내가 할 일이 안 보입니다.', '제주 농산물을 알리는 일을 하고 싶습니다.', '이 회사는 농가와 직접 일하기 때문입니다.', '학교 장터에서 귤을 팔아 본 경험이 있습니다.', '중요한 낱말에서 한 박자 천천히 말합니다.', '지원하는 곳에서 "내가 하고 싶은 일" 하나를 먼저 적어 보세요.'],
    ['i5', 'ihon', '모르는 것을 물을 때', '면접관이 묻습니다', '이 법이 언제 바뀌었는지 아시나요?', '어… 그게… 작년인가…', '아는 척하다 보면 목소리부터 흔들립니다.', '정확한 시기는 알지 못합니다.', '다만 왜 바뀌었는지는 알고 있습니다.', '돌아가서 시기까지 꼭 확인하겠습니다.', '대답하기 전에 숨을 한 번 내쉽니다.', '"정확히는 알지 못합니다"를 소리 내어 세 번 말해 보세요. 미리 말해 본 문장은 덜 떨립니다.'],
    ['i6', 'stuck', '면접에서 말이 막혔을 때', '면접관이 말합니다', '천천히 하셔도 됩니다.', '죄송합니다. 너무 떨려서요. 죄송합니다.', '사과를 되풀이하면 생각할 시간이 더 줄어듭니다.', '잠시 생각을 정리하겠습니다.', '제가 말씀드리고 싶은 것은 한 가지입니다.', '저는 끝까지 배우는 사람입니다.', '발가락에 힘을 주었다가 풉니다.', '"잠시 생각을 정리하겠습니다"를 외워 두세요. 막혔을 때 쓸 문장이 있으면 덜 무섭습니다.'],
    ['i7', 'clash', '갈등을 겪은 일을 물을 때', '면접관이 묻습니다', '동료와 부딪힌 적이 있나요?', '저는 누구와도 잘 지냅니다.', '나쁘게 보일까 봐 없다고 하면 이야기가 끝납니다.', '발표를 준비하며 의견이 달랐습니다.', '서로 원하는 것을 한 줄씩 적어 보았습니다.', '두 생각을 합쳐 제시간에 끝냈습니다.', '손을 무릎 위에 편하게 펴 둡니다.', '의견이 달랐던 일 하나를 떠올려, 내가 "한 일"을 한 문장으로 적어 보세요.'],
    ['i8', 'press', '압박하는 질문을 받을 때', '면접관이 묻습니다', '경력이 부족한데 괜찮겠어요?', '아… 열심히 하겠습니다.', '공격받는다고 느끼면 몸이 굳고 말이 짧아집니다.', '네, 경력은 길지 않습니다.', '대신 비슷한 일을 6개월 해 보았습니다.', '첫 달 안에 맡은 일을 혼자 해내겠습니다.', '질문이 끝나면 하나를 세고 대답합니다.', '가장 듣기 싫은 질문 하나를 적고, "네"로 시작하는 대답을 만들어 보세요.'],
    ['i9', 'last', '마지막으로 할 말을 물을 때', '면접관이 묻습니다', '마지막으로 하고 싶은 말은요?', '없습니다. 감사합니다.', '다 끝났다는 생각에 몸의 힘이 먼저 빠집니다.', '오늘 질문을 받으며 더 일하고 싶어졌습니다.', '제 강점은 끝까지 해내는 힘입니다.', '함께 일하며 보여 드리고 싶습니다.', '일어서기 전까지 허리를 곧게 둡니다.', '마지막 말 세 문장을 미리 적어 두세요. 끝인사는 준비한 사람이 잘합니다.'],
    ['i10', 'bow', '면접실에 들어가 인사할 때', '면접관이 말합니다', '들어오세요.', '아, 네… 안녕하세요…', '걸으면서 말하면 인사가 흐려집니다.', '안녕하십니까. 지원번호 7번입니다.', '오늘 시간 내 주셔서 감사합니다.', '잘 부탁드립니다.', '멈춰 서서 말하고, 말이 끝난 다음 고개를 숙입니다.', '방문을 열고 들어와 멈추고, 인사하고, 앉기까지 세 번 해 보세요.']
  ]
};
var BAEUDA_BASE=(document.currentScript&&document.currentScript.src||'').replace(/practice\.js.*$/,'');
function talkOf(p){var L=TALK.T.filter(function(t){return t[0][0]===TALK.G[p][0]}),n=new Date();return L[Math.floor((n-new Date(n.getFullYear(),0,0))/864e5)%L.length][0]}
function openPractice(START){
/* 2분 말하기 체험 · 홈페이지와 캔버스가 같이 씁니다 (build_home.py 가 두 곳에 넣어 줍니다)
   순서: 고민 고르기(또는 내 상황 쓰기) → 지금 그대로 말하기 → 몸(숨) → 마음 → 말(순서 맞추기, 내 이야기로 바꾸기) → 다시 말하기 → 비교 → 오늘 쓸 곳 → 보지 않고 한 번 더
   고객이 쓴 글은 이 기기의 저장 공간에만 둡니다.
   목소리는 이 기기 안에서만 쓰고, 창을 닫으면 지웁니다. 어디로도 보내지 않습니다. */

var FEEL = [
  [['떨려요', '떨림은 잘하고 싶다는 신호입니다. 떨리는 채로 첫 문장만 말하면 됩니다.'], ['틀릴까 봐 걱정돼요', '필요한 건 완벽한 답이 아니라 내 생각 하나입니다.'], ['괜찮아요', '좋습니다. 그 편한 느낌 그대로 말해 봅니다.']],
  [['무슨 말을 할지 모르겠어요', '순서만 알면 됩니다. 첫마디부터 하나씩 만들어 봅니다.'], ['어색해질까 봐 걱정돼요', '그 사람과 잘 지내고 싶어서 걱정되는 것입니다. 첫마디는 짧아도 됩니다.'], ['괜찮아요', '좋습니다. 그 사람 얼굴을 떠올리며 말해 봅니다.']],
  [['부끄러워요', '부끄러운 건 잘하고 싶은 마음이에요. 천천히 말해도 돼요.'], ['틀릴까 봐 무서워요', '틀려도 괜찮아요. 막히면 다시 말하면 돼요.'], ['할 수 있어요', '좋아요. 그 마음 그대로 말해 봐요.']],
  [['떨려요', '면접에서 떨리는 건 자연스러운 일입니다. 숨을 한 번 내쉬고 첫 문장부터 말하면 됩니다.'], ['틀린 답일까 봐 걱정돼요', '정해진 답을 찾지 않아도 됩니다. 내가 해 본 일을 말하면 됩니다.'], ['괜찮아요', '좋습니다. 면접관의 눈을 떠올리며 말해 봅니다.']]
];
var D = TALK.G.map(function (g) { return { tag: g[1], name: g[2], list: TALK.T.filter(function (t) { return t[0][0] === g[0]; }) }; });
/* 내 상황으로 연습할 때 고르는 말의 종류: 이름, 순서와 예시를 가져올 상황, 고민 묶음 */
var KIND = [['내 생각을 물을 때', 'w1', 0], ['부탁할 때', 'w7', 0], ['거절할 때', 't4', 1], ['사과할 때', 't5', 1], ['위로할 때', 't1', 1], ['서운함을 말할 때', 't3', 1], ['나를 소개할 때', 'i2', 3], ['내 경험을 물을 때', 'i7', 3]];
/* 지금 하는 상황 하나 */
function X() {
  var q = ST.q, id = q ? KIND[q.kind][1] : ST.t, all = TALK.T, t = all.filter(function (z) { return z[0] === id; })[0] || D[ST.p].list[0], pt = TALK.P[t[1]], m = MINE[q ? 'my' : t[0]] || [], sample = [t[7], t[8], t[9]], say, part = pt;
  if (q) { part = pt.filter(function (z, k) { return m[k]; }); say = m.filter(function (z) { return z; }); } else say = sample.map(function (z, k) { return ST.own && m[k] || z; });
  return { id: t[0], tag: D[ST.p].tag, name: q ? '내 상황 · ' + KIND[q.kind][0] : t[2], who: q ? '상대가 말합니다' : t[3], ask: q ? q.ask : t[4], part: part, say: say, sample: sample, order: pt, mine: m, use: q ? '오늘 거울 앞에서 이 대답을 한 번 더 말해 보세요. 진짜 그 순간에는 첫 문장만 떠올리면 됩니다.' : t[11], feel: FEEL[ST.p], hint: pt.map(function (z) { return '지금은 "' + z + '" 자리입니다. 알맞은 말을 골라 보세요.'; }) };
}
/* 날마다 다른 상황 */
function dayOf(p) { var n = new Date(); return D[p].list[Math.floor((n - new Date(n.getFullYear(), 0, 0)) / 864e5) % D[p].list.length][0]; }
function load(k) { try { return JSON.parse(localStorage.getItem(k) || '{}') || {}; } catch (e) { return {}; } }
function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
var DONE = load('baeuda-try'), MINE = load('baeuda-mine'), MYQ = load('baeuda-my');
var d = document;
if (d.getElementById('try')) return;
var CSS = '#try{position:fixed;inset:0;z-index:100;background:#FBF8F3;color:#241E1A;display:flex;flex-direction:column;font-family:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",sans-serif;font-size:17px;font-weight:500;line-height:1.7;letter-spacing:.005em;word-break:keep-all;overflow-wrap:break-word}'
+ '#try *{box-sizing:border-box}#try .t-top{flex:none;display:flex;gap:16px;align-items:center;width:100%;max-width:640px;margin:0 auto;padding:14px 20px}'
+ '#try .t-seg{flex:1;display:flex;gap:6px}#try .t-seg i{flex:1;height:8px;border-radius:4px;background:#E5DACB;transition:background .3s ease}#try .t-seg i.on{background:#A94B27}'
+ '#try .t-x{flex:none;min-height:44px;padding:0 16px;border:1.5px solid #CDBBA6;border-radius:12px;background:#FFF;color:#241E1A;font-size:16px;font-weight:700;cursor:pointer}'
+ '#try .t-body{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch}#try .t-in{max-width:640px;min-height:100%;margin:0 auto;padding:20px 20px 32px;display:flex;flex-direction:column}'
+ '#try .t-k{font-size:16px;font-weight:700;color:#A94B27;margin:0 0 6px}#try h2{font-size:clamp(26px,6.6vw,34px);font-weight:800;line-height:1.42;letter-spacing:0;margin:0 0 12px;outline:none;text-wrap:balance}#try p{margin:0 0 12px}'
+ '#try .t-sub{color:#5F534A}#try label{display:block;font-size:17px;font-weight:800;margin:18px 0 0}#try label small{display:block;font-size:15px;font-weight:500;color:#5F534A}#try textarea{display:block;width:100%;margin-top:6px;padding:12px 16px;border:2px solid #CDBBA6;border-radius:14px;background:#FFF;color:#241E1A;font:inherit;font-size:18px;line-height:1.5;resize:none}#try textarea:focus{outline:none;border-color:#A94B27;box-shadow:0 0 0 4px rgba(169,75,39,.16)}#try .t-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}#try .t-grid .t-pick{min-height:56px;padding:10px 14px;font-size:16px}#try .t-pv{flex:none;min-height:44px;padding:0 16px;border:1.5px solid #CDBBA6;border-radius:12px;background:#FFF;color:#241E1A;font-size:16px;font-weight:700;cursor:pointer}#try .t-pv[hidden]{display:none}#try .t-say.t-hid b{display:none}#try .t-say.t-hid.see b{display:block}#try .t-say.t-hid em{font-size:20px;font-weight:800;color:#241E1A;margin:0;padding:7px 0}#try .t-say.t-hid.see em{font-size:15px;color:#5F534A;padding:7px 0 0}#try .t-half{display:grid;grid-template-columns:1fr 1fr;gap:10px}#try .t-half .b2{font-size:16px;padding:8px 10px}#try .t-sm{font-size:15px;color:#5F534A}'
+ '#try .t-ask{background:#F3ECE1;border-radius:18px;padding:22px;margin:12px 0 18px}#try .t-ask span{display:block;font-size:15px;font-weight:700;color:#5F534A;margin-bottom:4px}#try .t-ask b{display:block;font-size:23px;font-weight:800;line-height:1.5}'
+ '#try .t-say{background:#FFF;border:2px solid #D9CBB9;border-radius:18px;padding:20px 22px;margin:12px 0 18px;transition:border-color .2s ease,box-shadow .2s ease}#try .t-say em{display:block;font-style:normal;font-size:15px;font-weight:700;color:#5F534A;margin-bottom:6px}#try .t-say b{display:block;font-size:21px;font-weight:800;line-height:1.55;padding:5px 0}'
+ '#try .live{border-color:#A94B27;box-shadow:0 0 0 5px rgba(169,75,39,.16)}'
+ '#try .t-act:has(>:only-child){position:sticky;bottom:0;margin-bottom:-32px;padding-bottom:24px;background:linear-gradient(rgba(251,248,243,0),#FBF8F3 18px)}#try .t-act{margin-top:auto;padding-top:20px;display:flex;flex-direction:column;gap:10px}'
+ '#try button.b1,#try a.b1,#try button.b2{display:flex;align-items:center;justify-content:center;width:100%;min-height:58px;padding:8px 20px;border-radius:14px;font-family:inherit;font-size:18px;font-weight:700;line-height:1.4;text-decoration:none;cursor:pointer}'
+ '#try .b1{background:#241E1A;color:#FFF;border:0}#try .b1:hover{background:#3A302A;color:#FFF}#try .b1.go{background:#A94B27}#try .b1.go:hover{background:#8E3F22}#try .b2{background:#FFF;color:#241E1A;border:1.5px solid #CDBBA6}'
+ '#try button:focus-visible,#try a:focus-visible{outline:3px solid #A94B27;outline-offset:3px}'
+ '#try .t-list{display:grid;gap:12px;margin-top:12px}#try .t-pick{width:100%;text-align:left;min-height:64px;padding:16px 20px;border:2px solid #E0D2C0;border-radius:16px;background:#FFF;color:#241E1A;font-family:inherit;font-size:18px;font-weight:700;line-height:1.5;cursor:pointer}#try .t-pick small{display:block;font-size:15px;font-weight:700;color:#A94B27}#try .t-pick.on{border-color:#A94B27;background:#FBF0E8}#try .t-pick[disabled]{cursor:default}'
+ '#try .t-note{background:#FBF0E8;border-radius:16px;padding:18px 20px;margin:16px 0 0;font-weight:700}'
+ '#try .t-lv{display:flex;gap:6px;align-items:center;justify-content:center;height:56px;margin:4px 0}#try .t-lv i{width:8px;height:8px;border-radius:4px;background:#A94B27;transition:height .08s linear}'
+ '#try .t-br{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;min-height:330px}#try .t-ball{width:320px;max-width:100%;height:300px;position:relative}#try .t-ball canvas{position:absolute;inset:0;width:100%;height:100%}#try .t-ball span{position:absolute;left:0;right:0;top:47%;transform:translateY(-50%);text-align:center;font-size:22px;font-weight:800;line-height:1.3;color:#FFF;text-shadow:0 1px 6px rgba(80,25,5,.55)}#try .t-ball span small{display:block;font-size:34px}#try .t-far{width:100%;height:160px;margin:0;position:relative}#try .t-far canvas{width:100%;height:100%;display:block}#try .t-sl{perspective:900px}#try .t-fly{position:fixed;z-index:5;margin:0;pointer-events:none;border:2px solid #A94B27;border-radius:14px;background:#FFF;display:flex;align-items:center;padding:8px 18px;font-size:17px;font-weight:800;line-height:1.5}'
+ '#try .t-ppl{flex:1 1 0;min-height:0;max-height:250px;margin:0 -20px;position:relative;overflow:hidden}#try .t-ppl.on{min-height:120px}#try .t-ppl canvas{position:absolute;inset:0;width:100%;height:100%;display:block}'
+ '#try .t-dot{display:flex;gap:12px}#try .t-dot i{width:16px;height:16px;border-radius:50%;border:2px solid #A94B27}#try .t-dot i.on{background:#A94B27}'
+ '#try .t-slot{border:2px dashed #CDBBA6;border-radius:14px;padding:6px 18px;margin-top:8px}#try .t-slot b:empty{display:none}#try .t-slot.ok{padding:10px 18px}#try .t-slot+.t-ar{display:none}#try .t-slot.ok+.t-ar{display:block}#try .t-ar+.t-slot.ok{margin-top:0}#try .t-pc{gap:10px}#try .t-pc .t-pick{font-size:17px;padding:11px 18px;min-height:52px}#try .t-slot.now{border-color:#A94B27;background:#FFF}#try .t-slot.ok{border:2px solid #A94B27;background:#FBF0E8}#try .t-slot span{display:block;font-size:15px;font-weight:700;color:#A94B27}#try .t-slot b{font-size:18px;font-weight:800;line-height:1.5}#try .t-ar{text-align:center;color:#A94B27;font-weight:800;line-height:1.5}'
+ '#try .t-two{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:8px 0 18px}#try .t-num{border-top:1px solid #D9CBB9;border-bottom:1px solid #D9CBB9;padding:14px 0;margin:0 0 20px}#try .t-num b{font-size:21px;font-weight:800}#try .t-num span{display:block;font-size:15px;color:#5F534A}'
+ '@media(max-width:340px){#try .t-top{gap:8px;padding:12px 14px}#try .t-seg{gap:4px}#try .t-pv,#try .t-x{padding:0 10px}#try .t-in{padding-left:16px;padding-right:16px}#try .t-grid{grid-template-columns:1fr}}@media(min-width:700px){#try .t-in{padding-top:36px}}@media(max-height:660px){#try .t-ball{height:205px}#try .t-br{min-height:230px;gap:4px}#try .t-far{height:112px}}@media(prefers-reduced-motion:reduce){#try .t-seg i,#try .t-lv i{transition:none}}';

function fresh(p) { return { p: p, t: '', q: null, own: false, feel: '', rec: [null, null, null], on: [null, null, null], mode: null, better: '', last: false }; }
var ST = fresh(0), prev = null, seq = 0, live = null;
var stream = null, ctx = null, an = null, timers = [], raf = 0, step = 0, dead = false, prevFocus = d.activeElement, pushed = false, player = null;
var root = d.createElement('div'); root.id = 'try'; root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-label', '2분 말하기 체험');
root.innerHTML = '<style>' + CSS + '</style><div class="t-top"><button type="button" class="t-pv" hidden>이전</button><div class="t-seg" role="img" aria-label="진행 정도">' + '<i></i>'.repeat(6) + '</div><button type="button" class="t-x">닫기</button></div><div class="t-body"><div class="t-in"></div></div>';
d.body.appendChild(root);
var box = root.querySelector('.t-in'), scr = root.querySelector('.t-body'), oldOv = d.documentElement.style.overflow; d.documentElement.style.overflow = 'hidden';
var esc = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
var later = function (f, ms) { var t = setTimeout(function () { if (!dead) f(); }, ms); timers.push(t); return t; };
var clear = function () { timers.forEach(clearTimeout); timers = []; cancelAnimationFrame(raf); };
var $ = function (q) { return box.querySelector(q); };
/* ---- 3D 움직임 (라이브러리 없이 캔버스에 직접 그림) ---- */
var calm = !!(window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches);
function canvas3d(el, draw) {
  var c = d.createElement('canvas'), g = c.getContext('2d'), w = 0, h = 0, k = Math.min(2, window.devicePixelRatio || 1), t0 = performance.now(); c.setAttribute('aria-hidden', 'true'); el.insertBefore(c, el.firstChild);
  (function f() {
    if (dead || !c.isConnected) return;
    if (c.clientWidth !== w || c.clientHeight !== h) { w = c.clientWidth; h = c.clientHeight; c.width = w * k; c.height = h * k; }
    g.setTransform(k, 0, 0, k, 0, 0); g.clearRect(0, 0, w, h); draw(g, w, h, (performance.now() - t0) / 1000); requestAnimationFrame(f);
  })();
}
function ball(g, x, y, r) {
  var m = g.createRadialGradient(x - r * .38, y - r * .45, r * .05, x, y, r);
  m.addColorStop(0, '#F6C9AE'); m.addColorStop(.35, '#D07A50'); m.addColorStop(.78, '#A94B27'); m.addColorStop(1, '#7A3218');
  g.fillStyle = m; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
  g.fillStyle = 'rgba(255,255,255,.35)'; g.beginPath(); g.ellipse(x - r * .36, y - r * .56, r * .2, r * .1, -.6, 0, 7); g.fill();
}
/* 숨 공: 들이쉴 때 둘레의 공기가 모여들고, 내쉴 때 멀리 퍼져 나간다 */
function breathScene(el, st) {
  var P = []; for (var i = 0; i < 54; i++) { var u = ((i * .618034) % 1) * 6.2832, v = Math.acos(1 - 2 * (i + .5) / 54); P.push([Math.sin(v) * Math.cos(u), Math.cos(v) * .8, Math.sin(v) * Math.sin(u), (i * .37) % 1]); }
  canvas3d(el, function (g, w, h, t) {
    var q = st.at ? Math.min(1, (performance.now() - st.at) / st.ms) : 0, e = q * q * (3 - 2 * q), s = st.dir > 0 ? .5 + .5 * e : st.dir < 0 ? 1 - .5 * e : .5, R = Math.min(w, h) * .36, r = R * s, x = w / 2, y = h * .47, a = calm ? 0 : t * .35;
    var sh = g.createRadialGradient(x, 0, 0, x, 0, r * 1.05); sh.addColorStop(0, 'rgba(90,40,15,.30)'); sh.addColorStop(1, 'rgba(90,40,15,0)');
    g.save(); g.translate(0, h * .93); g.scale(1, .16); g.fillStyle = sh; g.beginPath(); g.arc(x, 0, r * 1.05, 0, 7); g.fill(); g.restore();
    var L = P.map(function (p) {
      var f = st.dir ? ((p[3] + (st.dir > 0 ? -1 : 1) * t * .42) % 1 + 1) % 1 : p[3], D = r + 8 + f * R * .75, X = p[0] * Math.cos(a) - p[2] * Math.sin(a), Z = p[0] * Math.sin(a) + p[2] * Math.cos(a), z = 420 / (420 - Z * D);
      return [x + X * D * z, y + p[1] * D * z, Z, (1.6 + 2.2 * (Z + 1)) * z * .8, Math.sin(Math.PI * Math.min(1, f + .12)) * (st.dir ? .85 : .35)];
    });
    function dots(front) { L.forEach(function (o) { if ((o[2] > 0) !== front || (front && Math.hypot(o[0] - x, o[1] - y) < r * .86)) return; g.globalAlpha = Math.max(0, o[4]) * (front ? .9 : .45); g.fillStyle = '#C9683F'; g.beginPath(); g.arc(o[0], o[1], o[3], 0, 7); g.fill(); }); g.globalAlpha = 1; }
    dots(false); ball(g, x, y, r); dots(true);
  });
}
/* 목소리 던지기: 앞사람 → 건너편 → 맨 뒤. 소리가 클수록 공이 멀리 간다. 마이크가 없으면 저절로 보여 준다 */
function farScene(el, lev) {
  var far = 0, N = ['앞사람', '건너편', '맨 뒤'], AT = [.1, .52, 1.05], rings = [], last = 0;
  canvas3d(el, function (g, w, h, t) {
    var m = Math.min(w, 400), hy = h * .06, gy = h * .97, px = function (q) { return w / 2 + (q - .5) * w * .02; }, py = function (q) { return hy + (gy - hy) / (1 + q * 1.5); }, sc = function (q) { return 1 / (1 + q * 1.5); };
    var L = lev ? lev() : -1, goal = L >= 0 ? L * 1.05 : (calm ? 1.05 : (function (u) { return u < .55 ? Math.sin(u / .55 * 1.5708) * 1.05 : u < .8 ? 1.05 : 0; })((t % 2.6) / 2.6));
    far += (goal - far) * (goal > far ? .22 : L >= 0 ? .04 : .2);
    var fl = g.createLinearGradient(0, hy, 0, gy); fl.addColorStop(0, 'rgba(233,201,182,.15)'); fl.addColorStop(1, 'rgba(233,201,182,.75)');
    var W = function (q) { return m * .54 * sc(q); };
    g.fillStyle = fl; g.beginPath(); g.moveTo(w / 2 - W(0), gy); g.lineTo(w / 2 + W(0), gy); g.lineTo(w / 2 + W(1.4), py(1.4)); g.lineTo(w / 2 - W(1.4), py(1.4)); g.fill();
    for (var i = 2; i >= 0; i--) {
      var q = AT[i], S = sc(q), on = far > q - .06, x = w / 2, y = py(q);
      g.lineWidth = Math.max(1.5, 5 * S); g.strokeStyle = on ? '#A94B27' : '#CDBBA6'; g.fillStyle = on ? 'rgba(169,75,39,.22)' : 'rgba(255,255,255,.65)'; g.beginPath(); g.ellipse(x, y, m * .21 * S, m * .055 * S, 0, 0, 7); g.fill(); g.stroke();
      g.font = '800 ' + Math.round(13 + 4 * S) + 'px "Pretendard Variable",Pretendard,"Apple SD Gothic Neo","Noto Sans KR",sans-serif'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillStyle = on ? '#8E3F22' : '#5F534A'; g.fillText(N[i], x + m * .21 * S + 12, y);
    }
    if (far > .08 && t - last > .28) { rings.push([t, far]); last = t; }
    rings = rings.filter(function (r) { return t - r[0] < 1; }); rings.forEach(function (r) { var u = t - r[0], q = u * r[1], S = sc(q); g.globalAlpha = (1 - u) * .7; g.strokeStyle = '#A94B27'; g.lineWidth = 3 * S + .5; g.beginPath(); g.ellipse(w / 2, py(q) - 20 * S, m * .11 * S * (1 + u), h * .2 * S * (1 + u), 0, 3.5, 5.93); g.stroke(); }); g.globalAlpha = 1;
    var S2 = sc(far), bx = px(far), by = py(far), br = h * .16 * S2, up = Math.sin(Math.min(1, far) * 3.1416) * h * .1;
    g.fillStyle = 'rgba(90,40,15,.25)'; g.beginPath(); g.ellipse(bx, by, br * 1.05, br * .32, 0, 0, 7); g.fill(); ball(g, bx, by - br - up, br);
  });
}
/* 고른 문장이 떠올라 자리에 꽂힌다 */
function fly(from, to, text, done) {
  if (calm) { done(); return; }
  var a = from.getBoundingClientRect(), b = to.getBoundingClientRect(), e = d.createElement('div'); e.className = 't-fly'; e.textContent = text; e.style.cssText = 'left:' + a.left + 'px;top:' + a.top + 'px;width:' + a.width + 'px;min-height:' + a.height + 'px'; root.appendChild(e);
  var t0 = performance.now(); (function f() {
    if (dead) return; var u = Math.min(1, (performance.now() - t0) / 520), k = u * u * (3 - 2 * u), up = Math.sin(u * Math.PI);
    e.style.transform = 'perspective(700px) translate3d(0,' + ((b.top - a.top) * k).toFixed(1) + 'px,' + (up * 55).toFixed(1) + 'px) rotateX(' + (-32 * up).toFixed(1) + 'deg) rotateY(' + (5 * up).toFixed(1) + 'deg)'; e.style.boxShadow = '0 ' + (30 * up).toFixed(0) + 'px ' + (44 * up).toFixed(0) + 'px rgba(70,30,10,' + (.32 * up).toFixed(2) + ')';
    if (u < 1) requestAnimationFrame(f); else { e.remove(); done(); }
  })();
}
function log(n) { try { if (window.wcs && window.wcs.event) window.wcs.event('try', n); } catch (e) {} }

function close(back) {
  if (dead) return; dead = true; clear(); if (player) player.pause();
  try { if (stream) stream.getTracks().forEach(function (t) { t.stop(); }); } catch (e) {}
  try { if (ctx) ctx.close(); } catch (e) {}
  ST.rec.forEach(function (u) { if (u) URL.revokeObjectURL(u); });
  d.removeEventListener('keydown', key); window.removeEventListener('popstate', pop);
  root.remove(); d.documentElement.style.overflow = oldOv;
  if (pushed && back !== false) { try { history.back(); } catch (e) {} }
  if (prevFocus && prevFocus.focus) try { prevFocus.focus({ preventScroll: true }); } catch (e) {}
}
/* 휴대폰의 뒤로 가기: 바로 앞 화면으로 간다. 앞 화면이 없으면 닫는다 */
function pop() { if (!prev) { pushed = false; close(false); return; } try { history.pushState({ t: 1 }, ''); } catch (e) { pushed = false; } prev(); }
function key(e) {
  if (e.key === 'Escape') { e.preventDefault(); close(); return; }
  if (e.key !== 'Tab') return;
  var f = [].slice.call(root.querySelectorAll('button:not([disabled]),a[href],textarea')).filter(function (x) { return x.offsetParent; }); if (!f.length) return;
  if (e.shiftKey && d.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
  else if (!e.shiftKey && d.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
}
d.addEventListener('keydown', key);
root.querySelector('.t-x').addEventListener('click', function () { close(); });
root.querySelector('.t-pv').addEventListener('click', function () { if (prev) prev(); });
try { history.pushState({ t: 1 }, ''); pushed = true; window.addEventListener('popstate', pop); } catch (e) {}

function show(n, html, back) {
  clear(); seq++; prev = back || null; root.querySelector('.t-pv').hidden = !prev; box.removeEventListener('click', cmp); if (player) { player.pause(); player = null; }
  if (live) { live.onstop = null; try { live.stop(); } catch (e) {} live = null; if (stream) stream.getTracks().forEach(function (t) { t.enabled = false; }); }
  [].forEach.call(root.querySelectorAll('.t-fly'), function (x) { x.remove(); }); step = n; box.innerHTML = html; scr.scrollTop = 0;
  [].forEach.call(root.querySelectorAll('.t-seg i'), function (x, i) { x.classList.toggle('on', i < n); });
  var h = $('h2'); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); }
}
function on(q, f) { var e = $(q); if (e) e.addEventListener('click', f); }

/* 0 고민 고르기 */
function pick() {
  show(0, '<h2>어떤 순간이 가장 어려우세요?</h2><p class="t-sub">하나를 누르면 바로 시작합니다. 2분이면 됩니다.</p><div class="t-list">' + (saved().length ? '<button type="button" class="t-pick" data-bk="1"><small>면접이나 발표 직전에</small>내가 쓴 대답 다시 보기</button>' : '') + D.map(function (x, i) { return '<button type="button" class="t-pick" data-i="' + i + '"><small>' + x.tag + '</small>' + x.name + '</button>'; }).join('') + '<button type="button" class="t-pick" data-my="1"><small>여기에 없나요?</small>내 상황 직접 쓰기</button>' + '</div>');
  box.querySelector('.t-list').addEventListener('click', function (e) { var b = e.target.closest('button'); if (b && b.dataset.my) own(); else if (b && b.dataset.bk) book(); else if (b) { ST.p = +b.dataset.i; ST.t = dayOf(ST.p); first(); } });
}
/* 같은 고민의 다른 상황 */
function more() {
  var g = D[ST.p], n = g.list.filter(function (t) { return DONE[t[0]]; }).length;
  show(0, '<p class="t-k">' + g.tag + '</p><h2>어떤 상황을<br>해 볼까요?</h2>' + (n ? '<p class="t-sub">' + g.list.length + '가지 중 ' + n + '가지를 해 봤습니다.</p>' : '') + '<div class="t-list">' + g.list.map(function (t) { return '<button type="button" class="t-pick" data-t="' + t[0] + '">' + t[2] + (DONE[t[0]] ? '<small>해 봤어요</small>' : '') + '</button>'; }).join('') + '<button type="button" class="t-pick" data-my="1"><small>여기에 없나요?</small>내 상황 직접 쓰기</button>' + '</div>', pick);
  $('.t-list').addEventListener('click', function (e) { var b = e.target.closest('button'); if (b && b.dataset.my) own(); else if (b) { ST.t = b.dataset.t; first(); } });
}
/* 내가 쓴 대답 모음: 진짜 그 순간 직전에 다시 보고, 보지 않고 한 번 더 말한다 */
function saved() { return Object.keys(MINE).filter(function (k) { return (MINE[k] || []).join('') && (k === 'my' ? MYQ.ask && KIND[MYQ.kind] : TALK.T.some(function (t) { return t[0] === k; })); }); }
function set(k) { if (k === 'my') { ST = fresh(KIND[MYQ.kind][2]); ST.q = MYQ; } else { ST = fresh(Math.max(0, TALK.G.map(function (g) { return g[0]; }).indexOf(k[0]))); ST.t = k; ST.own = true; } }
function book() {
  var L = saved(); if (!L.length) { pick(); return; }
  show(0, '<h2>내가 쓴 대답</h2><p class="t-sub">이 기기에만 저장돼 있습니다.</p>' + L.map(function (k) { set(k); var x = X(); return '<div class="t-say" style="margin:0 0 14px;padding:16px 20px"><em>"' + esc(x.ask) + '"</em>' + x.say.map(function (z) { return '<b style="font-size:18px;padding:3px 0">' + esc(z) + '</b>'; }).join('') + '<div class="t-half" style="margin-top:12px"><button type="button" class="b1" data-go="' + k + '" style="min-height:50px;font-size:16px;padding:8px 10px">보지 않고 말하기</button><button type="button" class="b2" data-ed="' + k + '" style="min-height:50px">고치기</button></div></div>'; }).join('') + '<div class="t-act" style="padding-top:6px"><button type="button" class="b2 a">다른 상황 하기</button><button type="button" class="b2 z">모두 지우기</button></div>', pick);
  var z = 0; on('.a', pick); on('.z', function () { if (!z++) { $('.z').textContent = '한 번 더 누르면 모두 지워집니다'; return; } MINE = {}; MYQ = {}; save('baeuda-mine', MINE); save('baeuda-my', MYQ); pick(); });
  [].forEach.call(box.querySelectorAll('[data-go],[data-ed]'), function (b) { b.addEventListener('click', function () { set(b.dataset.go || b.dataset.ed); ST.book = true; if (b.dataset.ed) write(); else { ST.mode = navigator.mediaDevices && window.MediaRecorder ? 'rec' : 'say'; talk(2); } }); });
}
/* 내 상황 직접 쓰기: 듣게 될 말과 말의 종류만 고르면 같은 순서로 연습한다 */
function own() {
  var g = ST.p, kind = typeof MYQ.kind === 'number' ? MYQ.kind : -1;
  show(0, '<h2>내 상황으로<br>연습하기</h2><label>1. 상대가 하는 말이나 질문<textarea class="q" rows="2" maxlength="80" placeholder="예: 이 일은 왜 늦어졌나요?">' + esc(MYQ.ask || '') + '</textarea></label><p style="font-weight:800;margin:20px 0 0">2. 내가 해야 하는 말</p><div class="t-grid">' + KIND.map(function (k, i) { return '<button type="button" class="t-pick' + (i === kind ? ' on' : '') + '" aria-pressed="' + (i === kind) + '" data-i="' + i + '">' + k[0] + '</button>'; }).join('') + '</div><p class="t-w" role="status" style="font-weight:700;color:#A94B27;margin:14px 0 0"></p><div class="t-act"><button type="button" class="b1 a">시작하기</button></div>', pick);
  $('.t-grid').addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; kind = +b.dataset.i; [].forEach.call(box.querySelectorAll('.t-pick'), function (q) { q.classList.toggle('on', q === b); q.setAttribute('aria-pressed', q === b); }); $('.t-w').textContent = ''; });
  on('.a', function () {
    var a = $('.q').value.trim().replace(/^["“]+|["”]+$/g, ''); if (!a) { $('.t-w').textContent = '1번에 상대가 하는 말을 적어 주세요.'; $('.q').focus(); return; } if (kind < 0) { $('.t-w').textContent = '2번에서 하나를 골라 주세요.'; return; }
    if (MYQ.ask !== a || MYQ.kind !== kind) { delete MINE.my; save('baeuda-mine', MINE); } MYQ = { ask: a, kind: kind }; save('baeuda-my', MYQ); ST = fresh(KIND[kind][2]); ST.q = MYQ; first();
  });
}
var ask = function () { var x = X(); return '<div class="t-ask"><span>' + x.who + '</span><b>"' + esc(x.ask) + '"</b></div>'; };

/* 1 지금 그대로 말하기 */
function first(msg) {
  log('start');
  var can = !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder);
  show(1, '<p class="t-k">' + X().name + '</p><h2>지금 그대로<br>한 번 대답해 보세요</h2><p class="t-sub">말이 안 나와도 괜찮습니다.' + (ST.p === 2 ? '<br>아이와 함께 해 보세요.' : '') + '</p>' + ask() + (msg ? '' : '<div class="t-ppl"></div>')
    + (msg ? '<div class="t-note" role="status">' + msg + '</div>' : '')
    + '<div class="t-act">' + (can ? '<button type="button" class="b1 a">마이크 켜고 말하기</button><button type="button" class="b2 b">녹음 없이 해 보기</button><p class="t-sm" style="margin:4px 0 0">목소리는 이 기기 안에만 있고, 창을 닫으면 지워집니다.</p>' : '<button type="button" class="b1 b">소리 내어 말하기</button><p class="t-sm" style="margin:4px 0 0">지금 화면에서는 녹음할 수 없습니다. 크롬이나 사파리에서 열면 내 목소리를 비교해 들을 수 있습니다.</p>') + '</div>', ST.q ? own : more);
  if (!msg) people(null);
  on('.a', function () { ST.mode = 'rec'; talk(0); });
  on('.b', function () { ST.mode = 'say'; talk(0); });
}

/* 3D 인물: 내가 말하면 듣는 사람이 고개를 끄덕인다. 그림 파일을 못 받으면 없이 진행한다 */
function people(lev) {
  var base = window.BAEUDA_BASE, h = $('.t-ppl'), x = X(); if (!h || innerHeight < 660) return;
  function go() { if (dead || !h.isConnected || !window.S3) return; try { S3.init(); if (!S3.ok) return; S3.rel(x.id[0]); S3.bg([.984, .973, .953]); h.classList.add('on'); S3.show(h, TS.live(TS.kind([x.id]), lev)); } catch (e) { h.classList.remove('on'); } }
  if (window.S3) { go(); return; } if (!base) return;
  if (!window.BAEUDA_CAST) window.BAEUDA_CAST = new Promise(function (ok, no) { var c = d.createElement('script'); c.src = base + 'cast.js'; c.onload = ok; c.onerror = no; d.head.appendChild(c); });
  window.BAEUDA_CAST.then(go, function () {});
}

/* 말하기 (녹음 또는 소리만) */
function talk(k) {
  var x = X(), n = [1, 5, 6][k], back = k === 2 ? (ST.book ? book : result) : k ? made : first, go = k === 2 ? result2 : k ? compare : breath;
  var sentence = k === 2 ? '<div class="t-say live t-hid" style="margin:4px 0 8px;padding:12px 20px">' + x.say.map(function (s, i) { return '<em>' + (i + 1) + '. ' + x.part[i] + '</em><b>' + esc(s) + '</b>'; }).join('') + '</div><button type="button" class="b2 h" style="min-height:48px">막히면 문장 보기</button>'
    : '<div class="t-say live" style="margin:4px 0 8px;padding:14px 20px"><em>소리 내어 말할 문장</em>' + x.say.map(function (s) { return '<b>' + esc(s) + '</b>'; }).join('') + '</div>';
  if (ST.mode === 'rec' && !(stream && stream.active)) {
    show(n, '<p class="t-k">마이크</p><h2>"허용"을 눌러 주세요</h2><p class="t-sub">마이크를 써도 되는지 묻는 창이 나옵니다. 이미 허용했다면 바로 넘어갑니다.</p><div class="t-act"><button type="button" class="b2 b">녹음 없이 해 보기</button></div>', back);
    on('.b', function () { ST.mode = 'say'; talk(k); });
    var my = seq; navigator.mediaDevices.getUserMedia({ audio: true }).then(function (s) {
      if (dead || my !== seq) { s.getTracks().forEach(function (t) { t.stop(); }); return; }
      stream = s;
      try {
        var AC = window.AudioContext || window.webkitAudioContext; ctx = new AC(); if (ctx.resume) ctx.resume();
        var bp = ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 900; bp.Q.value = .5;
        an = ctx.createAnalyser(); an.fftSize = 2048; ctx.createMediaStreamSource(s).connect(bp); bp.connect(an);
      } catch (e) { an = null; }
      talk(k);
    }).catch(function () { if (dead || my !== seq) return; ST.mode = 'say'; if (k) talk(k); else first('마이크를 쓸 수 없습니다. 녹음 없이 해도 끝까지 할 수 있습니다.'); });
    return;
  }
  show(n, '<p class="t-k">' + (k ? '말' : '시작') + '</p><h2>' + (k === 2 ? '순서만 보고<br>말해 보세요' : k ? '맨 뒤까지 들리게<br>말해 보세요' : '지금 말하세요') + '</h2>'
    + (k ? sentence : '<div class="t-ask live"><span>' + x.who + '</span><b>"' + esc(x.ask) + '"</b></div><p class="t-sub">떠오르는 대로 한두 문장이면 됩니다.</p><div class="t-ppl"></div>')
    + (k ? '<div class="t-far"></div>' : ST.mode === 'rec' ? '<div class="t-lv" aria-hidden="true">' + '<i></i>'.repeat(9) + '</div>' : '') + '<div class="t-act"><button type="button" class="b1 a">다 말했어요</button></div>', back);
  on('.h', function () { ST.peek = true; $('.t-hid').classList.add('see'); $('.h').remove(); });
  if (k === 2) ST.peek = false;
  var lv = 0; if (!k) people(function () { return ST.mode === 'rec' && an ? lv : .5; }); if (k) farScene($('.t-far'), ST.mode === 'rec' && an ? function () { return lv; } : null);
  /* 앞 화면의 버튼과 같은 자리라서, 급하게 두 번 누른 것은 세지 않는다 */
  var born = performance.now(), early = function () { return performance.now() - born < 450; };
  if (ST.mode !== 'rec') { on('.a', function () { if (!early()) go(); }); return; }
  var parts = [], frames = [], t0 = performance.now(), buf = an ? new Float32Array(an.fftSize) : null, bars = [].slice.call(box.querySelectorAll('.t-lv i')), ended = false, mr;
  stream.getTracks().forEach(function (t) { t.enabled = true; });
  try { live = mr = new MediaRecorder(stream); } catch (e) { ST.mode = 'say'; talk(k); return; }
  mr.ondataavailable = function (e) { if (e.data && e.data.size) parts.push(e.data); };
  mr.onstop = function () {
    live = null; if (dead) return;
    if (ST.rec[k]) URL.revokeObjectURL(ST.rec[k]);
    ST.rec[k] = parts.length ? URL.createObjectURL(new Blob(parts, { type: mr.mimeType || 'audio/mp4' })) : null;
    var r = onset(frames); ST.on[k] = r.at;
    stream.getTracks().forEach(function (t) { t.enabled = false; });
    if (r.silent) { quiet(k); return; }
    go();
  };
  mr.start(); t0 = performance.now();
  function tick() {
    if (ended || dead || !an) return; an.getFloatTimeDomainData(buf); var s = 0; for (var i = 0; i < buf.length; i++) s += buf[i] * buf[i];
    var v = Math.sqrt(s / buf.length); frames.push([performance.now() - t0, v]);
    var z = Math.max(0, Math.min(1, Math.log(Math.max(v, .0001) / .005) / Math.log(22))); lv = Math.max(z, lv * .93);
    var h = Math.min(48, 8 + v * 420); bars.forEach(function (b, i) { b.style.height = Math.max(8, h * (1 - Math.abs(i - 4) * .17)) + 'px'; });
    timers.push(setTimeout(tick, 40));
  }
  tick();
  function stop() { if (ended) return; ended = true; clear(); try { mr.stop(); } catch (e) { live = null; go(); } }
  on('.a', function () { if (!early()) stop(); }); later(stop, 60000);
}
/* 첫마디가 나온 때 찾기: 주변 소리보다 뚜렷이 큰 소리가 0.2초 넘게 이어진 곳 */
function onset(f) {
  if (f.length < 12) return { at: null, silent: false };
  var v = f.map(function (x) { return x[1]; }).sort(function (a, b) { return a - b; }), lo = v[Math.floor(v.length * .15)], hi = v[Math.floor(v.length * .95)];
  if (hi < .0025) return { at: null, silent: true };
  if (hi < lo * 3) return { at: null, silent: false };
  var th = Math.max(lo * 2.5, hi * .14);
  for (var i = 0; i < f.length - 6; i++) { var c = 0; for (var j = 0; j < 6; j++) if (f[i + j][1] > th) c++; if (f[i][1] > th && c >= 5) return { at: f[i][0] / 1000, silent: false }; }
  return { at: null, silent: false };
}
function quiet(k) {
  show([1, 5, 6][k], '<h2>소리가 들리지 않았습니다</h2><p class="t-sub">휴대폰을 입 가까이 두고 한 번 더 말해 보세요. 그냥 넘어가도 됩니다.</p><div class="t-act"><button type="button" class="b1 a">다시 말하기</button><button type="button" class="b2 b">다음으로</button></div>', k === 2 ? (ST.book ? book : result) : k ? made : first);
  on('.a', function () { talk(k); }); on('.b', function () { ST.rec[k] = null; if (k === 2) result2(); else if (k) compare(); else breath(); });
}

/* 2 몸 · 숨 3번 (4초 들이쉬고 6초 내쉬기) */
function breath() {
  show(2, '<p class="t-k">몸</p><h2>어깨를 내리고<br>길게 내쉬세요</h2><p class="t-sub">공이 커지면 들이쉬고, 작아지면 내쉽니다.<br>세 번이면 됩니다.</p><div class="t-br"><div class="t-ball"><span role="status">준비</span></div><div class="t-dot" aria-hidden="true"><i></i><i></i><i></i></div></div><div class="t-act"><button type="button" class="b2 a">다음으로</button></div>', first);
  var bst = { dir: 0, at: 0, ms: 1 }, lab = $('.t-ball span'), dots = box.querySelectorAll('.t-dot i'), n = 0;
  breathScene($('.t-ball'), bst);
  function count(word, sec, next) { var s = sec; (function c() { lab.innerHTML = word + '<small>' + s + '</small>'; if (s-- > 1) later(c, 1000); else later(next, 1000); })(); }
  function round() {
    if (n === 3) { bst.dir = 0; lab.textContent = '잘하셨어요'; var b = $('.a'); b.className = 'b1 a'; later(mind, 1500); return; }
    bst.dir = 1; bst.at = performance.now(); bst.ms = 4000;
    count('들이쉬기', 4, function () { bst.dir = -1; bst.at = performance.now(); bst.ms = 6000; count('내쉬기', 6, function () { dots[n].classList.add('on'); n++; round(); }); });
  }
  on('.a', mind); later(round, 1200);
}

/* 3 마음 */
function mind() {
  var x = X();
  show(3, '<p class="t-k">마음</p><h2>지금 마음과 가장<br>가까운 것을 눌러 보세요</h2><div class="t-list">' + x.feel.map(function (f, i) { return '<button type="button" class="t-pick" data-i="' + i + '">' + f[0] + '</button>'; }).join('') + '</div><div class="t-r" role="status"></div><div class="t-act"></div>', breath);
  $('.t-list').addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return; var f = x.feel[+b.dataset.i]; ST.feel = f[0];
    [].forEach.call(box.querySelectorAll('.t-pick'), function (q) { q.classList.toggle('on', q === b); });
    $('.t-r').innerHTML = '<div class="t-note">' + f[1] + '</div>';
    if (!$('.t-act .b1')) { $('.t-act').innerHTML = '<button type="button" class="b1 a">다음으로</button>'; on('.a', ST.q ? write : build); }
    $('.t-act').scrollIntoView({ block: 'end' });
  });
}

/* 4 말 · 순서 맞추기 */
function made() { if (ST.q || ST.own) write(); else build(); }
function build() {
  ST.own = false; var x = X(), at = 0, landed = 0;
  show(4, '<p class="t-k">말</p><h2>순서대로 눌러 보세요</h2><div class="t-ask" style="padding:10px 18px;margin:0 0 14px"><span style="margin:0">' + x.who + '</span><b style="font-size:18px">"' + x.ask + '"</b></div><div class="t-sl">'
    + x.part.map(function (p, i) { return (i ? '<div class="t-ar" aria-hidden="true">↓</div>' : '') + '<div class="t-slot"><span>' + p + '</span><b></b></div>'; }).join('') + '</div><p class="t-h" role="status" style="font-weight:700;margin:14px 0 0"></p><div class="t-list t-pc">'
    + (x.id.charCodeAt(x.id.length - 1) % 2 ? [2, 0, 1] : [1, 2, 0]).map(function (i) { return '<button type="button" class="t-pick" data-i="' + i + '">' + x.say[i] + '</button>'; }).join('') + '</div><div class="t-act"></div>', mind);
  var my = seq, sl = box.querySelectorAll('.t-slot'), h = $('.t-h'), pc = $('.t-pc');
  function now() { [].forEach.call(sl, function (s, i) { s.classList.toggle('now', i === at); }); h.textContent = x.hint[at] || ''; }
  now();
  pc.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    if (+b.dataset.i !== at) { h.textContent = '조금 뒤에 나오는 말입니다. ' + x.hint[at].split('. ')[0] + '.'; return; }
    var slot = sl[at], word = x.say[at]; b.disabled = true; b.style.visibility = 'hidden'; at++; if (at < 3) now();
    fly(b, slot, word, function () {
    if (my !== seq) return;
    slot.className = 't-slot ok'; slot.querySelector('b').textContent = word; landed++;
    if (landed < 3) return;
    pc.remove(); [].forEach.call(sl, function (q) { q.classList.remove('now'); }); h.textContent = '대답이 완성됐습니다.'; $('.t-act').innerHTML = '<button type="button" class="b1 a">이 대답으로 말하기</button><button type="button" class="b2 b">내 이야기로 바꾸기</button>'; on('.a', function () { talk(1); }); on('.b', write); $('.a').focus({ preventScroll: true });
    });
  });
}

/* 4-2 내 이야기로 바꾸기: 순서는 그대로 두고 내용만 내 것으로 쓴다 */
function write() {
  var x = X(), q = !!ST.q, key = q ? 'my' : x.id;
  show(4, '<p class="t-k">말</p><h2>' + (q ? '순서대로<br>한 문장씩 써 보세요' : '내 이야기로<br>바꿔 보세요') + '</h2><div class="t-ask" style="padding:10px 18px;margin:0"><span style="margin:0">' + x.who + '</span><b style="font-size:18px">"' + esc(x.ask) + '"</b></div>'
    + x.order.map(function (p, i) { return '<label>' + (i + 1) + '. ' + p + '<small>예 · ' + x.sample[i] + '</small><textarea rows="2" maxlength="90" data-i="' + i + '">' + esc(x.mine[i] || '') + '</textarea></label>'; }).join('')
    + '<p class="t-w" role="status" style="font-weight:700;color:#A94B27;margin:14px 0 0"></p><p class="t-sm" style="margin:0">' + (q ? '첫 문장만 써도 됩니다.' : '비워 둔 칸에는 예시 문장을 넣어 드립니다.') + ' 쓴 글은 이 기기에만 저장됩니다.</p><div class="t-act"><button type="button" class="b1 a">이 대답으로 말하기</button></div>', ST.book ? book : q ? mind : build);
  var f = [].slice.call(box.querySelectorAll('textarea'));
  function keep() { MINE[key] = f.map(function (t) { return t.value.trim().replace(/\s+/g, ' '); }); save('baeuda-mine', MINE); }
  f.forEach(function (t) { t.addEventListener('input', keep); });
  on('.a', function () { keep(); if (!MINE[key].join('')) { $('.t-w').textContent = '한 칸만이라도 내 말로 적어 주세요.'; f[0].focus(); return; } ST.own = true; if (!ST.mode) ST.mode = navigator.mediaDevices && window.MediaRecorder ? 'rec' : 'say'; talk(1); });
}

/* 6 비교하고 고르기 */
function compare() {
  try { if (stream) stream.getTracks().forEach(function (t) { t.stop(); }); stream = null; if (ctx) ctx.close(); ctx = null; an = null; } catch (e) {}
  var a = ST.on[0], b = ST.on[1], both = ST.rec[0] && ST.rec[1], num = '';
  if (both && a !== null && b !== null) num = '<div class="t-num"><span>말을 꺼내기까지 걸린 시간</span><b>처음 ' + a.toFixed(1) + '초 → 방금 ' + b.toFixed(1) + '초</b></div>';
  show(6, '<h2>끝까지 해내셨습니다</h2><p class="t-sub">' + (both ? '두 목소리를 차례로 들어 보세요.' : '처음 말할 때와 방금 말할 때를 떠올려 보세요.') + '</p>'
    + (both ? '<div class="t-two"><button type="button" class="b2" data-r="0">처음 듣기</button><button type="button" class="b2" data-r="1">방금 듣기</button></div>' + num : '')
    + '<p style="font-size:20px;font-weight:800;margin:8px 0 0">어느 쪽이 더 편했나요?</p><div class="t-list"><button type="button" class="t-pick" data-c="방금">방금이 더 편했어요</button><button type="button" class="t-pick" data-c="비슷">비슷했어요</button><button type="button" class="t-pick" data-c="처음">처음이 더 편했어요</button></div>', made);
  box.addEventListener('click', cmp);
  log('done');
}
function cmp(e) {
  var b = e.target.closest('button'); if (!b) return;
  if (b.dataset.r) {
    if (player) player.pause(); var all = box.querySelectorAll('[data-r]'); all[0].textContent = '처음 듣기'; all[1].textContent = '방금 듣기';
    var u = ST.rec[+b.dataset.r]; if (b.dataset.pl) { delete b.dataset.pl; return; } delete all[0].dataset.pl; delete all[1].dataset.pl;
    player = new Audio(u); b.dataset.pl = 1; b.textContent = '듣는 중 · 멈추기'; var end = function () { delete b.dataset.pl; b.textContent = +b.dataset.r ? '방금 듣기' : '처음 듣기'; };
    player.onended = end; player.onerror = end; player.play().catch(end); return;
  }
  if (b.dataset.c) { ST.better = b.dataset.c; if (player) player.pause(); box.removeEventListener('click', cmp); result(); }
}

/* 결과 · 오늘 쓸 곳 · 보지 않고 한 번 더 · 상담 */
function result2() { try { if (stream) stream.getTracks().forEach(function (t) { t.stop(); }); stream = null; if (ctx) ctx.close(); ctx = null; an = null; } catch (e) {} ST.last = true; log('nolook'); result(); }
function result() {
  if (ST.t) { DONE[ST.t] = 1; save('baeuda-try', DONE); }
  var x = X(), last = ST.last, t = { '방금': '방금은 몸과 마음을 먼저 풀고, 순서를 정한 뒤 말했습니다.<br>수업에서는 이 순서를 내 실제 상황으로 연습합니다.', '비슷': '한 번으로 달라지지 않는 것은 자연스러운 일입니다.<br>몸·마음·말 중 어디에서 막히는지 찾는 것이 첫 상담에서 하는 일입니다.', '처음': '정해진 문장보다 내 말이 편한 분입니다.<br>수업에서는 내 말을 그대로 살리고 순서만 더합니다.' }[ST.better];
  show(6, '<h2>' + (last ? (ST.peek ? '한 번 더<br>해내셨습니다' : '문장을 보지 않고도<br>말해 보셨습니다') : '오늘 이렇게<br>써 보세요') + '</h2><div class="t-note" style="margin:4px 0 16px;font-size:18px">' + x.use + '</div><div class="t-say" style="margin:0 0 16px;padding:14px 20px"><em>내 대답</em>' + x.say.map(function (z) { return '<b style="font-size:18px;padding:3px 0">' + esc(z) + '</b>'; }).join('') + '</div>' + (last ? '' : '<p>' + t + '</p>') + '<div class="t-act">'
    + (last ? (ST.rec[2] ? '<button type="button" class="b2 l">방금 목소리 듣기</button>' : '') : '<button type="button" class="b1 n">보지 않고 한 번 더</button>') + '<a href="#apply" class="b1 go a">상담 신청하기</a><div class="t-half"><button type="button" class="b2 c">내 대답 복사하기</button><button type="button" class="b2 b">다른 상황 하기</button></div><p class="t-sm" style="margin:4px 0 0">복사한 글을 신청서에 붙여 넣으면 상담이 빨라집니다.</p></div>', last ? null : compare);
  on('.n', function () { talk(2); });
  on('.l', function () { var b = $('.l'); if (player) { player.pause(); player = null; b.textContent = '방금 목소리 듣기'; return; } player = new Audio(ST.rec[2]); b.textContent = '듣는 중 · 멈추기'; var end = function () { player = null; b.textContent = '방금 목소리 듣기'; }; player.onended = end; player.onerror = end; player.play().catch(end); });
  on('.a', function (e) { e.preventDefault(); log('apply'); close(false); if (pushed) { try { history.replaceState(null, '', '#apply'); } catch (z) {} } var s = d.getElementById('apply'); if (s) s.scrollIntoView(); else location.href = (window.BAEUDA_BASE || '') + 'index.html#apply'; });
  on('.b', function () { ST.rec.forEach(function (u) { if (u) URL.revokeObjectURL(u); }); ST = fresh(ST.p); more(); });
  on('.c', function (e) {
    var txt = '[2분 말하기 체험]' + (ST.q ? '' : '\n고민 · ' + D[ST.p].name) + '\n상황 · ' + x.name + '\n들은 말 · ' + x.ask + '\n내 대답 · ' + x.say.join(' ') + (ST.feel ? '\n지금 마음 · ' + ST.feel : '') + (ST.better ? '\n더 편했던 쪽 · ' + ST.better : ''), b = e.target, ok = function () { b.textContent = '복사했습니다'; };
    var old = function () { var a = d.createElement('textarea'); a.value = txt; a.style.cssText = 'position:fixed;opacity:0'; root.appendChild(a); a.select(); try { if (d.execCommand('copy')) ok(); } catch (z) {} a.remove(); };
    try { navigator.clipboard.writeText(txt).then(ok, old); } catch (z) { old(); }
  });
}
if (START === 'my') own();
else if (START === 'book') book();
else if (typeof START === 'string') { ST.p = Math.max(0, TALK.G.map(function (g) { return g[0]; }).indexOf(START[0])); ST.t = START; first(); }
else if (START >= 0) { ST.p = START; ST.t = dayOf(START); first(); } else pick();
}
