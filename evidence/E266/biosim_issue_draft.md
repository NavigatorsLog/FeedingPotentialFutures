Title: MathUtils.exp returns Math.abs(a), so plant saturated vapour pressure is too low

Hi, thank you for BioSim.

`MathUtils.exp(float a)` currently returns `Math.abs(a)` rather than e^a:

```java
public static float exp(float a) {
    return (Math.abs(a));
}
```

Its only caller I could find is `Plant.calculateSaturatedMoistureVaporPressure()`, so at 23 degC plants compute a saturated vapour pressure of about 0.93 kPa instead of about 2.81 kPa. In my runs the vapour pressure deficit reached zero within a few days and canopy transpiration stopped.

Changing the body to `return (float) Math.exp(a);` gave the expected 2.81 kPa, and the existing tests still pass (5/5).

I may be missing context, so please treat this as a report rather than a certainty.
