// ================= PIN SETUP =================
#define S0 4
#define S1 5
#define S2 8
#define S3 9
#define sensorOut 2

unsigned long red = 0;
unsigned long green = 0;
unsigned long blue = 0;

void setup() {
  pinMode(S0, OUTPUT);
  pinMode(S1, OUTPUT);
  pinMode(S2, OUTPUT);
  pinMode(S3, OUTPUT);
  pinMode(sensorOut, INPUT);

  digitalWrite(S0, HIGH);
  digitalWrite(S1, LOW);

  Serial.begin(9600);
  delay(1000);

  Serial.println("CLEARDATA");
  Serial.println("RESETTIMER");
  Serial.println("LABEL,Time,R,G,B,r_norm,g_norm,b_norm");
}

void loop() {

  // ====== BACA MERAH ======
  digitalWrite(S2, LOW);
  digitalWrite(S3, LOW);
  red = pulseIn(sensorOut, LOW);
  delay(100);

  // ====== BACA HIJAU ======
  digitalWrite(S2, HIGH);
  digitalWrite(S3, HIGH);
  green = pulseIn(sensorOut, LOW);
  delay(100);

  // ====== BACA BIRU ======
  digitalWrite(S2, LOW);
  digitalWrite(S3, HIGH);
  blue = pulseIn(sensorOut, LOW);
  delay(100);

  // ====== KONVERSI KE INTENSITAS ======
  float r_intensity = (red > 0)   ? 1000000.0 / red   : 0;
  float g_intensity = (green > 0) ? 1000000.0 / green : 0;
  float b_intensity = (blue > 0)  ? 1000000.0 / blue  : 0;

  // ====== NORMALISASI DARI INTENSITAS ======
  float r_norm = 0, g_norm = 0, b_norm = 0;
  float total_intensity = r_intensity + g_intensity + b_intensity;

  if (total_intensity > 0) {
    r_norm = r_intensity / total_intensity;
    g_norm = g_intensity / total_intensity;
    b_norm = b_intensity / total_intensity;
  }

  // ====== KIRIM KE EXCEL ======
  Serial.print("DATA,TIME,");
  Serial.print(red);
  Serial.print(",");
  Serial.print(green);
  Serial.print(",");
  Serial.print(blue);
  Serial.print(",");
  Serial.print(r_norm, 4);
  Serial.print(",");
  Serial.print(g_norm, 4);
  Serial.print(",");
  Serial.println(b_norm, 4);

  delay(1000);
}