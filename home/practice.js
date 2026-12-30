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
+ '#try .t-five{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-top:16px}#try .t-five .t-pick{text-align:center;padding:0;min-height:72px;font-size:26px;font-weight:800}#try .t-ends{display:flex;justify-content:space-between;font-size:15px;font-weight:700;color:#5F534A;margin-top:8px}'
+ '#try .t-say .t-pk[hidden]{display:none}#try .t-know{background:#FFF;border:2px solid #E0D2C0;border-radius:16px;padding:16px 20px;margin:0 0 16px}#try .t-know b{font-size:16px;color:#A94B27}#try .t-know p{margin:8px 0 0;padding:8px 0 0;border-top:1px solid #E0D2C0;font-weight:700}#try .t-ctx{margin:2px 0 0;padding:10px 18px;border-radius:14px;background:#F3ECE1;font-size:15px;color:#5F534A;line-height:1.5}#try .t-ctx b{display:block;font-size:17px;color:#241E1A}'
+ '#try .t-road{margin:8px 0 0}#try .t-step{border:2px solid #E0D2C0;border-radius:16px;background:#FFF;padding:12px 18px}#try .t-step span{display:block;font-size:15px;font-weight:700;color:#A94B27}#try .t-step b{font-size:19px;font-weight:800}#try .t-step p{margin:2px 0 0;line-height:1.6}#try .t-step.on{border-color:#A94B27;background:#FBF0E8}'
+ '#try .t-cnt{display:flex;align-items:center;justify-content:center;width:112px;height:112px;margin:10px auto;border-radius:50%;background:#A94B27;color:#FFF}#try .t-cnt b{font-size:46px;font-weight:800;line-height:1}#try .t-big{background:#2B2420;color:#FFF;border-radius:18px;padding:22px;margin:4px 0 18px;text-align:center}#try .t-big span{display:block;font-size:15px;font-weight:700;color:#F0B48F}#try .t-big b{font-size:44px;font-weight:800;line-height:1.3}'
+ '#try .t-days{list-style:none;margin:4px 0 0;padding:0;border-top:2px solid #241E1A}#try .t-days li{display:grid;grid-template-columns:30px 44px 1fr;gap:10px;align-items:center;padding:11px 0;border-bottom:1px solid #E0D2C0;line-height:1.45}#try .t-days i{display:flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;border:2px solid #CDBBA6;font-style:normal;font-size:15px;font-weight:800;color:#5F534A}#try .t-days span{font-size:15px;font-weight:700;color:#A94B27}#try .t-days b{font-size:17px;font-weight:700}#try .t-days .ok i{background:#A94B27;border-color:#A94B27;color:#FFF}#try .t-days .now{background:#FBF0E8;margin:0 -12px;padding:11px 12px;border-radius:12px}#try .t-days .now i{border-color:#A94B27;color:#A94B27}'
+ '#try .t-week{display:flex;gap:8px;margin:4px 0 18px}#try .t-week i{flex:1;height:14px;border-radius:7px;background:#E5DACB}#try .t-week i.on{background:#A94B27}'
+ '@media(max-width:340px){#try .t-top{gap:8px;padding:12px 14px}#try .t-seg{gap:4px}#try .t-pv,#try .t-x{padding:0 10px}#try .t-in{padding-left:16px;padding-right:16px}#try .t-grid{grid-template-columns:1fr}}@media(min-width:700px){#try .t-in{padding-top:36px}}@media(max-height:660px){#try .t-ball{height:205px}#try .t-br{min-height:230px;gap:4px}#try .t-far{height:112px}}@media(prefers-reduced-motion:reduce){#try .t-seg i,#try .t-lv i{transition:none}}';

function fresh(p) { return { p: p, t: '', q: null, own: false, feel: '', rec: [null, null, null], on: [null, null, null], mode: null, better: '', last: false }; }
var ST = fresh(0), prev = null, seq = 0, live = null;
var stream = null, ctx = null, an = null, timers = [], raf = 0, step = 0, dead = false, prevFocus = d.activeElement, pushed = false, player = null;
var root = d.createElement('div'); root.id = 'try'; root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-label', '말하기 연습');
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
    + '<div class="t-act">' + (can ? '<button type="button" class="b1 a">마이크 켜고 말하기</button><button type="button" class="b2 b">녹음 없이 해 보기</button><p class="t-sm" style="margin:4px 0 0">목소리는 이 기기 안에만 있고, 창을 닫으면 지워집니다.</p>' : '<button type="button" class="b1 b">소리 내어 말하기</button><p class="t-sm" style="margin:4px 0 0">지금 화면에서는 녹음할 수 없습니다. 크롬이나 사파리에서 열면 내 목소리를 비교해 들을 수 있습니다.</p>') + '</div>', ST.plan ? plan : ST.q ? own : more);
  if (!msg) people(null);
  on('.a', function () { ST.mode = 'rec'; talk(0); });
  on('.b', function () { ST.mode = 'say'; talk(0); });
}

/* 3D 인물: 내가 말하면 듣는 사람이 고개를 끄덕인다. 그림 파일을 못 받으면 없이 진행한다 */
function people(lev, mk) {
  var base = window.BAEUDA_BASE, h = $('.t-ppl'), x = X(); if (!h || innerHeight < 660) return;
  function go() { if (dead || !h.isConnected || !window.S3) return; try { S3.init(); if (!S3.ok) return; S3.rel(x.id[0]); S3.bg([.984, .973, .953]); h.classList.add('on'); S3.show(h, mk ? mk() : TS.live(TS.kind([x.id]), lev)); } catch (e) { h.classList.remove('on'); } }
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
  if (ST.plan && okPlan(PL) && PL.n === 3) tick1();
  var x = X(), last = ST.last, t = { '방금': '방금은 몸과 마음을 먼저 풀고, 순서를 정한 뒤 말했습니다.<br>수업에서는 이 순서를 내 실제 상황으로 연습합니다.', '비슷': '한 번으로 달라지지 않는 것은 자연스러운 일입니다.<br>몸·마음·말 중 어디에서 막히는지 찾는 것이 첫 상담에서 하는 일입니다.', '처음': '정해진 문장보다 내 말이 편한 분입니다.<br>수업에서는 내 말을 그대로 살리고 순서만 더합니다.' }[ST.better];
  show(6, '<h2>' + (last ? (ST.peek ? '한 번 더<br>해내셨습니다' : '문장을 보지 않고도<br>말해 보셨습니다') : '오늘 이렇게<br>써 보세요') + '</h2><div class="t-note" style="margin:4px 0 16px;font-size:18px">' + x.use + '</div><div class="t-say" style="margin:0 0 16px;padding:14px 20px"><em>내 대답</em>' + x.say.map(function (z) { return '<b style="font-size:18px;padding:3px 0">' + esc(z) + '</b>'; }).join('') + '</div>' + (last ? '' : '<p>' + t + '</p>') + '<div class="t-act">'
    + (last ? (ST.rec[2] ? '<button type="button" class="b2 l">방금 목소리 듣기</button>' : '') : '<button type="button" class="b1 n">보지 않고 한 번 더</button>') + '<a href="#apply" class="b1 go a">상담 신청하기</a><div class="t-half"><button type="button" class="b2 c">내 대답 복사하기</button><button type="button" class="b2 b">' + (ST.plan ? '내 계획 보기' : '다른 상황 하기') + '</button></div><p class="t-sm" style="margin:4px 0 0">복사한 글을 신청서에 붙여 넣으면 상담이 빨라집니다.</p></div>', last ? null : compare);
  on('.n', function () { talk(2); });
  on('.l', function () { var b = $('.l'); if (player) { player.pause(); player = null; b.textContent = '방금 목소리 듣기'; return; } player = new Audio(ST.rec[2]); b.textContent = '듣는 중 · 멈추기'; var end = function () { player = null; b.textContent = '방금 목소리 듣기'; }; player.onended = end; player.onerror = end; player.play().catch(end); });
  on('.a', function (e) { e.preventDefault(); log('apply'); close(false); if (pushed) { try { history.replaceState(null, '', '#apply'); } catch (z) {} } var s = d.getElementById('apply'); if (s) s.scrollIntoView(); else location.href = (window.BAEUDA_BASE || '') + 'index.html#apply'; });
  on('.b', function () { var pl = ST.plan; ST.rec.forEach(function (u) { if (u) URL.revokeObjectURL(u); }); ST = fresh(ST.p); if (pl) done1(); else more(); });
  on('.c', function (e) {
    var txt = '[2분 말하기 체험]' + (ST.q ? '' : '\n고민 · ' + D[ST.p].name) + '\n상황 · ' + x.name + '\n들은 말 · ' + x.ask + '\n내 대답 · ' + x.say.join(' ') + (ST.feel ? '\n지금 마음 · ' + ST.feel : '') + (ST.better ? '\n더 편했던 쪽 · ' + ST.better : ''), b = e.target, ok = function () { b.textContent = '복사했습니다'; };
    var old = function () { var a = d.createElement('textarea'); a.value = txt; a.style.cssText = 'position:fixed;opacity:0'; root.appendChild(a); a.select(); try { if (d.execCommand('copy')) ok(); } catch (z) {} a.remove(); };
    try { navigator.clipboard.writeText(txt).then(ok, old); } catch (z) { old(); }
  });
}
if (START === 'my') own();
else if (START === 'book') book();
else if (START === 'plan' || /^p:/.test(START)) openPlan(START);
else if (/^c:/.test(START)) { if (care(START.slice(2))) startCare(START.slice(2)); else cares('wtki'.indexOf(START.slice(2)) < 0 ? undefined : 'wtki'.indexOf(START.slice(2))); }
else if (typeof START === 'string') { ST.p = Math.max(0, TALK.G.map(function (g) { return g[0]; }).indexOf(START[0])); ST.t = START; first(); }
else if (START >= 0) { ST.p = START; ST.t = dayOf(START); first(); } else pick();
}
