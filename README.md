# Capture MusicVideo's Image

복잡한 로직 없이 동영상 전체 길이를 10등분 하여 균등한 간격으로 이미지를 저장하는 코드입니다.

```text
뮤직비디오는 앞부분에 소속사 로고나 인트로, 뒷부분에 크레딧이나 검은 화면이 나오는 경우가 많죠. 이 부분들은 **노이즈(Noise)**가 되어 LLM의 분석을 방해할 수 있습니다.

앞뒤 **30초 마진(Margin)**을 주고, 유효한 구간(Active Region) 내에서만 10등분 하도록 코드를 수정했습니다.
```

### 사전 설치

```bash
pip install opencv-python
```

