import cv2

from libras.detector_mao import DetectorMao
from libras.classificador_libras import dedos_abertos, identificar_letra

cap = cv2.VideoCapture(0)

detector = DetectorMao()

while True:

    ret, frame = cap.read()

    frame, pontos = detector.detectar(frame)

    letra = ""

    if pontos:

        dedos = dedos_abertos(pontos)

        letra = identificar_letra(dedos)

    cv2.putText(
        frame,
        "Letra: " + letra,
        (50,80),
        cv2.FONT_HERSHEY_SIMPLEX,
        2,
        (0,255,0),
        3
    )

    cv2.imshow("Detector Libras", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()