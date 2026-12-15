import math


def calculate_axial_mechanics(
    force_n: float,
    diameter_mm: float,
    length_mm: float,
    elastic_modulus_gpa: float,
    yield_strength_mpa: float,
) -> dict:
    """حساب الإجهاد المحوري، الانفعال، الاستطالة، ومعامل الأمان لقضيب دائري."""
    if (
        force_n <= 0
        or diameter_mm <= 0
        or length_mm <= 0
        or elastic_modulus_gpa <= 0
        or yield_strength_mpa <= 0
    ):
        raise ValueError("جميع المدخلات الهندسية يجب أن تكون أرقامًا موجبة أكبر من الصفر.")

    diameter_m = diameter_mm / 1000.0
    length_m = length_mm / 1000.0
    area_m2 = (math.pi / 4.0) * (diameter_m ** 2)

    stress_pa = force_n / area_m2
    stress_mpa = stress_pa / 1e6

    elastic_modulus_pa = elastic_modulus_gpa * 1e9
    strain = stress_pa / elastic_modulus_pa
    elongation_mm = strain * length_mm

    factor_of_safety = yield_strength_mpa / stress_mpa
    yield_warning = stress_mpa >= yield_strength_mpa

    return {
        "area_mm2": area_m2 * 1e6,
        "stress_mpa": stress_mpa,
        "strain": strain,
        "elongation_mm": elongation_mm,
        "factor_of_safety": factor_of_safety,
        "length_m": length_m,
        "yield_warning": yield_warning,
    }


def prompt_positive_float(prompt_text: str) -> float:
    """قراءة قيمة عددية موجبة من المستخدم وإعادة المحاولة عند الخطأ."""
    while True:
        raw_value = input(prompt_text).strip()
        try:
            value = float(raw_value)
            if math.isnan(value) or math.isinf(value) or value <= 0:
                print("تنبيه: يجب إدخال رقم موجب أكبر من الصفر. حاول مرة أخرى.")
                continue
            return value
        except ValueError:
            print("تنبيه: إدخال غير صالح، يرجى كتابة رقم صحيح أو عشري موجب.")


def main() -> None:
    print("=== حاسبة الإجهاد المحوري والاستطالة ومعامل الأمان ===")
    while True:
        try:
            force_n = prompt_positive_float("أدخل قوة الشد المحورية (بالنيوتن N): ")
            diameter_mm = prompt_positive_float("أدخل قطر القضيب الدائري (بالمليمتر mm): ")
            length_mm = prompt_positive_float("أدخل الطول الأصلي للقضيب (بالمليمتر mm): ")
            elastic_modulus_gpa = prompt_positive_float("أدخل معامل المرونة E (بالجيجاباسكال GPa): ")
            yield_strength_mpa = prompt_positive_float("أدخل مقاومة الخضوع Yield Strength (بالميجاباسكال MPa): ")

            results = calculate_axial_mechanics(
                force_n=force_n,
                diameter_mm=diameter_mm,
                length_mm=length_mm,
                elastic_modulus_gpa=elastic_modulus_gpa,
                yield_strength_mpa=yield_strength_mpa,
            )

            print("\n--- النتائج الهندسية ---")
            print(f"مساحة المقطع العرضي: {results['area_mm2']:.2f} mm²")
            print(f"الإجهاد المحوري (Axial Stress): {results['stress_mpa']:.2f} MPa")
            print(f"الانفعال (Strain): {results['strain']:.6f}")
            print(f"الاستطالة (Elongation): {results['elongation_mm']:.4f} mm")
            print(f"معامل الأمان (Factor of Safety): {results['factor_of_safety']:.2f}")

            if results["yield_warning"]:
                print("تحذير هندسي: الإجهاد المحوري تجاوز أو بلغ مقاومة الخضوع (قد يحدث تشوه لدن دائم).")

            again = input("\nهل ترغب بحساب حالة أخرى؟ (y/n): ").strip().lower()
            if again not in ("y", "yes", "نعم"):
                print("تم إنهاء البرنامج.")
                break
        except Exception as exc:
            print(f"حدث خطأ غير متوقع: {exc}. أعد المحاولة.")


if __name__ == "__main__":
    main()
