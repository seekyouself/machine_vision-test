// ../../../../../home/user/machine_vision-test/game/web/node_modules/three/build/three.core.js
var REVISION = "188";
var PCFShadowMap = 1;
var VSMShadowMap = 3;
var FrontSide = 0;
var BackSide = 1;
var NormalBlending = 1;
var CustomBlending = 5;
var AddEquation = 100;
var ZeroFactor = 200;
var OneFactor = 201;
var SrcAlphaFactor = 204;
var OneMinusSrcAlphaFactor = 205;
var NeverDepth = 0;
var AlwaysDepth = 1;
var LessDepth = 2;
var LessEqualDepth = 3;
var EqualDepth = 4;
var GreaterEqualDepth = 5;
var GreaterDepth = 6;
var NotEqualDepth = 7;
var MultiplyOperation = 0;
var MixOperation = 1;
var AddOperation = 2;
var LinearToneMapping = 1;
var ReinhardToneMapping = 2;
var CineonToneMapping = 3;
var ACESFilmicToneMapping = 4;
var CustomToneMapping = 5;
var AgXToneMapping = 6;
var NeutralToneMapping = 7;
var UVMapping = 300;
var CubeRefractionMapping = 302;
var RepeatWrapping = 1e3;
var ClampToEdgeWrapping = 1001;
var MirroredRepeatWrapping = 1002;
var LinearFilter = 1006;
var LinearMipmapLinearFilter = 1008;
var UnsignedByteType = 1009;
var FloatType = 1015;
var RGBAFormat = 1023;
var InterpolateDiscrete = 2300;
var InterpolateLinear = 2301;
var InterpolateSmooth = 2302;
var InterpolateBezier = 2303;
var ZeroCurvatureEnding = 2400;
var ZeroSlopeEnding = 2401;
var WrapAroundEnding = 2402;
var TangentSpaceNormalMap = 0;
var NoColorSpace = "";
var SRGBColorSpace = "srgb";
var LinearSRGBColorSpace = "srgb-linear";
var LinearTransfer = "linear";
var SRGBTransfer = "srgb";
var KeepStencilOp = 7680;
var AlwaysStencilFunc = 519;
var StaticDrawUsage = 35044;
var WebGLCoordinateSystem = 2e3;
var WebGPUCoordinateSystem = 2001;
function arrayNeedsUint32(array) {
  for (let i = array.length - 1; i >= 0; --i) {
    if (array[i] >= 65535) return true;
  }
  return false;
}
var TYPED_ARRAYS = {
  Int8Array,
  Uint8Array,
  Uint8ClampedArray,
  Int16Array,
  Uint16Array,
  Int32Array,
  Uint32Array,
  Float32Array,
  Float64Array
};
if (typeof Float16Array !== "undefined") TYPED_ARRAYS.Float16Array = Float16Array;
function isTypedArray(array) {
  return ArrayBuffer.isView(array) && !(array instanceof DataView);
}
function createElementNS(name) {
  return document.createElementNS("http://www.w3.org/1999/xhtml", name);
}
var _cache = {};
var _setConsoleFunction = null;
function enhanceLogMessage(params) {
  const message = params[0];
  if (typeof message === "string" && message.startsWith("TSL:")) {
    const stackTrace = params[1];
    if (stackTrace && stackTrace.isStackTrace) {
      params[0] += " " + stackTrace.getLocation();
    } else {
      params[1] = 'Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.';
    }
  }
  return params;
}
function warn(...params) {
  params = enhanceLogMessage(params);
  const message = "THREE." + params.shift();
  if (_setConsoleFunction) {
    _setConsoleFunction("warn", message, ...params);
  } else {
    const stackTrace = params[0];
    if (stackTrace && stackTrace.isStackTrace) {
      console.warn(stackTrace.getError(message));
    } else {
      console.warn(message, ...params);
    }
  }
}
function error(...params) {
  params = enhanceLogMessage(params);
  const message = "THREE." + params.shift();
  if (_setConsoleFunction) {
    _setConsoleFunction("error", message, ...params);
  } else {
    const stackTrace = params[0];
    if (stackTrace && stackTrace.isStackTrace) {
      console.error(stackTrace.getError(message));
    } else {
      console.error(message, ...params);
    }
  }
}
function warnOnce(...params) {
  const message = params.join(" ");
  if (message in _cache) return;
  _cache[message] = true;
  warn(...params);
}
var ReversedDepthFuncs = {
  [NeverDepth]: NeverDepth,
  [LessDepth]: GreaterDepth,
  [EqualDepth]: EqualDepth,
  [LessEqualDepth]: GreaterEqualDepth,
  [AlwaysDepth]: AlwaysDepth,
  [GreaterDepth]: LessDepth,
  [NotEqualDepth]: NotEqualDepth,
  [GreaterEqualDepth]: LessEqualDepth
};
var EventDispatcher = class {
  /**
   * Adds the given event listener to the given event type.
   *
   * @param {string} type - The type of event to listen to.
   * @param {Function} listener - The function that gets called when the event is fired.
   */
  addEventListener(type2, listener) {
    if (this._listeners === void 0) this._listeners = {};
    const listeners = this._listeners;
    if (listeners[type2] === void 0) {
      listeners[type2] = [];
    }
    if (listeners[type2].indexOf(listener) === -1) {
      listeners[type2].push(listener);
    }
  }
  /**
   * Returns `true` if the given event listener has been added to the given event type.
   *
   * @param {string} type - The type of event.
   * @param {Function} listener - The listener to check.
   * @return {boolean} Whether the given event listener has been added to the given event type.
   */
  hasEventListener(type2, listener) {
    const listeners = this._listeners;
    if (listeners === void 0) return false;
    return listeners[type2] !== void 0 && listeners[type2].indexOf(listener) !== -1;
  }
  /**
   * Removes the given event listener from the given event type.
   *
   * @param {string} type - The type of event.
   * @param {Function} listener - The listener to remove.
   */
  removeEventListener(type2, listener) {
    const listeners = this._listeners;
    if (listeners === void 0) return;
    const listenerArray = listeners[type2];
    if (listenerArray !== void 0) {
      const index = listenerArray.indexOf(listener);
      if (index !== -1) {
        listenerArray.splice(index, 1);
      }
    }
  }
  /**
   * Dispatches an event object.
   *
   * @param {Object} event - The event that gets fired.
   */
  dispatchEvent(event) {
    const listeners = this._listeners;
    if (listeners === void 0) return;
    const listenerArray = listeners[event.type];
    if (listenerArray !== void 0) {
      event.target = this;
      const array = listenerArray.slice(0);
      for (let i = 0, l = array.length; i < l; i++) {
        array[i].call(this, event);
      }
      event.target = null;
    }
  }
};
var _lut = ["00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "0a", "0b", "0c", "0d", "0e", "0f", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "1a", "1b", "1c", "1d", "1e", "1f", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "2a", "2b", "2c", "2d", "2e", "2f", "30", "31", "32", "33", "34", "35", "36", "37", "38", "39", "3a", "3b", "3c", "3d", "3e", "3f", "40", "41", "42", "43", "44", "45", "46", "47", "48", "49", "4a", "4b", "4c", "4d", "4e", "4f", "50", "51", "52", "53", "54", "55", "56", "57", "58", "59", "5a", "5b", "5c", "5d", "5e", "5f", "60", "61", "62", "63", "64", "65", "66", "67", "68", "69", "6a", "6b", "6c", "6d", "6e", "6f", "70", "71", "72", "73", "74", "75", "76", "77", "78", "79", "7a", "7b", "7c", "7d", "7e", "7f", "80", "81", "82", "83", "84", "85", "86", "87", "88", "89", "8a", "8b", "8c", "8d", "8e", "8f", "90", "91", "92", "93", "94", "95", "96", "97", "98", "99", "9a", "9b", "9c", "9d", "9e", "9f", "a0", "a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8", "a9", "aa", "ab", "ac", "ad", "ae", "af", "b0", "b1", "b2", "b3", "b4", "b5", "b6", "b7", "b8", "b9", "ba", "bb", "bc", "bd", "be", "bf", "c0", "c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8", "c9", "ca", "cb", "cc", "cd", "ce", "cf", "d0", "d1", "d2", "d3", "d4", "d5", "d6", "d7", "d8", "d9", "da", "db", "dc", "dd", "de", "df", "e0", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8", "e9", "ea", "eb", "ec", "ed", "ee", "ef", "f0", "f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8", "f9", "fa", "fb", "fc", "fd", "fe", "ff"];
var DEG2RAD = Math.PI / 180;
var RAD2DEG = 180 / Math.PI;
function generateUUID() {
  const d0 = Math.random() * 4294967295 | 0;
  const d1 = Math.random() * 4294967295 | 0;
  const d2 = Math.random() * 4294967295 | 0;
  const d3 = Math.random() * 4294967295 | 0;
  const uuid = _lut[d0 & 255] + _lut[d0 >> 8 & 255] + _lut[d0 >> 16 & 255] + _lut[d0 >> 24 & 255] + "-" + _lut[d1 & 255] + _lut[d1 >> 8 & 255] + "-" + _lut[d1 >> 16 & 15 | 64] + _lut[d1 >> 24 & 255] + "-" + _lut[d2 & 63 | 128] + _lut[d2 >> 8 & 255] + "-" + _lut[d2 >> 16 & 255] + _lut[d2 >> 24 & 255] + _lut[d3 & 255] + _lut[d3 >> 8 & 255] + _lut[d3 >> 16 & 255] + _lut[d3 >> 24 & 255];
  return uuid.toLowerCase();
}
function clamp(value, min, max) {
  return Math.max(min, Math.min(max, value));
}
function euclideanModulo(n, m) {
  return (n % m + m) % m;
}
function lerp(x, y, t) {
  return (1 - t) * x + t * y;
}
function getNormalizationScale(array) {
  switch (array.constructor) {
    case Uint32Array:
      return 4294967295;
    case Uint16Array:
      return 65535;
    case Uint8Array:
    case Uint8ClampedArray:
      return 255;
    case Int32Array:
      return 2147483647;
    case Int16Array:
      return 32767;
    case Int8Array:
      return 127;
    default:
      return void 0;
  }
}
function denormalize(value, array) {
  if (array.constructor === Float32Array || typeof Float16Array !== "undefined" && array.constructor === Float16Array) return value;
  const scale = getNormalizationScale(array);
  if (scale === void 0) throw new Error("THREE.MathUtils: Invalid component type.");
  return Math.max(value / scale, -1);
}
function normalize(value, array) {
  if (array.constructor === Float32Array || typeof Float16Array !== "undefined" && array.constructor === Float16Array) return value;
  const scale = getNormalizationScale(array);
  if (scale === void 0) throw new Error("THREE.MathUtils: Invalid component type.");
  return Math.round(value * scale);
}
var Vector2 = class {
  static {
    this.prototype.isVector2 = true;
  }
  /**
   * Constructs a new 2D vector.
   *
   * @param {number} [x=0] - The x value of this vector.
   * @param {number} [y=0] - The y value of this vector.
   */
  constructor(x = 0, y = 0) {
    this.x = x;
    this.y = y;
  }
  /**
   * Alias for {@link Vector2#x}.
   *
   * @type {number}
   */
  get width() {
    return this.x;
  }
  set width(value) {
    this.x = value;
  }
  /**
   * Alias for {@link Vector2#y}.
   *
   * @type {number}
   */
  get height() {
    return this.y;
  }
  set height(value) {
    this.y = value;
  }
  /**
   * Sets the vector components.
   *
   * @param {number} x - The value of the x component.
   * @param {number} y - The value of the y component.
   * @return {Vector2} A reference to this vector.
   */
  set(x, y) {
    this.x = x;
    this.y = y;
    return this;
  }
  /**
   * Sets the vector components to the same value.
   *
   * @param {number} scalar - The value to set for all vector components.
   * @return {Vector2} A reference to this vector.
   */
  setScalar(scalar) {
    this.x = scalar;
    this.y = scalar;
    return this;
  }
  /**
   * Sets the vector's x component to the given value
   *
   * @param {number} x - The value to set.
   * @return {Vector2} A reference to this vector.
   */
  setX(x) {
    this.x = x;
    return this;
  }
  /**
   * Sets the vector's y component to the given value
   *
   * @param {number} y - The value to set.
   * @return {Vector2} A reference to this vector.
   */
  setY(y) {
    this.y = y;
    return this;
  }
  /**
   * Allows to set a vector component with an index.
   *
   * @param {number} index - The component index. `0` equals to x, `1` equals to y.
   * @param {number} value - The value to set.
   * @return {Vector2} A reference to this vector.
   */
  setComponent(index, value) {
    switch (index) {
      case 0:
        this.x = value;
        break;
      case 1:
        this.y = value;
        break;
      default:
        throw new Error("THREE.Vector2: index is out of range: " + index);
    }
    return this;
  }
  /**
   * Returns the value of the vector component which matches the given index.
   *
   * @param {number} index - The component index. `0` equals to x, `1` equals to y.
   * @return {number} A vector component value.
   */
  getComponent(index) {
    switch (index) {
      case 0:
        return this.x;
      case 1:
        return this.y;
      default:
        throw new Error("THREE.Vector2: index is out of range: " + index);
    }
  }
  /**
   * Returns a new vector with copied values from this instance.
   *
   * @return {Vector2} A clone of this instance.
   */
  clone() {
    return new this.constructor(this.x, this.y);
  }
  /**
   * Copies the values of the given vector to this instance.
   *
   * @param {Vector2} v - The vector to copy.
   * @return {Vector2} A reference to this vector.
   */
  copy(v) {
    this.x = v.x;
    this.y = v.y;
    return this;
  }
  /**
   * Adds the given vector to this instance.
   *
   * @param {Vector2} v - The vector to add.
   * @return {Vector2} A reference to this vector.
   */
  add(v) {
    this.x += v.x;
    this.y += v.y;
    return this;
  }
  /**
   * Adds the given scalar value to all components of this instance.
   *
   * @param {number} s - The scalar to add.
   * @return {Vector2} A reference to this vector.
   */
  addScalar(s) {
    this.x += s;
    this.y += s;
    return this;
  }
  /**
   * Adds the given vectors and stores the result in this instance.
   *
   * @param {Vector2} a - The first vector.
   * @param {Vector2} b - The second vector.
   * @return {Vector2} A reference to this vector.
   */
  addVectors(a, b) {
    this.x = a.x + b.x;
    this.y = a.y + b.y;
    return this;
  }
  /**
   * Adds the given vector scaled by the given factor to this instance.
   *
   * @param {Vector2} v - The vector.
   * @param {number} s - The factor that scales `v`.
   * @return {Vector2} A reference to this vector.
   */
  addScaledVector(v, s) {
    this.x += v.x * s;
    this.y += v.y * s;
    return this;
  }
  /**
   * Subtracts the given vector from this instance.
   *
   * @param {Vector2} v - The vector to subtract.
   * @return {Vector2} A reference to this vector.
   */
  sub(v) {
    this.x -= v.x;
    this.y -= v.y;
    return this;
  }
  /**
   * Subtracts the given scalar value from all components of this instance.
   *
   * @param {number} s - The scalar to subtract.
   * @return {Vector2} A reference to this vector.
   */
  subScalar(s) {
    this.x -= s;
    this.y -= s;
    return this;
  }
  /**
   * Subtracts the given vectors and stores the result in this instance.
   *
   * @param {Vector2} a - The first vector.
   * @param {Vector2} b - The second vector.
   * @return {Vector2} A reference to this vector.
   */
  subVectors(a, b) {
    this.x = a.x - b.x;
    this.y = a.y - b.y;
    return this;
  }
  /**
   * Multiplies the given vector with this instance.
   *
   * @param {Vector2} v - The vector to multiply.
   * @return {Vector2} A reference to this vector.
   */
  multiply(v) {
    this.x *= v.x;
    this.y *= v.y;
    return this;
  }
  /**
   * Multiplies the given scalar value with all components of this instance.
   *
   * @param {number} scalar - The scalar to multiply.
   * @return {Vector2} A reference to this vector.
   */
  multiplyScalar(scalar) {
    this.x *= scalar;
    this.y *= scalar;
    return this;
  }
  /**
   * Divides this instance by the given vector.
   *
   * @param {Vector2} v - The vector to divide.
   * @return {Vector2} A reference to this vector.
   */
  divide(v) {
    this.x /= v.x;
    this.y /= v.y;
    return this;
  }
  /**
   * Divides this vector by the given scalar.
   *
   * @param {number} scalar - The scalar to divide.
   * @return {Vector2} A reference to this vector.
   */
  divideScalar(scalar) {
    return this.multiplyScalar(1 / scalar);
  }
  /**
   * Multiplies this vector (with an implicit 1 as the 3rd component) by
   * the given 3x3 matrix.
   *
   * @param {Matrix3} m - The matrix to apply.
   * @return {Vector2} A reference to this vector.
   */
  applyMatrix3(m) {
    const x = this.x, y = this.y;
    const e = m.elements;
    this.x = e[0] * x + e[3] * y + e[6];
    this.y = e[1] * x + e[4] * y + e[7];
    return this;
  }
  /**
   * If this vector's x or y value is greater than the given vector's x or y
   * value, replace that value with the corresponding min value.
   *
   * @param {Vector2} v - The vector.
   * @return {Vector2} A reference to this vector.
   */
  min(v) {
    this.x = Math.min(this.x, v.x);
    this.y = Math.min(this.y, v.y);
    return this;
  }
  /**
   * If this vector's x or y value is less than the given vector's x or y
   * value, replace that value with the corresponding max value.
   *
   * @param {Vector2} v - The vector.
   * @return {Vector2} A reference to this vector.
   */
  max(v) {
    this.x = Math.max(this.x, v.x);
    this.y = Math.max(this.y, v.y);
    return this;
  }
  /**
   * If this vector's x or y value is greater than the max vector's x or y
   * value, it is replaced by the corresponding value.
   * If this vector's x or y value is less than the min vector's x or y value,
   * it is replaced by the corresponding value.
   *
   * @param {Vector2} min - The minimum x and y values.
   * @param {Vector2} max - The maximum x and y values in the desired range.
   * @return {Vector2} A reference to this vector.
   */
  clamp(min, max) {
    this.x = clamp(this.x, min.x, max.x);
    this.y = clamp(this.y, min.y, max.y);
    return this;
  }
  /**
   * If this vector's x or y values are greater than the max value, they are
   * replaced by the max value.
   * If this vector's x or y values are less than the min value, they are
   * replaced by the min value.
   *
   * @param {number} minVal - The minimum value the components will be clamped to.
   * @param {number} maxVal - The maximum value the components will be clamped to.
   * @return {Vector2} A reference to this vector.
   */
  clampScalar(minVal, maxVal) {
    this.x = clamp(this.x, minVal, maxVal);
    this.y = clamp(this.y, minVal, maxVal);
    return this;
  }
  /**
   * If this vector's length is greater than the max value, it is replaced by
   * the max value.
   * If this vector's length is less than the min value, it is replaced by the
   * min value.
   *
   * @param {number} min - The minimum value the vector length will be clamped to.
   * @param {number} max - The maximum value the vector length will be clamped to.
   * @return {Vector2} A reference to this vector.
   */
  clampLength(min, max) {
    const length = this.length();
    return this.divideScalar(length || 1).multiplyScalar(clamp(length, min, max));
  }
  /**
   * The components of this vector are rounded down to the nearest integer value.
   *
   * @return {Vector2} A reference to this vector.
   */
  floor() {
    this.x = Math.floor(this.x);
    this.y = Math.floor(this.y);
    return this;
  }
  /**
   * The components of this vector are rounded up to the nearest integer value.
   *
   * @return {Vector2} A reference to this vector.
   */
  ceil() {
    this.x = Math.ceil(this.x);
    this.y = Math.ceil(this.y);
    return this;
  }
  /**
   * The components of this vector are rounded to the nearest integer value
   *
   * @return {Vector2} A reference to this vector.
   */
  round() {
    this.x = Math.round(this.x);
    this.y = Math.round(this.y);
    return this;
  }
  /**
   * The components of this vector are rounded towards zero (up if negative,
   * down if positive) to an integer value.
   *
   * @return {Vector2} A reference to this vector.
   */
  roundToZero() {
    this.x = Math.trunc(this.x);
    this.y = Math.trunc(this.y);
    return this;
  }
  /**
   * Inverts this vector - i.e. sets x = -x and y = -y.
   *
   * @return {Vector2} A reference to this vector.
   */
  negate() {
    this.x = -this.x;
    this.y = -this.y;
    return this;
  }
  /**
   * Calculates the dot product of the given vector with this instance.
   *
   * @param {Vector2} v - The vector to compute the dot product with.
   * @return {number} The result of the dot product.
   */
  dot(v) {
    return this.x * v.x + this.y * v.y;
  }
  /**
   * Calculates the cross product of this vector and the given one (in that order).
   *
   * @param {Vector2} v - The vector to compute the cross product with.
   * @return {number} The result of the cross product.
   */
  cross(v) {
    return this.x * v.y - this.y * v.x;
  }
  /**
   * Computes the square of the Euclidean length (straight-line length) from
   * (0, 0) to (x, y). If you are comparing the lengths of vectors, you should
   * compare the length squared instead as it is slightly more efficient to calculate.
   *
   * @return {number} The square length of this vector.
   */
  lengthSq() {
    return this.x * this.x + this.y * this.y;
  }
  /**
   * Computes the  Euclidean length (straight-line length) from (0, 0) to (x, y).
   *
   * @return {number} The length of this vector.
   */
  length() {
    return Math.sqrt(this.x * this.x + this.y * this.y);
  }
  /**
   * Computes the Manhattan length of this vector.
   *
   * @return {number} The length of this vector.
   */
  manhattanLength() {
    return Math.abs(this.x) + Math.abs(this.y);
  }
  /**
   * Converts this vector to a unit vector - that is, sets it equal to a vector
   * with the same direction as this one, but with a vector length of `1`.
   *
   * @return {Vector2} A reference to this vector.
   */
  normalize() {
    return this.divideScalar(this.length() || 1);
  }
  /**
   * Computes the angle in radians of this vector with respect to the positive x-axis.
   *
   * @return {number} The angle in radians.
   */
  angle() {
    const angle = Math.atan2(-this.y, -this.x) + Math.PI;
    return angle;
  }
  /**
   * Returns the angle between the given vector and this instance in radians.
   *
   * @param {Vector2} v - The vector to compute the angle with.
   * @return {number} The angle in radians.
   */
  angleTo(v) {
    const denominator = Math.sqrt(this.lengthSq() * v.lengthSq());
    if (denominator === 0) return Math.PI / 2;
    const theta = this.dot(v) / denominator;
    return Math.acos(clamp(theta, -1, 1));
  }
  /**
   * Computes the distance from the given vector to this instance.
   *
   * @param {Vector2} v - The vector to compute the distance to.
   * @return {number} The distance.
   */
  distanceTo(v) {
    return Math.sqrt(this.distanceToSquared(v));
  }
  /**
   * Computes the squared distance from the given vector to this instance.
   * If you are just comparing the distance with another distance, you should compare
   * the distance squared instead as it is slightly more efficient to calculate.
   *
   * @param {Vector2} v - The vector to compute the squared distance to.
   * @return {number} The squared distance.
   */
  distanceToSquared(v) {
    const dx = this.x - v.x, dy = this.y - v.y;
    return dx * dx + dy * dy;
  }
  /**
   * Computes the Manhattan distance from the given vector to this instance.
   *
   * @param {Vector2} v - The vector to compute the Manhattan distance to.
   * @return {number} The Manhattan distance.
   */
  manhattanDistanceTo(v) {
    return Math.abs(this.x - v.x) + Math.abs(this.y - v.y);
  }
  /**
   * Sets this vector to a vector with the same direction as this one, but
   * with the specified length.
   *
   * @param {number} length - The new length of this vector.
   * @return {Vector2} A reference to this vector.
   */
  setLength(length) {
    return this.normalize().multiplyScalar(length);
  }
  /**
   * Linearly interpolates between the given vector and this instance, where
   * alpha is the percent distance along the line - alpha = 0 will be this
   * vector, and alpha = 1 will be the given one.
   *
   * @param {Vector2} v - The vector to interpolate towards.
   * @param {number} alpha - The interpolation factor, typically in the closed interval `[0, 1]`.
   * @return {Vector2} A reference to this vector.
   */
  lerp(v, alpha) {
    this.x += (v.x - this.x) * alpha;
    this.y += (v.y - this.y) * alpha;
    return this;
  }
  /**
   * Linearly interpolates between the given vectors, where alpha is the percent
   * distance along the line - alpha = 0 will be first vector, and alpha = 1 will
   * be the second one. The result is stored in this instance.
   *
   * @param {Vector2} v1 - The first vector.
   * @param {Vector2} v2 - The second vector.
   * @param {number} alpha - The interpolation factor, typically in the closed interval `[0, 1]`.
   * @return {Vector2} A reference to this vector.
   */
  lerpVectors(v1, v2, alpha) {
    this.x = v1.x + (v2.x - v1.x) * alpha;
    this.y = v1.y + (v2.y - v1.y) * alpha;
    return this;
  }
  /**
   * Returns `true` if this vector is equal with the given one.
   *
   * @param {Vector2} v - The vector to test for equality.
   * @return {boolean} Whether this vector is equal with the given one.
   */
  equals(v) {
    return v.x === this.x && v.y === this.y;
  }
  /**
   * Sets this vector's x value to be `array[ offset ]` and y
   * value to be `array[ offset + 1 ]`.
   *
   * @param {Array<number>} array - An array holding the vector component values.
   * @param {number} [offset=0] - The offset into the array.
   * @return {Vector2} A reference to this vector.
   */
  fromArray(array, offset = 0) {
    this.x = array[offset];
    this.y = array[offset + 1];
    return this;
  }
  /**
   * Writes the components of this vector to the given array. If no array is provided,
   * the method returns a new instance.
   *
   * @param {Array<number>} [array=[]] - The target array holding the vector components.
   * @param {number} [offset=0] - Index of the first element in the array.
   * @return {Array<number>} The vector components.
   */
  toArray(array = [], offset = 0) {
    array[offset] = this.x;
    array[offset + 1] = this.y;
    return array;
  }
  /**
   * Sets the components of this vector from the given buffer attribute.
   *
   * @param {BufferAttribute} attribute - The buffer attribute holding vector data.
   * @param {number} index - The index into the attribute.
   * @return {Vector2} A reference to this vector.
   */
  fromBufferAttribute(attribute, index) {
    this.x = attribute.getX(index);
    this.y = attribute.getY(index);
    return this;
  }
  /**
   * Rotates this vector around the given center by the given angle.
   *
   * @param {Vector2} center - The point around which to rotate.
   * @param {number} angle - The angle to rotate, in radians.
   * @return {Vector2} A reference to this vector.
   */
  rotateAround(center, angle) {
    const c = Math.cos(angle), s = Math.sin(angle);
    const x = this.x - center.x;
    const y = this.y - center.y;
    this.x = x * c - y * s + center.x;
    this.y = x * s + y * c + center.y;
    return this;
  }
  /**
   * Sets each component of this vector to a pseudo-random value between `0` and
   * `1`, excluding `1`.
   *
   * @return {Vector2} A reference to this vector.
   */
  random() {
    this.x = Math.random();
    this.y = Math.random();
    return this;
  }
  *[Symbol.iterator]() {
    yield this.x;
    yield this.y;
  }
};
var Quaternion = class {
  /**
   * Constructs a new quaternion.
   *
   * @param {number} [x=0] - The x value of this quaternion.
   * @param {number} [y=0] - The y value of this quaternion.
   * @param {number} [z=0] - The z value of this quaternion.
   * @param {number} [w=1] - The w value of this quaternion.
   */
  constructor(x = 0, y = 0, z = 0, w = 1) {
    this.isQuaternion = true;
    this._x = x;
    this._y = y;
    this._z = z;
    this._w = w;
  }
  /**
   * Interpolates between two quaternions via SLERP. This implementation assumes the
   * quaternion data are managed in flat arrays.
   *
   * @param {Array<number>} dst - The destination array.
   * @param {number} dstOffset - An offset into the destination array.
   * @param {Array<number>} src0 - The source array of the first quaternion.
   * @param {number} srcOffset0 - An offset into the first source array.
   * @param {Array<number>} src1 -  The source array of the second quaternion.
   * @param {number} srcOffset1 - An offset into the second source array.
   * @param {number} t - The interpolation factor. A value in the range `[0,1]` will interpolate. A value outside the range `[0,1]` will extrapolate.
   * @see {@link Quaternion#slerp}
   */
  static slerpFlat(dst, dstOffset, src0, srcOffset0, src1, srcOffset1, t) {
    let x0 = src0[srcOffset0 + 0], y0 = src0[srcOffset0 + 1], z0 = src0[srcOffset0 + 2], w0 = src0[srcOffset0 + 3];
    let x1 = src1[srcOffset1 + 0], y1 = src1[srcOffset1 + 1], z1 = src1[srcOffset1 + 2], w1 = src1[srcOffset1 + 3];
    if (w0 !== w1 || x0 !== x1 || y0 !== y1 || z0 !== z1) {
      let dot = x0 * x1 + y0 * y1 + z0 * z1 + w0 * w1;
      if (dot < 0) {
        x1 = -x1;
        y1 = -y1;
        z1 = -z1;
        w1 = -w1;
        dot = -dot;
      }
      let s = 1 - t;
      if (dot < 0.9995) {
        const theta = Math.acos(dot);
        const sin = Math.sin(theta);
        s = Math.sin(s * theta) / sin;
        t = Math.sin(t * theta) / sin;
        x0 = x0 * s + x1 * t;
        y0 = y0 * s + y1 * t;
        z0 = z0 * s + z1 * t;
        w0 = w0 * s + w1 * t;
      } else {
        x0 = x0 * s + x1 * t;
        y0 = y0 * s + y1 * t;
        z0 = z0 * s + z1 * t;
        w0 = w0 * s + w1 * t;
        const f = 1 / Math.sqrt(x0 * x0 + y0 * y0 + z0 * z0 + w0 * w0);
        x0 *= f;
        y0 *= f;
        z0 *= f;
        w0 *= f;
      }
    }
    dst[dstOffset] = x0;
    dst[dstOffset + 1] = y0;
    dst[dstOffset + 2] = z0;
    dst[dstOffset + 3] = w0;
  }
  /**
   * Multiplies two quaternions. This implementation assumes the quaternion data are managed
   * in flat arrays.
   *
   * @param {Array<number>} dst - The destination array.
   * @param {number} dstOffset - An offset into the destination array.
   * @param {Array<number>} src0 - The source array of the first quaternion.
   * @param {number} srcOffset0 - An offset into the first source array.
   * @param {Array<number>} src1 -  The source array of the second quaternion.
   * @param {number} srcOffset1 - An offset into the second source array.
   * @return {Array<number>} The destination array.
   * @see {@link Quaternion#multiplyQuaternions}.
   */
  static multiplyQuaternionsFlat(dst, dstOffset, src0, srcOffset0, src1, srcOffset1) {
    const x0 = src0[srcOffset0];
    const y0 = src0[srcOffset0 + 1];
    const z0 = src0[srcOffset0 + 2];
    const w0 = src0[srcOffset0 + 3];
    const x1 = src1[srcOffset1];
    const y1 = src1[srcOffset1 + 1];
    const z1 = src1[srcOffset1 + 2];
    const w1 = src1[srcOffset1 + 3];
    dst[dstOffset] = x0 * w1 + w0 * x1 + y0 * z1 - z0 * y1;
    dst[dstOffset + 1] = y0 * w1 + w0 * y1 + z0 * x1 - x0 * z1;
    dst[dstOffset + 2] = z0 * w1 + w0 * z1 + x0 * y1 - y0 * x1;
    dst[dstOffset + 3] = w0 * w1 - x0 * x1 - y0 * y1 - z0 * z1;
    return dst;
  }
  /**
   * The x value of this quaternion.
   *
   * @type {number}
   * @default 0
   */
  get x() {
    return this._x;
  }
  set x(value) {
    this._x = value;
    this._onChangeCallback();
  }
  /**
   * The y value of this quaternion.
   *
   * @type {number}
   * @default 0
   */
  get y() {
    return this._y;
  }
  set y(value) {
    this._y = value;
    this._onChangeCallback();
  }
  /**
   * The z value of this quaternion.
   *
   * @type {number}
   * @default 0
   */
  get z() {
    return this._z;
  }
  set z(value) {
    this._z = value;
    this._onChangeCallback();
  }
  /**
   * The w value of this quaternion.
   *
   * @type {number}
   * @default 1
   */
  get w() {
    return this._w;
  }
  set w(value) {
    this._w = value;
    this._onChangeCallback();
  }
  /**
   * Sets the quaternion components.
   *
   * @param {number} x - The x value of this quaternion.
   * @param {number} y - The y value of this quaternion.
   * @param {number} z - The z value of this quaternion.
   * @param {number} w - The w value of this quaternion.
   * @return {Quaternion} A reference to this quaternion.
   */
  set(x, y, z, w) {
    this._x = x;
    this._y = y;
    this._z = z;
    this._w = w;
    this._onChangeCallback();
    return this;
  }
  /**
   * Returns a new quaternion with copied values from this instance.
   *
   * @return {Quaternion} A clone of this instance.
   */
  clone() {
    return new this.constructor(this._x, this._y, this._z, this._w);
  }
  /**
   * Copies the values of the given quaternion to this instance.
   *
   * @param {Quaternion} quaternion - The quaternion to copy.
   * @return {Quaternion} A reference to this quaternion.
   */
  copy(quaternion) {
    this._x = quaternion.x;
    this._y = quaternion.y;
    this._z = quaternion.z;
    this._w = quaternion.w;
    this._onChangeCallback();
    return this;
  }
  /**
   * Sets this quaternion from the rotation specified by the given
   * Euler angles.
   *
   * @param {Euler} euler - The Euler angles.
   * @param {boolean} [update=true] - Whether the internal `onChange` callback should be executed or not.
   * @return {Quaternion} A reference to this quaternion.
   */
  setFromEuler(euler, update = true) {
    const x = euler._x, y = euler._y, z = euler._z, order = euler._order;
    const cos = Math.cos;
    const sin = Math.sin;
    const c1 = cos(x / 2);
    const c2 = cos(y / 2);
    const c3 = cos(z / 2);
    const s1 = sin(x / 2);
    const s2 = sin(y / 2);
    const s3 = sin(z / 2);
    switch (order) {
      case "XYZ":
        this._x = s1 * c2 * c3 + c1 * s2 * s3;
        this._y = c1 * s2 * c3 - s1 * c2 * s3;
        this._z = c1 * c2 * s3 + s1 * s2 * c3;
        this._w = c1 * c2 * c3 - s1 * s2 * s3;
        break;
      case "YXZ":
        this._x = s1 * c2 * c3 + c1 * s2 * s3;
        this._y = c1 * s2 * c3 - s1 * c2 * s3;
        this._z = c1 * c2 * s3 - s1 * s2 * c3;
        this._w = c1 * c2 * c3 + s1 * s2 * s3;
        break;
      case "ZXY":
        this._x = s1 * c2 * c3 - c1 * s2 * s3;
        this._y = c1 * s2 * c3 + s1 * c2 * s3;
        this._z = c1 * c2 * s3 + s1 * s2 * c3;
        this._w = c1 * c2 * c3 - s1 * s2 * s3;
        break;
      case "ZYX":
        this._x = s1 * c2 * c3 - c1 * s2 * s3;
        this._y = c1 * s2 * c3 + s1 * c2 * s3;
        this._z = c1 * c2 * s3 - s1 * s2 * c3;
        this._w = c1 * c2 * c3 + s1 * s2 * s3;
        break;
      case "YZX":
        this._x = s1 * c2 * c3 + c1 * s2 * s3;
        this._y = c1 * s2 * c3 + s1 * c2 * s3;
        this._z = c1 * c2 * s3 - s1 * s2 * c3;
        this._w = c1 * c2 * c3 - s1 * s2 * s3;
        break;
      case "XZY":
        this._x = s1 * c2 * c3 - c1 * s2 * s3;
        this._y = c1 * s2 * c3 - s1 * c2 * s3;
        this._z = c1 * c2 * s3 + s1 * s2 * c3;
        this._w = c1 * c2 * c3 + s1 * s2 * s3;
        break;
      default:
        warn("Quaternion: .setFromEuler() encountered an unknown order: " + order);
    }
    if (update === true) this._onChangeCallback();
    return this;
  }
  /**
   * Sets this quaternion from the given axis and angle.
   *
   * @param {Vector3} axis - The normalized axis.
   * @param {number} angle - The angle in radians.
   * @return {Quaternion} A reference to this quaternion.
   */
  setFromAxisAngle(axis, angle) {
    const halfAngle = angle / 2, s = Math.sin(halfAngle);
    this._x = axis.x * s;
    this._y = axis.y * s;
    this._z = axis.z * s;
    this._w = Math.cos(halfAngle);
    this._onChangeCallback();
    return this;
  }
  /**
   * Sets this quaternion from the given rotation matrix.
   *
   * @param {Matrix4} m - A 4x4 matrix of which the upper 3x3 of matrix is a pure rotation matrix (i.e. unscaled).
   * @return {Quaternion} A reference to this quaternion.
   */
  setFromRotationMatrix(m) {
    const te = m.elements, m11 = te[0], m12 = te[4], m13 = te[8], m21 = te[1], m22 = te[5], m23 = te[9], m31 = te[2], m32 = te[6], m33 = te[10], trace = m11 + m22 + m33;
    if (trace > 0) {
      const s = 0.5 / Math.sqrt(trace + 1);
      this._w = 0.25 / s;
      this._x = (m32 - m23) * s;
      this._y = (m13 - m31) * s;
      this._z = (m21 - m12) * s;
    } else if (m11 > m22 && m11 > m33) {
      const s = 2 * Math.sqrt(1 + m11 - m22 - m33);
      this._w = (m32 - m23) / s;
      this._x = 0.25 * s;
      this._y = (m12 + m21) / s;
      this._z = (m13 + m31) / s;
    } else if (m22 > m33) {
      const s = 2 * Math.sqrt(1 + m22 - m11 - m33);
      this._w = (m13 - m31) / s;
      this._x = (m12 + m21) / s;
      this._y = 0.25 * s;
      this._z = (m23 + m32) / s;
    } else {
      const s = 2 * Math.sqrt(1 + m33 - m11 - m22);
      this._w = (m21 - m12) / s;
      this._x = (m13 + m31) / s;
      this._y = (m23 + m32) / s;
      this._z = 0.25 * s;
    }
    this._onChangeCallback();
    return this;
  }
  /**
   * Sets this quaternion to the rotation required to rotate the direction vector
   * `vFrom` to the direction vector `vTo`.
   *
   * @param {Vector3} vFrom - The first (normalized) direction vector.
   * @param {Vector3} vTo - The second (normalized) direction vector.
   * @return {Quaternion} A reference to this quaternion.
   */
  setFromUnitVectors(vFrom, vTo) {
    let r = vFrom.dot(vTo) + 1;
    if (r < 1e-8) {
      r = 0;
      if (Math.abs(vFrom.x) > Math.abs(vFrom.z)) {
        this._x = -vFrom.y;
        this._y = vFrom.x;
        this._z = 0;
        this._w = r;
      } else {
        this._x = 0;
        this._y = -vFrom.z;
        this._z = vFrom.y;
        this._w = r;
      }
    } else {
      this._x = vFrom.y * vTo.z - vFrom.z * vTo.y;
      this._y = vFrom.z * vTo.x - vFrom.x * vTo.z;
      this._z = vFrom.x * vTo.y - vFrom.y * vTo.x;
      this._w = r;
    }
    return this.normalize();
  }
  /**
   * Returns the angle between this quaternion and the given one in radians.
   *
   * @param {Quaternion} q - The quaternion to compute the angle with.
   * @return {number} The angle in radians.
   */
  angleTo(q) {
    return 2 * Math.acos(Math.abs(clamp(this.dot(q), -1, 1)));
  }
  /**
   * Rotates this quaternion by a given angular step to the given quaternion.
   * The method ensures that the final quaternion will not overshoot `q`.
   *
   * @param {Quaternion} q - The target quaternion.
   * @param {number} step - The angular step in radians.
   * @return {Quaternion} A reference to this quaternion.
   */
  rotateTowards(q, step) {
    const angle = this.angleTo(q);
    if (angle === 0) return this;
    const t = Math.min(1, step / angle);
    this.slerp(q, t);
    return this;
  }
  /**
   * Sets this quaternion to the identity quaternion; that is, to the
   * quaternion that represents "no rotation".
   *
   * @return {Quaternion} A reference to this quaternion.
   */
  identity() {
    return this.set(0, 0, 0, 1);
  }
  /**
   * Inverts this quaternion via {@link Quaternion#conjugate}. The
   * quaternion is assumed to have unit length.
   *
   * @return {Quaternion} A reference to this quaternion.
   */
  invert() {
    return this.conjugate();
  }
  /**
   * Returns the rotational conjugate of this quaternion. The conjugate of a
   * quaternion represents the same rotation in the opposite direction about
   * the rotational axis.
   *
   * @return {Quaternion} A reference to this quaternion.
   */
  conjugate() {
    this._x *= -1;
    this._y *= -1;
    this._z *= -1;
    this._onChangeCallback();
    return this;
  }
  /**
   * Calculates the dot product of this quaternion and the given one.
   *
   * @param {Quaternion} v - The quaternion to compute the dot product with.
   * @return {number} The result of the dot product.
   */
  dot(v) {
    return this._x * v._x + this._y * v._y + this._z * v._z + this._w * v._w;
  }
  /**
   * Computes the squared Euclidean length (straight-line length) of this quaternion,
   * considered as a 4 dimensional vector. This can be useful if you are comparing the
   * lengths of two quaternions, as this is a slightly more efficient calculation than
   * {@link Quaternion#length}.
   *
   * @return {number} The squared Euclidean length.
   */
  lengthSq() {
    return this._x * this._x + this._y * this._y + this._z * this._z + this._w * this._w;
  }
  /**
   * Computes the Euclidean length (straight-line length) of this quaternion,
   * considered as a 4 dimensional vector.
   *
   * @return {number} The Euclidean length.
   */
  length() {
    return Math.sqrt(this._x * this._x + this._y * this._y + this._z * this._z + this._w * this._w);
  }
  /**
   * Normalizes this quaternion - that is, calculated the quaternion that performs
   * the same rotation as this one, but has a length equal to `1`.
   *
   * @return {Quaternion} A reference to this quaternion.
   */
  normalize() {
    let l = this.length();
    if (l === 0) {
      this._x = 0;
      this._y = 0;
      this._z = 0;
      this._w = 1;
    } else {
      l = 1 / l;
      this._x = this._x * l;
      this._y = this._y * l;
      this._z = this._z * l;
      this._w = this._w * l;
    }
    this._onChangeCallback();
    return this;
  }
  /**
   * Multiplies this quaternion by the given one.
   *
   * @param {Quaternion} q - The quaternion.
   * @return {Quaternion} A reference to this quaternion.
   */
  multiply(q) {
    return this.multiplyQuaternions(this, q);
  }
  /**
   * Pre-multiplies this quaternion by the given one.
   *
   * @param {Quaternion} q - The quaternion.
   * @return {Quaternion} A reference to this quaternion.
   */
  premultiply(q) {
    return this.multiplyQuaternions(q, this);
  }
  /**
   * Multiplies the given quaternions and stores the result in this instance.
   *
   * @param {Quaternion} a - The first quaternion.
   * @param {Quaternion} b - The second quaternion.
   * @return {Quaternion} A reference to this quaternion.
   */
  multiplyQuaternions(a, b) {
    const qax = a._x, qay = a._y, qaz = a._z, qaw = a._w;
    const qbx = b._x, qby = b._y, qbz = b._z, qbw = b._w;
    this._x = qax * qbw + qaw * qbx + qay * qbz - qaz * qby;
    this._y = qay * qbw + qaw * qby + qaz * qbx - qax * qbz;
    this._z = qaz * qbw + qaw * qbz + qax * qby - qay * qbx;
    this._w = qaw * qbw - qax * qbx - qay * qby - qaz * qbz;
    this._onChangeCallback();
    return this;
  }
  /**
   * Performs a spherical linear interpolation between this quaternion and the target quaternion.
   *
   * @param {Quaternion} qb - The target quaternion.
   * @param {number} t - The interpolation factor. A value in the range `[0,1]` will interpolate. A value outside the range `[0,1]` will extrapolate.
   * @return {Quaternion} A reference to this quaternion.
   */
  slerp(qb, t) {
    let x = qb._x, y = qb._y, z = qb._z, w = qb._w;
    let dot = this.dot(qb);
    if (dot < 0) {
      x = -x;
      y = -y;
      z = -z;
      w = -w;
      dot = -dot;
    }
    let s = 1 - t;
    if (dot < 0.9995) {
      const theta = Math.acos(dot);
      const sin = Math.sin(theta);
      s = Math.sin(s * theta) / sin;
      t = Math.sin(t * theta) / sin;
      this._x = this._x * s + x * t;
      this._y = this._y * s + y * t;
      this._z = this._z * s + z * t;
      this._w = this._w * s + w * t;
      this._onChangeCallback();
    } else {
      this._x = this._x * s + x * t;
      this._y = this._y * s + y * t;
      this._z = this._z * s + z * t;
      this._w = this._w * s + w * t;
      this.normalize();
    }
    return this;
  }
  /**
   * Performs a spherical linear interpolation between the given quaternions
   * and stores the result in this quaternion.
   *
   * @param {Quaternion} qa - The source quaternion.
   * @param {Quaternion} qb - The target quaternion.
   * @param {number} t - The interpolation factor in the closed interval `[0, 1]`.
   * @return {Quaternion} A reference to this quaternion.
   */
  slerpQuaternions(qa, qb, t) {
    return this.copy(qa).slerp(qb, t);
  }
  /**
   * Sets this quaternion to a uniformly random, normalized quaternion.
   *
   * @return {Quaternion} A reference to this quaternion.
   */
  random() {
    const theta1 = 2 * Math.PI * Math.random();
    const theta2 = 2 * Math.PI * Math.random();
    const x0 = Math.random();
    const r1 = Math.sqrt(1 - x0);
    const r2 = Math.sqrt(x0);
    return this.set(
      r1 * Math.sin(theta1),
      r1 * Math.cos(theta1),
      r2 * Math.sin(theta2),
      r2 * Math.cos(theta2)
    );
  }
  /**
   * Returns `true` if this quaternion is equal with the given one.
   *
   * @param {Quaternion} quaternion - The quaternion to test for equality.
   * @return {boolean} Whether this quaternion is equal with the given one.
   */
  equals(quaternion) {
    return quaternion._x === this._x && quaternion._y === this._y && quaternion._z === this._z && quaternion._w === this._w;
  }
  /**
   * Sets this quaternion's components from the given array.
   *
   * @param {Array<number>} array - An array holding the quaternion component values.
   * @param {number} [offset=0] - The offset into the array.
   * @return {Quaternion} A reference to this quaternion.
   */
  fromArray(array, offset = 0) {
    this._x = array[offset];
    this._y = array[offset + 1];
    this._z = array[offset + 2];
    this._w = array[offset + 3];
    this._onChangeCallback();
    return this;
  }
  /**
   * Writes the components of this quaternion to the given array. If no array is provided,
   * the method returns a new instance.
   *
   * @param {Array<number>} [array=[]] - The target array holding the quaternion components.
   * @param {number} [offset=0] - Index of the first element in the array.
   * @return {Array<number>} The quaternion components.
   */
  toArray(array = [], offset = 0) {
    array[offset] = this._x;
    array[offset + 1] = this._y;
    array[offset + 2] = this._z;
    array[offset + 3] = this._w;
    return array;
  }
  /**
   * Sets the components of this quaternion from the given buffer attribute.
   *
   * @param {BufferAttribute} attribute - The buffer attribute holding quaternion data.
   * @param {number} index - The index into the attribute.
   * @return {Quaternion} A reference to this quaternion.
   */
  fromBufferAttribute(attribute, index) {
    this._x = attribute.getX(index);
    this._y = attribute.getY(index);
    this._z = attribute.getZ(index);
    this._w = attribute.getW(index);
    this._onChangeCallback();
    return this;
  }
  /**
   * This methods defines the serialization result of this class. Returns the
   * numerical elements of this quaternion in an array of format `[x, y, z, w]`.
   *
   * @return {Array<number>} The serialized quaternion.
   */
  toJSON() {
    return this.toArray();
  }
  _onChange(callback) {
    this._onChangeCallback = callback;
    return this;
  }
  _onChangeCallback() {
  }
  *[Symbol.iterator]() {
    yield this._x;
    yield this._y;
    yield this._z;
    yield this._w;
  }
};
var Vector3 = class {
  static {
    this.prototype.isVector3 = true;
  }
  /**
   * Constructs a new 3D vector.
   *
   * @param {number} [x=0] - The x value of this vector.
   * @param {number} [y=0] - The y value of this vector.
   * @param {number} [z=0] - The z value of this vector.
   */
  constructor(x = 0, y = 0, z = 0) {
    this.x = x;
    this.y = y;
    this.z = z;
  }
  /**
   * Sets the vector components.
   *
   * @param {number} x - The value of the x component.
   * @param {number} y - The value of the y component.
   * @param {number} z - The value of the z component.
   * @return {Vector3} A reference to this vector.
   */
  set(x, y, z) {
    if (z === void 0) z = this.z;
    this.x = x;
    this.y = y;
    this.z = z;
    return this;
  }
  /**
   * Sets the vector components to the same value.
   *
   * @param {number} scalar - The value to set for all vector components.
   * @return {Vector3} A reference to this vector.
   */
  setScalar(scalar) {
    this.x = scalar;
    this.y = scalar;
    this.z = scalar;
    return this;
  }
  /**
   * Sets the vector's x component to the given value.
   *
   * @param {number} x - The value to set.
   * @return {Vector3} A reference to this vector.
   */
  setX(x) {
    this.x = x;
    return this;
  }
  /**
   * Sets the vector's y component to the given value.
   *
   * @param {number} y - The value to set.
   * @return {Vector3} A reference to this vector.
   */
  setY(y) {
    this.y = y;
    return this;
  }
  /**
   * Sets the vector's z component to the given value.
   *
   * @param {number} z - The value to set.
   * @return {Vector3} A reference to this vector.
   */
  setZ(z) {
    this.z = z;
    return this;
  }
  /**
   * Allows to set a vector component with an index.
   *
   * @param {number} index - The component index. `0` equals to x, `1` equals to y, `2` equals to z.
   * @param {number} value - The value to set.
   * @return {Vector3} A reference to this vector.
   */
  setComponent(index, value) {
    switch (index) {
      case 0:
        this.x = value;
        break;
      case 1:
        this.y = value;
        break;
      case 2:
        this.z = value;
        break;
      default:
        throw new Error("THREE.Vector3: index is out of range: " + index);
    }
    return this;
  }
  /**
   * Returns the value of the vector component which matches the given index.
   *
   * @param {number} index - The component index. `0` equals to x, `1` equals to y, `2` equals to z.
   * @return {number} A vector component value.
   */
  getComponent(index) {
    switch (index) {
      case 0:
        return this.x;
      case 1:
        return this.y;
      case 2:
        return this.z;
      default:
        throw new Error("THREE.Vector3: index is out of range: " + index);
    }
  }
  /**
   * Returns a new vector with copied values from this instance.
   *
   * @return {Vector3} A clone of this instance.
   */
  clone() {
    return new this.constructor(this.x, this.y, this.z);
  }
  /**
   * Copies the values of the given vector to this instance.
   *
   * @param {Vector3} v - The vector to copy.
   * @return {Vector3} A reference to this vector.
   */
  copy(v) {
    this.x = v.x;
    this.y = v.y;
    this.z = v.z;
    return this;
  }
  /**
   * Adds the given vector to this instance.
   *
   * @param {Vector3} v - The vector to add.
   * @return {Vector3} A reference to this vector.
   */
  add(v) {
    this.x += v.x;
    this.y += v.y;
    this.z += v.z;
    return this;
  }
  /**
   * Adds the given scalar value to all components of this instance.
   *
   * @param {number} s - The scalar to add.
   * @return {Vector3} A reference to this vector.
   */
  addScalar(s) {
    this.x += s;
    this.y += s;
    this.z += s;
    return this;
  }
  /**
   * Adds the given vectors and stores the result in this instance.
   *
   * @param {Vector3} a - The first vector.
   * @param {Vector3} b - The second vector.
   * @return {Vector3} A reference to this vector.
   */
  addVectors(a, b) {
    this.x = a.x + b.x;
    this.y = a.y + b.y;
    this.z = a.z + b.z;
    return this;
  }
  /**
   * Adds the given vector scaled by the given factor to this instance.
   *
   * @param {Vector3|Vector4} v - The vector.
   * @param {number} s - The factor that scales `v`.
   * @return {Vector3} A reference to this vector.
   */
  addScaledVector(v, s) {
    this.x += v.x * s;
    this.y += v.y * s;
    this.z += v.z * s;
    return this;
  }
  /**
   * Subtracts the given vector from this instance.
   *
   * @param {Vector3} v - The vector to subtract.
   * @return {Vector3} A reference to this vector.
   */
  sub(v) {
    this.x -= v.x;
    this.y -= v.y;
    this.z -= v.z;
    return this;
  }
  /**
   * Subtracts the given scalar value from all components of this instance.
   *
   * @param {number} s - The scalar to subtract.
   * @return {Vector3} A reference to this vector.
   */
  subScalar(s) {
    this.x -= s;
    this.y -= s;
    this.z -= s;
    return this;
  }
  /**
   * Subtracts the given vectors and stores the result in this instance.
   *
   * @param {Vector3} a - The first vector.
   * @param {Vector3} b - The second vector.
   * @return {Vector3} A reference to this vector.
   */
  subVectors(a, b) {
    this.x = a.x - b.x;
    this.y = a.y - b.y;
    this.z = a.z - b.z;
    return this;
  }
  /**
   * Multiplies the given vector with this instance.
   *
   * @param {Vector3} v - The vector to multiply.
   * @return {Vector3} A reference to this vector.
   */
  multiply(v) {
    this.x *= v.x;
    this.y *= v.y;
    this.z *= v.z;
    return this;
  }
  /**
   * Multiplies the given scalar value with all components of this instance.
   *
   * @param {number} scalar - The scalar to multiply.
   * @return {Vector3} A reference to this vector.
   */
  multiplyScalar(scalar) {
    this.x *= scalar;
    this.y *= scalar;
    this.z *= scalar;
    return this;
  }
  /**
   * Multiplies the given vectors and stores the result in this instance.
   *
   * @param {Vector3} a - The first vector.
   * @param {Vector3} b - The second vector.
   * @return {Vector3} A reference to this vector.
   */
  multiplyVectors(a, b) {
    this.x = a.x * b.x;
    this.y = a.y * b.y;
    this.z = a.z * b.z;
    return this;
  }
  /**
   * Applies the given Euler rotation to this vector.
   *
   * @param {Euler} euler - The Euler angles.
   * @return {Vector3} A reference to this vector.
   */
  applyEuler(euler) {
    return this.applyQuaternion(_quaternion$5.setFromEuler(euler));
  }
  /**
   * Applies a rotation specified by an axis and an angle to this vector.
   *
   * @param {Vector3} axis - A normalized vector representing the rotation axis.
   * @param {number} angle - The angle in radians.
   * @return {Vector3} A reference to this vector.
   */
  applyAxisAngle(axis, angle) {
    return this.applyQuaternion(_quaternion$5.setFromAxisAngle(axis, angle));
  }
  /**
   * Multiplies this vector with the given 3x3 matrix.
   *
   * @param {Matrix3} m - The 3x3 matrix.
   * @return {Vector3} A reference to this vector.
   */
  applyMatrix3(m) {
    const x = this.x, y = this.y, z = this.z;
    const e = m.elements;
    this.x = e[0] * x + e[3] * y + e[6] * z;
    this.y = e[1] * x + e[4] * y + e[7] * z;
    this.z = e[2] * x + e[5] * y + e[8] * z;
    return this;
  }
  /**
   * Multiplies this vector by the given normal matrix and normalizes
   * the result.
   *
   * @param {Matrix3} m - The normal matrix.
   * @return {Vector3} A reference to this vector.
   */
  applyNormalMatrix(m) {
    return this.applyMatrix3(m).normalize();
  }
  /**
   * Multiplies this vector (with an implicit 1 in the 4th dimension) by m, and
   * divides by perspective.
   *
   * @param {Matrix4} m - The matrix to apply.
   * @return {Vector3} A reference to this vector.
   */
  applyMatrix4(m) {
    const x = this.x, y = this.y, z = this.z;
    const e = m.elements;
    const w = 1 / (e[3] * x + e[7] * y + e[11] * z + e[15]);
    this.x = (e[0] * x + e[4] * y + e[8] * z + e[12]) * w;
    this.y = (e[1] * x + e[5] * y + e[9] * z + e[13]) * w;
    this.z = (e[2] * x + e[6] * y + e[10] * z + e[14]) * w;
    return this;
  }
  /**
   * Applies the given Quaternion to this vector.
   *
   * @param {Quaternion} q - The Quaternion (assumed to be normalized).
   * @return {Vector3} A reference to this vector.
   */
  applyQuaternion(q) {
    const vx = this.x, vy = this.y, vz = this.z;
    const qx = q.x, qy = q.y, qz = q.z, qw = q.w;
    const tx = 2 * (qy * vz - qz * vy);
    const ty = 2 * (qz * vx - qx * vz);
    const tz = 2 * (qx * vy - qy * vx);
    this.x = vx + qw * tx + qy * tz - qz * ty;
    this.y = vy + qw * ty + qz * tx - qx * tz;
    this.z = vz + qw * tz + qx * ty - qy * tx;
    return this;
  }
  /**
   * Projects this vector from world space into the camera's normalized
   * device coordinate (NDC) space.
   *
   * @param {Camera} camera - The camera.
   * @return {Vector3} A reference to this vector.
   */
  project(camera) {
    return this.applyMatrix4(camera.matrixWorldInverse).applyMatrix4(camera.projectionMatrix);
  }
  /**
   * Unprojects this vector from the camera's normalized device coordinate (NDC)
   * space into world space.
   *
   * @param {Camera} camera - The camera.
   * @return {Vector3} A reference to this vector.
   */
  unproject(camera) {
    return this.applyMatrix4(camera.projectionMatrixInverse).applyMatrix4(camera.matrixWorld);
  }
  /**
   * Transforms this vector by the upper left 3x3 sub-matrix of the given 4x4 matrix,
   * and normalizes the result.
   *
   * @param {Matrix4} m - The matrix.
   * @return {Vector3} A reference to this vector.
   */
  transformDirection(m) {
    const x = this.x, y = this.y, z = this.z;
    const e = m.elements;
    this.x = e[0] * x + e[4] * y + e[8] * z;
    this.y = e[1] * x + e[5] * y + e[9] * z;
    this.z = e[2] * x + e[6] * y + e[10] * z;
    return this.normalize();
  }
  /**
   * Divides this instance by the given vector.
   *
   * @param {Vector3} v - The vector to divide.
   * @return {Vector3} A reference to this vector.
   */
  divide(v) {
    this.x /= v.x;
    this.y /= v.y;
    this.z /= v.z;
    return this;
  }
  /**
   * Divides this vector by the given scalar.
   *
   * @param {number} scalar - The scalar to divide.
   * @return {Vector3} A reference to this vector.
   */
  divideScalar(scalar) {
    return this.multiplyScalar(1 / scalar);
  }
  /**
   * If this vector's x, y or z value is greater than the given vector's x, y or z
   * value, replace that value with the corresponding min value.
   *
   * @param {Vector3} v - The vector.
   * @return {Vector3} A reference to this vector.
   */
  min(v) {
    this.x = Math.min(this.x, v.x);
    this.y = Math.min(this.y, v.y);
    this.z = Math.min(this.z, v.z);
    return this;
  }
  /**
   * If this vector's x, y or z value is less than the given vector's x, y or z
   * value, replace that value with the corresponding max value.
   *
   * @param {Vector3} v - The vector.
   * @return {Vector3} A reference to this vector.
   */
  max(v) {
    this.x = Math.max(this.x, v.x);
    this.y = Math.max(this.y, v.y);
    this.z = Math.max(this.z, v.z);
    return this;
  }
  /**
   * If this vector's x, y or z value is greater than the max vector's x, y or z
   * value, it is replaced by the corresponding value.
   * If this vector's x, y or z value is less than the min vector's x, y or z value,
   * it is replaced by the corresponding value.
   *
   * @param {Vector3} min - The minimum x, y and z values.
   * @param {Vector3} max - The maximum x, y and z values in the desired range.
   * @return {Vector3} A reference to this vector.
   */
  clamp(min, max) {
    this.x = clamp(this.x, min.x, max.x);
    this.y = clamp(this.y, min.y, max.y);
    this.z = clamp(this.z, min.z, max.z);
    return this;
  }
  /**
   * If this vector's x, y or z values are greater than the max value, they are
   * replaced by the max value.
   * If this vector's x, y or z values are less than the min value, they are
   * replaced by the min value.
   *
   * @param {number} minVal - The minimum value the components will be clamped to.
   * @param {number} maxVal - The maximum value the components will be clamped to.
   * @return {Vector3} A reference to this vector.
   */
  clampScalar(minVal, maxVal) {
    this.x = clamp(this.x, minVal, maxVal);
    this.y = clamp(this.y, minVal, maxVal);
    this.z = clamp(this.z, minVal, maxVal);
    return this;
  }
  /**
   * If this vector's length is greater than the max value, it is replaced by
   * the max value.
   * If this vector's length is less than the min value, it is replaced by the
   * min value.
   *
   * @param {number} min - The minimum value the vector length will be clamped to.
   * @param {number} max - The maximum value the vector length will be clamped to.
   * @return {Vector3} A reference to this vector.
   */
  clampLength(min, max) {
    const length = this.length();
    return this.divideScalar(length || 1).multiplyScalar(clamp(length, min, max));
  }
  /**
   * The components of this vector are rounded down to the nearest integer value.
   *
   * @return {Vector3} A reference to this vector.
   */
  floor() {
    this.x = Math.floor(this.x);
    this.y = Math.floor(this.y);
    this.z = Math.floor(this.z);
    return this;
  }
  /**
   * The components of this vector are rounded up to the nearest integer value.
   *
   * @return {Vector3} A reference to this vector.
   */
  ceil() {
    this.x = Math.ceil(this.x);
    this.y = Math.ceil(this.y);
    this.z = Math.ceil(this.z);
    return this;
  }
  /**
   * The components of this vector are rounded to the nearest integer value
   *
   * @return {Vector3} A reference to this vector.
   */
  round() {
    this.x = Math.round(this.x);
    this.y = Math.round(this.y);
    this.z = Math.round(this.z);
    return this;
  }
  /**
   * The components of this vector are rounded towards zero (up if negative,
   * down if positive) to an integer value.
   *
   * @return {Vector3} A reference to this vector.
   */
  roundToZero() {
    this.x = Math.trunc(this.x);
    this.y = Math.trunc(this.y);
    this.z = Math.trunc(this.z);
    return this;
  }
  /**
   * Inverts this vector - i.e. sets x = -x, y = -y and z = -z.
   *
   * @return {Vector3} A reference to this vector.
   */
  negate() {
    this.x = -this.x;
    this.y = -this.y;
    this.z = -this.z;
    return this;
  }
  /**
   * Calculates the dot product of the given vector with this instance.
   *
   * @param {Vector3} v - The vector to compute the dot product with.
   * @return {number} The result of the dot product.
   */
  dot(v) {
    return this.x * v.x + this.y * v.y + this.z * v.z;
  }
  /**
   * Computes the square of the Euclidean length (straight-line length) from
   * (0, 0, 0) to (x, y, z). If you are comparing the lengths of vectors, you should
   * compare the length squared instead as it is slightly more efficient to calculate.
   *
   * @return {number} The square length of this vector.
   */
  lengthSq() {
    return this.x * this.x + this.y * this.y + this.z * this.z;
  }
  /**
   * Computes the  Euclidean length (straight-line length) from (0, 0, 0) to (x, y, z).
   *
   * @return {number} The length of this vector.
   */
  length() {
    return Math.sqrt(this.x * this.x + this.y * this.y + this.z * this.z);
  }
  /**
   * Computes the Manhattan length of this vector.
   *
   * @return {number} The length of this vector.
   */
  manhattanLength() {
    return Math.abs(this.x) + Math.abs(this.y) + Math.abs(this.z);
  }
  /**
   * Converts this vector to a unit vector - that is, sets it equal to a vector
   * with the same direction as this one, but with a vector length of `1`.
   *
   * @return {Vector3} A reference to this vector.
   */
  normalize() {
    return this.divideScalar(this.length() || 1);
  }
  /**
   * Sets this vector to a vector with the same direction as this one, but
   * with the specified length.
   *
   * @param {number} length - The new length of this vector.
   * @return {Vector3} A reference to this vector.
   */
  setLength(length) {
    return this.normalize().multiplyScalar(length);
  }
  /**
   * Linearly interpolates between the given vector and this instance, where
   * alpha is the percent distance along the line - alpha = 0 will be this
   * vector, and alpha = 1 will be the given one.
   *
   * @param {Vector3} v - The vector to interpolate towards.
   * @param {number} alpha - The interpolation factor, typically in the closed interval `[0, 1]`.
   * @return {Vector3} A reference to this vector.
   */
  lerp(v, alpha) {
    this.x += (v.x - this.x) * alpha;
    this.y += (v.y - this.y) * alpha;
    this.z += (v.z - this.z) * alpha;
    return this;
  }
  /**
   * Linearly interpolates between the given vectors, where alpha is the percent
   * distance along the line - alpha = 0 will be first vector, and alpha = 1 will
   * be the second one. The result is stored in this instance.
   *
   * @param {Vector3} v1 - The first vector.
   * @param {Vector3} v2 - The second vector.
   * @param {number} alpha - The interpolation factor, typically in the closed interval `[0, 1]`.
   * @return {Vector3} A reference to this vector.
   */
  lerpVectors(v1, v2, alpha) {
    this.x = v1.x + (v2.x - v1.x) * alpha;
    this.y = v1.y + (v2.y - v1.y) * alpha;
    this.z = v1.z + (v2.z - v1.z) * alpha;
    return this;
  }
  /**
   * Calculates the cross product of this vector and the given one (in that order)
   * and stores the result in this instance.
   *
   * @param {Vector3} v - The vector to compute the cross product with.
   * @return {Vector3} A reference to this vector.
   */
  cross(v) {
    return this.crossVectors(this, v);
  }
  /**
   * Calculates the cross product of the given vectors and stores the result
   * in this instance.
   *
   * @param {Vector3} a - The first vector.
   * @param {Vector3} b - The second vector.
   * @return {Vector3} A reference to this vector.
   */
  crossVectors(a, b) {
    const ax = a.x, ay = a.y, az = a.z;
    const bx = b.x, by = b.y, bz = b.z;
    this.x = ay * bz - az * by;
    this.y = az * bx - ax * bz;
    this.z = ax * by - ay * bx;
    return this;
  }
  /**
   * Projects this vector onto the given one.
   *
   * @param {Vector3} v - The vector to project to.
   * @return {Vector3} A reference to this vector.
   */
  projectOnVector(v) {
    const denominator = v.lengthSq();
    if (denominator === 0) return this.set(0, 0, 0);
    const scalar = v.dot(this) / denominator;
    return this.copy(v).multiplyScalar(scalar);
  }
  /**
   * Projects this vector onto a plane by subtracting this
   * vector projected onto the plane's normal from this vector.
   *
   * @param {Vector3} planeNormal - The plane normal.
   * @return {Vector3} A reference to this vector.
   */
  projectOnPlane(planeNormal) {
    _vector$c.copy(this).projectOnVector(planeNormal);
    return this.sub(_vector$c);
  }
  /**
   * Reflects this vector off a plane orthogonal to the given normal vector.
   *
   * @param {Vector3} normal - The (normalized) normal vector.
   * @return {Vector3} A reference to this vector.
   */
  reflect(normal) {
    return this.sub(_vector$c.copy(normal).multiplyScalar(2 * this.dot(normal)));
  }
  /**
   * Returns the angle between the given vector and this instance in radians.
   *
   * @param {Vector3} v - The vector to compute the angle with.
   * @return {number} The angle in radians.
   */
  angleTo(v) {
    const denominator = Math.sqrt(this.lengthSq() * v.lengthSq());
    if (denominator === 0) return Math.PI / 2;
    const theta = this.dot(v) / denominator;
    return Math.acos(clamp(theta, -1, 1));
  }
  /**
   * Computes the distance from the given vector to this instance.
   *
   * @param {Vector3} v - The vector to compute the distance to.
   * @return {number} The distance.
   */
  distanceTo(v) {
    return Math.sqrt(this.distanceToSquared(v));
  }
  /**
   * Computes the squared distance from the given vector to this instance.
   * If you are just comparing the distance with another distance, you should compare
   * the distance squared instead as it is slightly more efficient to calculate.
   *
   * @param {Vector3} v - The vector to compute the squared distance to.
   * @return {number} The squared distance.
   */
  distanceToSquared(v) {
    const dx = this.x - v.x, dy = this.y - v.y, dz = this.z - v.z;
    return dx * dx + dy * dy + dz * dz;
  }
  /**
   * Computes the Manhattan distance from the given vector to this instance.
   *
   * @param {Vector3} v - The vector to compute the Manhattan distance to.
   * @return {number} The Manhattan distance.
   */
  manhattanDistanceTo(v) {
    return Math.abs(this.x - v.x) + Math.abs(this.y - v.y) + Math.abs(this.z - v.z);
  }
  /**
   * Sets the vector components from the given spherical coordinates.
   *
   * @param {Spherical} s - The spherical coordinates.
   * @return {Vector3} A reference to this vector.
   */
  setFromSpherical(s) {
    return this.setFromSphericalCoords(s.radius, s.phi, s.theta);
  }
  /**
   * Sets the vector components from the given spherical coordinates.
   *
   * @param {number} radius - The radius.
   * @param {number} phi - The phi angle in radians.
   * @param {number} theta - The theta angle in radians.
   * @return {Vector3} A reference to this vector.
   */
  setFromSphericalCoords(radius, phi, theta) {
    const sinPhiRadius = Math.sin(phi) * radius;
    this.x = sinPhiRadius * Math.sin(theta);
    this.y = Math.cos(phi) * radius;
    this.z = sinPhiRadius * Math.cos(theta);
    return this;
  }
  /**
   * Sets the vector components from the given cylindrical coordinates.
   *
   * @param {Cylindrical} c - The cylindrical coordinates.
   * @return {Vector3} A reference to this vector.
   */
  setFromCylindrical(c) {
    return this.setFromCylindricalCoords(c.radius, c.theta, c.y);
  }
  /**
   * Sets the vector components from the given cylindrical coordinates.
   *
   * @param {number} radius - The radius.
   * @param {number} theta - The theta angle in radians.
   * @param {number} y - The y value.
   * @return {Vector3} A reference to this vector.
   */
  setFromCylindricalCoords(radius, theta, y) {
    this.x = radius * Math.sin(theta);
    this.y = y;
    this.z = radius * Math.cos(theta);
    return this;
  }
  /**
   * Sets the vector components to the position elements of the
   * given transformation matrix.
   *
   * @param {Matrix4} m - The 4x4 matrix.
   * @return {Vector3} A reference to this vector.
   */
  setFromMatrixPosition(m) {
    const e = m.elements;
    this.x = e[12];
    this.y = e[13];
    this.z = e[14];
    return this;
  }
  /**
   * Sets the vector components to the scale elements of the
   * given transformation matrix.
   *
   * @param {Matrix4} m - The 4x4 matrix.
   * @return {Vector3} A reference to this vector.
   */
  setFromMatrixScale(m) {
    const sx = this.setFromMatrixColumn(m, 0).length();
    const sy = this.setFromMatrixColumn(m, 1).length();
    const sz = this.setFromMatrixColumn(m, 2).length();
    this.x = sx;
    this.y = sy;
    this.z = sz;
    return this;
  }
  /**
   * Sets the vector components from the specified matrix column.
   *
   * @param {Matrix4} m - The 4x4 matrix.
   * @param {number} index - The column index.
   * @return {Vector3} A reference to this vector.
   */
  setFromMatrixColumn(m, index) {
    return this.fromArray(m.elements, index * 4);
  }
  /**
   * Sets the vector components from the specified matrix column.
   *
   * @param {Matrix3} m - The 3x3 matrix.
   * @param {number} index - The column index.
   * @return {Vector3} A reference to this vector.
   */
  setFromMatrix3Column(m, index) {
    return this.fromArray(m.elements, index * 3);
  }
  /**
   * Sets the vector components from the given Euler angles.
   *
   * @param {Euler} e - The Euler angles to set.
   * @return {Vector3} A reference to this vector.
   */
  setFromEuler(e) {
    this.x = e._x;
    this.y = e._y;
    this.z = e._z;
    return this;
  }
  /**
   * Sets the vector components from the RGB components of the
   * given color.
   *
   * @param {Color} c - The color to set.
   * @return {Vector3} A reference to this vector.
   */
  setFromColor(c) {
    this.x = c.r;
    this.y = c.g;
    this.z = c.b;
    return this;
  }
  /**
   * Returns `true` if this vector is equal with the given one.
   *
   * @param {Vector3} v - The vector to test for equality.
   * @return {boolean} Whether this vector is equal with the given one.
   */
  equals(v) {
    return v.x === this.x && v.y === this.y && v.z === this.z;
  }
  /**
   * Sets this vector's x value to be `array[ offset ]`, y value to be `array[ offset + 1 ]`
   * and z value to be `array[ offset + 2 ]`.
   *
   * @param {Array<number>} array - An array holding the vector component values.
   * @param {number} [offset=0] - The offset into the array.
   * @return {Vector3} A reference to this vector.
   */
  fromArray(array, offset = 0) {
    this.x = array[offset];
    this.y = array[offset + 1];
    this.z = array[offset + 2];
    return this;
  }
  /**
   * Writes the components of this vector to the given array. If no array is provided,
   * the method returns a new instance.
   *
   * @param {Array<number>} [array=[]] - The target array holding the vector components.
   * @param {number} [offset=0] - Index of the first element in the array.
   * @return {Array<number>} The vector components.
   */
  toArray(array = [], offset = 0) {
    array[offset] = this.x;
    array[offset + 1] = this.y;
    array[offset + 2] = this.z;
    return array;
  }
  /**
   * Sets the components of this vector from the given buffer attribute.
   *
   * @param {BufferAttribute} attribute - The buffer attribute holding vector data.
   * @param {number} index - The index into the attribute.
   * @return {Vector3} A reference to this vector.
   */
  fromBufferAttribute(attribute, index) {
    this.x = attribute.getX(index);
    this.y = attribute.getY(index);
    this.z = attribute.getZ(index);
    return this;
  }
  /**
   * Sets each component of this vector to a pseudo-random value between `0` and
   * `1`, excluding `1`.
   *
   * @return {Vector3} A reference to this vector.
   */
  random() {
    this.x = Math.random();
    this.y = Math.random();
    this.z = Math.random();
    return this;
  }
  /**
   * Sets this vector to a uniformly random point on a unit sphere.
   *
   * @return {Vector3} A reference to this vector.
   */
  randomDirection() {
    const theta = Math.random() * Math.PI * 2;
    const u = Math.random() * 2 - 1;
    const c = Math.sqrt(1 - u * u);
    this.x = c * Math.cos(theta);
    this.y = u;
    this.z = c * Math.sin(theta);
    return this;
  }
  *[Symbol.iterator]() {
    yield this.x;
    yield this.y;
    yield this.z;
  }
};
var _vector$c = /* @__PURE__ */ new Vector3();
var _quaternion$5 = /* @__PURE__ */ new Quaternion();
var Matrix3 = class {
  static {
    this.prototype.isMatrix3 = true;
  }
  /**
   * Constructs a new 3x3 matrix. The arguments are supposed to be
   * in row-major order. If no arguments are provided, the constructor
   * initializes the matrix as an identity matrix.
   *
   * @param {number} [n11] - 1-1 matrix element.
   * @param {number} [n12] - 1-2 matrix element.
   * @param {number} [n13] - 1-3 matrix element.
   * @param {number} [n21] - 2-1 matrix element.
   * @param {number} [n22] - 2-2 matrix element.
   * @param {number} [n23] - 2-3 matrix element.
   * @param {number} [n31] - 3-1 matrix element.
   * @param {number} [n32] - 3-2 matrix element.
   * @param {number} [n33] - 3-3 matrix element.
   */
  constructor(n11, n12, n13, n21, n22, n23, n31, n32, n33) {
    this.elements = [
      1,
      0,
      0,
      0,
      1,
      0,
      0,
      0,
      1
    ];
    if (n11 !== void 0) {
      this.set(n11, n12, n13, n21, n22, n23, n31, n32, n33);
    }
  }
  /**
   * Sets the elements of the matrix.The arguments are supposed to be
   * in row-major order.
   *
   * @param {number} [n11] - 1-1 matrix element.
   * @param {number} [n12] - 1-2 matrix element.
   * @param {number} [n13] - 1-3 matrix element.
   * @param {number} [n21] - 2-1 matrix element.
   * @param {number} [n22] - 2-2 matrix element.
   * @param {number} [n23] - 2-3 matrix element.
   * @param {number} [n31] - 3-1 matrix element.
   * @param {number} [n32] - 3-2 matrix element.
   * @param {number} [n33] - 3-3 matrix element.
   * @return {Matrix3} A reference to this matrix.
   */
  set(n11, n12, n13, n21, n22, n23, n31, n32, n33) {
    const te = this.elements;
    te[0] = n11;
    te[1] = n21;
    te[2] = n31;
    te[3] = n12;
    te[4] = n22;
    te[5] = n32;
    te[6] = n13;
    te[7] = n23;
    te[8] = n33;
    return this;
  }
  /**
   * Sets this matrix to the 3x3 identity matrix.
   *
   * @return {Matrix3} A reference to this matrix.
   */
  identity() {
    this.set(
      1,
      0,
      0,
      0,
      1,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Copies the values of the given matrix to this instance.
   *
   * @param {Matrix3} m - The matrix to copy.
   * @return {Matrix3} A reference to this matrix.
   */
  copy(m) {
    const te = this.elements;
    const me = m.elements;
    te[0] = me[0];
    te[1] = me[1];
    te[2] = me[2];
    te[3] = me[3];
    te[4] = me[4];
    te[5] = me[5];
    te[6] = me[6];
    te[7] = me[7];
    te[8] = me[8];
    return this;
  }
  /**
   * Extracts the basis of this matrix into the three axis vectors provided.
   *
   * @param {Vector3} xAxis - The basis's x axis.
   * @param {Vector3} yAxis - The basis's y axis.
   * @param {Vector3} zAxis - The basis's z axis.
   * @return {Matrix3} A reference to this matrix.
   */
  extractBasis(xAxis, yAxis, zAxis) {
    xAxis.setFromMatrix3Column(this, 0);
    yAxis.setFromMatrix3Column(this, 1);
    zAxis.setFromMatrix3Column(this, 2);
    return this;
  }
  /**
   * Set this matrix to the upper 3x3 matrix of the given 4x4 matrix.
   *
   * @param {Matrix4} m - The 4x4 matrix.
   * @return {Matrix3} A reference to this matrix.
   */
  setFromMatrix4(m) {
    const me = m.elements;
    this.set(
      me[0],
      me[4],
      me[8],
      me[1],
      me[5],
      me[9],
      me[2],
      me[6],
      me[10]
    );
    return this;
  }
  /**
   * Post-multiplies this matrix by the given 3x3 matrix.
   *
   * @param {Matrix3} m - The matrix to multiply with.
   * @return {Matrix3} A reference to this matrix.
   */
  multiply(m) {
    return this.multiplyMatrices(this, m);
  }
  /**
   * Pre-multiplies this matrix by the given 3x3 matrix.
   *
   * @param {Matrix3} m - The matrix to multiply with.
   * @return {Matrix3} A reference to this matrix.
   */
  premultiply(m) {
    return this.multiplyMatrices(m, this);
  }
  /**
   * Multiples the given 3x3 matrices and stores the result
   * in this matrix.
   *
   * @param {Matrix3} a - The first matrix.
   * @param {Matrix3} b - The second matrix.
   * @return {Matrix3} A reference to this matrix.
   */
  multiplyMatrices(a, b) {
    const ae = a.elements;
    const be = b.elements;
    const te = this.elements;
    const a11 = ae[0], a12 = ae[3], a13 = ae[6];
    const a21 = ae[1], a22 = ae[4], a23 = ae[7];
    const a31 = ae[2], a32 = ae[5], a33 = ae[8];
    const b11 = be[0], b12 = be[3], b13 = be[6];
    const b21 = be[1], b22 = be[4], b23 = be[7];
    const b31 = be[2], b32 = be[5], b33 = be[8];
    te[0] = a11 * b11 + a12 * b21 + a13 * b31;
    te[3] = a11 * b12 + a12 * b22 + a13 * b32;
    te[6] = a11 * b13 + a12 * b23 + a13 * b33;
    te[1] = a21 * b11 + a22 * b21 + a23 * b31;
    te[4] = a21 * b12 + a22 * b22 + a23 * b32;
    te[7] = a21 * b13 + a22 * b23 + a23 * b33;
    te[2] = a31 * b11 + a32 * b21 + a33 * b31;
    te[5] = a31 * b12 + a32 * b22 + a33 * b32;
    te[8] = a31 * b13 + a32 * b23 + a33 * b33;
    return this;
  }
  /**
   * Multiplies every component of the matrix by the given scalar.
   *
   * @param {number} s - The scalar.
   * @return {Matrix3} A reference to this matrix.
   */
  multiplyScalar(s) {
    const te = this.elements;
    te[0] *= s;
    te[3] *= s;
    te[6] *= s;
    te[1] *= s;
    te[4] *= s;
    te[7] *= s;
    te[2] *= s;
    te[5] *= s;
    te[8] *= s;
    return this;
  }
  /**
   * Computes and returns the determinant of this matrix.
   *
   * @return {number} The determinant.
   */
  determinant() {
    const te = this.elements;
    const a = te[0], b = te[1], c = te[2], d = te[3], e = te[4], f = te[5], g = te[6], h = te[7], i = te[8];
    return a * e * i - a * f * h - b * d * i + b * f * g + c * d * h - c * e * g;
  }
  /**
   * Inverts this matrix, using the [analytic method](https://en.wikipedia.org/wiki/Invertible_matrix#Analytic_solution).
   * You can not invert with a determinant of zero. If you attempt this, the method produces
   * a zero matrix instead.
   *
   * @return {Matrix3} A reference to this matrix.
   */
  invert() {
    const te = this.elements, n11 = te[0], n21 = te[1], n31 = te[2], n12 = te[3], n22 = te[4], n32 = te[5], n13 = te[6], n23 = te[7], n33 = te[8], t11 = n33 * n22 - n32 * n23, t12 = n32 * n13 - n33 * n12, t13 = n23 * n12 - n22 * n13, det = n11 * t11 + n21 * t12 + n31 * t13;
    if (det === 0) return this.set(0, 0, 0, 0, 0, 0, 0, 0, 0);
    const detInv = 1 / det;
    te[0] = t11 * detInv;
    te[1] = (n31 * n23 - n33 * n21) * detInv;
    te[2] = (n32 * n21 - n31 * n22) * detInv;
    te[3] = t12 * detInv;
    te[4] = (n33 * n11 - n31 * n13) * detInv;
    te[5] = (n31 * n12 - n32 * n11) * detInv;
    te[6] = t13 * detInv;
    te[7] = (n21 * n13 - n23 * n11) * detInv;
    te[8] = (n22 * n11 - n21 * n12) * detInv;
    return this;
  }
  /**
   * Transposes this matrix in place.
   *
   * @return {Matrix3} A reference to this matrix.
   */
  transpose() {
    let tmp;
    const m = this.elements;
    tmp = m[1];
    m[1] = m[3];
    m[3] = tmp;
    tmp = m[2];
    m[2] = m[6];
    m[6] = tmp;
    tmp = m[5];
    m[5] = m[7];
    m[7] = tmp;
    return this;
  }
  /**
   * Computes the normal matrix which is the inverse transpose of the upper
   * left 3x3 portion of the given 4x4 matrix.
   *
   * @param {Matrix4} matrix4 - The 4x4 matrix.
   * @return {Matrix3} A reference to this matrix.
   */
  getNormalMatrix(matrix4) {
    return this.setFromMatrix4(matrix4).invert().transpose();
  }
  /**
   * Transposes this matrix into the supplied array, and returns itself unchanged.
   *
   * @param {Array<number>} r - An array to store the transposed matrix elements.
   * @return {Matrix3} A reference to this matrix.
   */
  transposeIntoArray(r) {
    const m = this.elements;
    r[0] = m[0];
    r[1] = m[3];
    r[2] = m[6];
    r[3] = m[1];
    r[4] = m[4];
    r[5] = m[7];
    r[6] = m[2];
    r[7] = m[5];
    r[8] = m[8];
    return this;
  }
  /**
   * Sets the UV transform matrix from offset, repeat, rotation, and center.
   *
   * @param {number} tx - Offset x.
   * @param {number} ty - Offset y.
   * @param {number} sx - Repeat x.
   * @param {number} sy - Repeat y.
   * @param {number} rotation - Rotation, in radians. Positive values rotate counterclockwise.
   * @param {number} cx - Center x of rotation.
   * @param {number} cy - Center y of rotation
   * @return {Matrix3} A reference to this matrix.
   */
  setUvTransform(tx, ty, sx, sy, rotation, cx, cy) {
    const c = Math.cos(rotation);
    const s = Math.sin(rotation);
    this.set(
      sx * c,
      sx * s,
      -sx * (c * cx + s * cy) + cx + tx,
      -sy * s,
      sy * c,
      -sy * (-s * cx + c * cy) + cy + ty,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Scales this matrix with the given scalar values.
   *
   * @deprecated
   * @param {number} sx - The amount to scale in the X axis.
   * @param {number} sy - The amount to scale in the Y axis.
   * @return {Matrix3} A reference to this matrix.
   */
  scale(sx, sy) {
    warnOnce("Matrix3: .scale() is deprecated. Use .makeScale() instead.");
    this.premultiply(_m3.makeScale(sx, sy));
    return this;
  }
  /**
   * Rotates this matrix by the given angle.
   *
   * @deprecated
   * @param {number} theta - The rotation in radians.
   * @return {Matrix3} A reference to this matrix.
   */
  rotate(theta) {
    warnOnce("Matrix3: .rotate() is deprecated. Use .makeRotation() instead.");
    this.premultiply(_m3.makeRotation(-theta));
    return this;
  }
  /**
   * Translates this matrix by the given scalar values.
   *
   * @deprecated
   * @param {number} tx - The amount to translate in the X axis.
   * @param {number} ty - The amount to translate in the Y axis.
   * @return {Matrix3} A reference to this matrix.
   */
  translate(tx, ty) {
    warnOnce("Matrix3: .translate() is deprecated. Use .makeTranslation() instead.");
    this.premultiply(_m3.makeTranslation(tx, ty));
    return this;
  }
  // for 2D Transforms
  /**
   * Sets this matrix as a 2D translation transform.
   *
   * @param {number|Vector2} x - The amount to translate in the X axis or alternatively a translation vector.
   * @param {number} y - The amount to translate in the Y axis.
   * @return {Matrix3} A reference to this matrix.
   */
  makeTranslation(x, y) {
    if (x.isVector2) {
      this.set(
        1,
        0,
        x.x,
        0,
        1,
        x.y,
        0,
        0,
        1
      );
    } else {
      this.set(
        1,
        0,
        x,
        0,
        1,
        y,
        0,
        0,
        1
      );
    }
    return this;
  }
  /**
   * Sets this matrix as a 2D rotational transformation.
   *
   * @param {number} theta - The rotation in radians.
   * @return {Matrix3} A reference to this matrix.
   */
  makeRotation(theta) {
    const c = Math.cos(theta);
    const s = Math.sin(theta);
    this.set(
      c,
      -s,
      0,
      s,
      c,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Sets this matrix as a 2D scale transform.
   *
   * @param {number} x - The amount to scale in the X axis.
   * @param {number} y - The amount to scale in the Y axis.
   * @return {Matrix3} A reference to this matrix.
   */
  makeScale(x, y) {
    this.set(
      x,
      0,
      0,
      0,
      y,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Returns `true` if this matrix is equal with the given one.
   *
   * @param {Matrix3} matrix - The matrix to test for equality.
   * @return {boolean} Whether this matrix is equal with the given one.
   */
  equals(matrix) {
    const te = this.elements;
    const me = matrix.elements;
    for (let i = 0; i < 9; i++) {
      if (te[i] !== me[i]) return false;
    }
    return true;
  }
  /**
   * Sets the elements of the matrix from the given array.
   *
   * @param {Array<number>} array - The matrix elements in column-major order.
   * @param {number} [offset=0] - Index of the first element in the array.
   * @return {Matrix3} A reference to this matrix.
   */
  fromArray(array, offset = 0) {
    for (let i = 0; i < 9; i++) {
      this.elements[i] = array[i + offset];
    }
    return this;
  }
  /**
   * Writes the elements of this matrix to the given array. If no array is provided,
   * the method returns a new instance.
   *
   * @param {Array<number>} [array=[]] - The target array holding the matrix elements in column-major order.
   * @param {number} [offset=0] - Index of the first element in the array.
   * @return {Array<number>} The matrix elements in column-major order.
   */
  toArray(array = [], offset = 0) {
    const te = this.elements;
    array[offset] = te[0];
    array[offset + 1] = te[1];
    array[offset + 2] = te[2];
    array[offset + 3] = te[3];
    array[offset + 4] = te[4];
    array[offset + 5] = te[5];
    array[offset + 6] = te[6];
    array[offset + 7] = te[7];
    array[offset + 8] = te[8];
    return array;
  }
  /**
   * Returns a matrix with copied values from this instance.
   *
   * @return {Matrix3} A clone of this instance.
   */
  clone() {
    return new this.constructor().fromArray(this.elements);
  }
};
var _m3 = /* @__PURE__ */ new Matrix3();
var LINEAR_REC709_TO_XYZ = /* @__PURE__ */ new Matrix3().set(
  0.4123908,
  0.3575843,
  0.1804808,
  0.212639,
  0.7151687,
  0.0721923,
  0.0193308,
  0.1191948,
  0.9505322
);
var XYZ_TO_LINEAR_REC709 = /* @__PURE__ */ new Matrix3().set(
  3.2409699,
  -1.5373832,
  -0.4986108,
  -0.9692436,
  1.8759675,
  0.0415551,
  0.0556301,
  -0.203977,
  1.0569715
);
function createColorManagement() {
  const ColorManagement2 = {
    enabled: true,
    workingColorSpace: LinearSRGBColorSpace,
    /**
     * Implementations of supported color spaces.
     *
     * Required:
     *	- primaries: chromaticity coordinates [ rx ry gx gy bx by ]
     *	- whitePoint: reference white [ x y ]
     *	- transfer: transfer function (pre-defined)
     *	- toXYZ: Matrix3 RGB to XYZ transform
     *	- fromXYZ: Matrix3 XYZ to RGB transform
     *	- luminanceCoefficients: RGB luminance coefficients
     *
     * Optional:
     *  - outputColorSpaceConfig: { drawingBufferColorSpace: ColorSpace, toneMappingMode: 'extended' | 'standard' }
     *  - workingColorSpaceConfig: { unpackColorSpace: ColorSpace }
     *
     * Reference:
     * - https://www.russellcottrell.com/photo/matrixCalculator.htm
     */
    spaces: {},
    convert: function(color, sourceColorSpace, targetColorSpace) {
      if (this.enabled === false || sourceColorSpace === targetColorSpace || !sourceColorSpace || !targetColorSpace) {
        return color;
      }
      if (this.spaces[sourceColorSpace].transfer === SRGBTransfer) {
        color.r = SRGBToLinear(color.r);
        color.g = SRGBToLinear(color.g);
        color.b = SRGBToLinear(color.b);
      }
      if (this.spaces[sourceColorSpace].primaries !== this.spaces[targetColorSpace].primaries) {
        color.applyMatrix3(this.spaces[sourceColorSpace].toXYZ);
        color.applyMatrix3(this.spaces[targetColorSpace].fromXYZ);
      }
      if (this.spaces[targetColorSpace].transfer === SRGBTransfer) {
        color.r = LinearToSRGB(color.r);
        color.g = LinearToSRGB(color.g);
        color.b = LinearToSRGB(color.b);
      }
      return color;
    },
    workingToColorSpace: function(color, targetColorSpace) {
      return this.convert(color, this.workingColorSpace, targetColorSpace);
    },
    colorSpaceToWorking: function(color, sourceColorSpace) {
      return this.convert(color, sourceColorSpace, this.workingColorSpace);
    },
    getPrimaries: function(colorSpace) {
      return this.spaces[colorSpace].primaries;
    },
    getTransfer: function(colorSpace) {
      if (colorSpace === NoColorSpace) return LinearTransfer;
      return this.spaces[colorSpace].transfer;
    },
    getToneMappingMode: function(colorSpace) {
      return this.spaces[colorSpace].outputColorSpaceConfig.toneMappingMode || "standard";
    },
    getLuminanceCoefficients: function(target, colorSpace = this.workingColorSpace) {
      return target.fromArray(this.spaces[colorSpace].luminanceCoefficients);
    },
    define: function(colorSpaces) {
      Object.assign(this.spaces, colorSpaces);
    },
    // Internal APIs
    _getMatrix: function(targetMatrix, sourceColorSpace, targetColorSpace) {
      return targetMatrix.copy(this.spaces[targetColorSpace].fromXYZ).multiply(this.spaces[sourceColorSpace].toXYZ);
    },
    _getDrawingBufferColorSpace: function(colorSpace) {
      return this.spaces[colorSpace].outputColorSpaceConfig.drawingBufferColorSpace;
    },
    _getUnpackColorSpace: function(colorSpace = this.workingColorSpace) {
      return this.spaces[colorSpace].workingColorSpaceConfig.unpackColorSpace;
    }
  };
  const REC709_PRIMARIES = [0.64, 0.33, 0.3, 0.6, 0.15, 0.06];
  const REC709_LUMINANCE_COEFFICIENTS = [0.2126, 0.7152, 0.0722];
  const D65 = [0.3127, 0.329];
  ColorManagement2.define({
    [LinearSRGBColorSpace]: {
      primaries: REC709_PRIMARIES,
      whitePoint: D65,
      transfer: LinearTransfer,
      toXYZ: LINEAR_REC709_TO_XYZ,
      fromXYZ: XYZ_TO_LINEAR_REC709,
      luminanceCoefficients: REC709_LUMINANCE_COEFFICIENTS,
      workingColorSpaceConfig: { unpackColorSpace: SRGBColorSpace },
      outputColorSpaceConfig: { drawingBufferColorSpace: SRGBColorSpace }
    },
    [SRGBColorSpace]: {
      primaries: REC709_PRIMARIES,
      whitePoint: D65,
      transfer: SRGBTransfer,
      toXYZ: LINEAR_REC709_TO_XYZ,
      fromXYZ: XYZ_TO_LINEAR_REC709,
      luminanceCoefficients: REC709_LUMINANCE_COEFFICIENTS,
      outputColorSpaceConfig: { drawingBufferColorSpace: SRGBColorSpace }
    }
  });
  return ColorManagement2;
}
var ColorManagement = /* @__PURE__ */ createColorManagement();
function SRGBToLinear(c) {
  return c < 0.04045 ? c * 0.0773993808 : Math.pow(c * 0.9478672986 + 0.0521327014, 2.4);
}
function LinearToSRGB(c) {
  return c < 31308e-7 ? c * 12.92 : 1.055 * Math.pow(c, 0.41666) - 0.055;
}
var _canvas;
var ImageUtils = class {
  /**
   * Returns a data URI containing a representation of the given image.
   *
   * @param {(HTMLImageElement|HTMLCanvasElement)} image - The image object.
   * @param {string} [type='image/png'] - Indicates the image format.
   * @return {string} The data URI.
   */
  static getDataURL(image, type2 = "image/png") {
    if (/^data:/i.test(image.src)) {
      return image.src;
    }
    if (typeof HTMLCanvasElement === "undefined") {
      return image.src;
    }
    let canvas;
    if (image instanceof HTMLCanvasElement) {
      canvas = image;
    } else {
      if (_canvas === void 0) _canvas = createElementNS("canvas");
      _canvas.width = image.width;
      _canvas.height = image.height;
      const context = _canvas.getContext("2d");
      if (image instanceof ImageData) {
        context.putImageData(image, 0, 0);
      } else {
        context.drawImage(image, 0, 0, image.width, image.height);
      }
      canvas = _canvas;
    }
    return canvas.toDataURL(type2);
  }
  /**
   * Converts the given sRGB image data to linear color space.
   *
   * @param {(HTMLImageElement|HTMLCanvasElement|ImageBitmap|Object)} image - The image object.
   * @return {HTMLCanvasElement|Object} The converted image.
   */
  static sRGBToLinear(image) {
    if (typeof HTMLImageElement !== "undefined" && image instanceof HTMLImageElement || typeof HTMLCanvasElement !== "undefined" && image instanceof HTMLCanvasElement || typeof ImageBitmap !== "undefined" && image instanceof ImageBitmap) {
      const canvas = createElementNS("canvas");
      canvas.width = image.width;
      canvas.height = image.height;
      const context = canvas.getContext("2d");
      context.drawImage(image, 0, 0, image.width, image.height);
      const imageData = context.getImageData(0, 0, image.width, image.height);
      const data = imageData.data;
      for (let i = 0; i < data.length; i++) {
        data[i] = SRGBToLinear(data[i] / 255) * 255;
      }
      context.putImageData(imageData, 0, 0);
      return canvas;
    } else if (image.data) {
      const data = image.data.slice(0);
      for (let i = 0; i < data.length; i++) {
        if (data instanceof Uint8Array || data instanceof Uint8ClampedArray) {
          data[i] = Math.floor(SRGBToLinear(data[i] / 255) * 255);
        } else {
          data[i] = SRGBToLinear(data[i]);
        }
      }
      return {
        data,
        width: image.width,
        height: image.height
      };
    } else {
      warn("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied.");
      return image;
    }
  }
};
var _sourceId = 0;
var TextureSource = class {
  /**
   * Constructs a new texture source.
   *
   * @param {any} [data=null] - The data definition of a texture.
   */
  constructor(data = null) {
    this.isTextureSource = true;
    Object.defineProperty(this, "id", { value: _sourceId++ });
    this.uuid = generateUUID();
    this.data = data;
    this.dataReady = true;
    this.version = 0;
  }
  /**
   * Returns the dimensions of the source into the given target vector.
   *
   * @param {(Vector2|Vector3)} target - The target object the result is written into.
   * @return {(Vector2|Vector3)} The dimensions of the source.
   */
  getSize(target) {
    const data = this.data;
    if (typeof HTMLVideoElement !== "undefined" && data instanceof HTMLVideoElement) {
      target.set(data.videoWidth, data.videoHeight, 0);
    } else if (typeof VideoFrame !== "undefined" && data instanceof VideoFrame) {
      target.set(data.displayWidth, data.displayHeight, 0);
    } else if (data !== null) {
      target.set(data.width || 0, data.height || 0, data.depth || 0);
    } else {
      target.set(0, 0, 0);
    }
    return target;
  }
  /**
   * When the property is set to `true`, the engine allocates the memory
   * for the texture (if necessary) and triggers the actual texture upload
   * to the GPU next time the source is used.
   *
   * @type {boolean}
   * @default false
   * @param {boolean} value
   */
  set needsUpdate(value) {
    if (value === true) this.version++;
  }
  /**
   * Serializes the source into JSON.
   *
   * @param {?(Object|string)} meta - An optional value holding meta information about the serialization.
   * @return {Object} A JSON object representing the serialized source.
   * @see {@link ObjectLoader#parse}
   */
  toJSON(meta) {
    const isRootObject = meta === void 0 || typeof meta === "string";
    if (!isRootObject && meta.images[this.uuid] !== void 0) {
      return meta.images[this.uuid];
    }
    const output = {
      uuid: this.uuid,
      url: ""
    };
    const data = this.data;
    if (data !== null) {
      let url;
      if (Array.isArray(data)) {
        url = [];
        for (let i = 0, l = data.length; i < l; i++) {
          if (data[i].isDataTexture) {
            url.push(serializeImage(data[i].image));
          } else {
            url.push(serializeImage(data[i]));
          }
        }
      } else {
        url = serializeImage(data);
      }
      output.url = url;
    }
    if (!isRootObject) {
      meta.images[this.uuid] = output;
    }
    return output;
  }
};
function serializeImage(image) {
  if (typeof HTMLImageElement !== "undefined" && image instanceof HTMLImageElement || typeof HTMLCanvasElement !== "undefined" && image instanceof HTMLCanvasElement || typeof ImageBitmap !== "undefined" && image instanceof ImageBitmap) {
    return ImageUtils.getDataURL(image);
  } else {
    if (image.data) {
      return {
        data: Array.from(image.data),
        width: image.width,
        height: image.height,
        type: image.data.constructor.name
      };
    } else {
      warn("Texture: Unable to serialize Texture.");
      return {};
    }
  }
}
var _textureId = 0;
var _tempVec3 = /* @__PURE__ */ new Vector3();
var Texture = class _Texture extends EventDispatcher {
  /**
   * Constructs a new texture.
   *
   * @param {?Object} [image=Texture.DEFAULT_IMAGE] - The image holding the texture data.
   * @param {number} [mapping=Texture.DEFAULT_MAPPING] - The texture mapping.
   * @param {number} [wrapS=ClampToEdgeWrapping] - The wrapS value.
   * @param {number} [wrapT=ClampToEdgeWrapping] - The wrapT value.
   * @param {number} [magFilter=LinearFilter] - The mag filter value.
   * @param {number} [minFilter=LinearMipmapLinearFilter] - The min filter value.
   * @param {number} [format=RGBAFormat] - The texture format.
   * @param {number} [type=UnsignedByteType] - The texture type.
   * @param {number} [anisotropy=Texture.DEFAULT_ANISOTROPY] - The anisotropy value.
   * @param {string} [colorSpace=NoColorSpace] - The color space.
   */
  constructor(image = _Texture.DEFAULT_IMAGE, mapping = _Texture.DEFAULT_MAPPING, wrapS = ClampToEdgeWrapping, wrapT = ClampToEdgeWrapping, magFilter = LinearFilter, minFilter = LinearMipmapLinearFilter, format = RGBAFormat, type2 = UnsignedByteType, anisotropy = _Texture.DEFAULT_ANISOTROPY, colorSpace = NoColorSpace) {
    super();
    this.isTexture = true;
    Object.defineProperty(this, "id", { value: _textureId++ });
    this.uuid = generateUUID();
    this.name = "";
    this.source = new TextureSource(image);
    this.mipmaps = [];
    this.mapping = mapping;
    this.channel = 0;
    this.wrapS = wrapS;
    this.wrapT = wrapT;
    this.magFilter = magFilter;
    this.minFilter = minFilter;
    this.anisotropy = anisotropy;
    this.format = format;
    this.internalFormat = null;
    this.type = type2;
    this.offset = new Vector2(0, 0);
    this.repeat = new Vector2(1, 1);
    this.center = new Vector2(0, 0);
    this.rotation = 0;
    this.matrixAutoUpdate = true;
    this.matrix = new Matrix3();
    this.generateMipmaps = true;
    this.mipmapsAutoUpdate = true;
    this.premultiplyAlpha = false;
    this.flipY = true;
    this.unpackAlignment = 4;
    this.colorSpace = colorSpace;
    this.userData = {};
    this.updateRanges = [];
    this.version = 0;
    this.onUpdate = null;
    this.renderTarget = null;
    this.isRenderTargetTexture = false;
    this.isArrayTexture = image && image.depth && image.depth > 1 ? true : false;
    this.pmremVersion = 0;
    this.isPMREMTexture = false;
    this.normalized = false;
  }
  /**
   * The width of the texture in pixels. Returns `0` for cube textures (whose
   * `image` is an array) and when no image is set.
   */
  get width() {
    return this.source.getSize(_tempVec3).x;
  }
  /**
   * The height of the texture in pixels. Returns `0` for cube textures (whose
   * `image` is an array) and when no image is set.
   */
  get height() {
    return this.source.getSize(_tempVec3).y;
  }
  /**
   * The depth of the texture in pixels, read from `image.depth`. Returns `0` if the
   * image has no depth, e.g. for cube textures and image, canvas or video sources.
   */
  get depth() {
    return this.source.getSize(_tempVec3).z;
  }
  /**
   * The image object holding the texture data.
   *
   * @type {?Object}
   */
  get image() {
    return this.source.data;
  }
  set image(value) {
    this.source.data = value;
  }
  /**
   * Updates the texture transformation matrix from the properties {@link Texture#offset},
   * {@link Texture#repeat}, {@link Texture#rotation}, and {@link Texture#center}.
   */
  updateMatrix() {
    this.matrix.setUvTransform(this.offset.x, this.offset.y, this.repeat.x, this.repeat.y, this.rotation, this.center.x, this.center.y);
  }
  /**
   * Adds a range of data in the data texture to be updated on the GPU.
   *
   * Update ranges assume four components per texel, so they currently only work with `RGBAFormat`.
   * Each range must stay within a single row of the texture. To update several rows, add one
   * range per row. Update ranges are only supported in `WebGLRenderer`.
   *
   * @param {number} start - Index of the first array element to update.
   * @param {number} count - The number of array elements to update.
   */
  addUpdateRange(start, count) {
    this.updateRanges.push({ start, count });
  }
  /**
   * Clears the update ranges.
   */
  clearUpdateRanges() {
    this.updateRanges.length = 0;
  }
  /**
   * Returns a new texture with copied values from this instance.
   *
   * @return {Texture} A clone of this instance.
   */
  clone() {
    return new this.constructor().copy(this);
  }
  /**
   * Copies the values of the given texture to this instance.
   *
   * @param {Texture} source - The texture to copy.
   * @return {Texture} A reference to this instance.
   */
  copy(source) {
    this.name = source.name;
    this.source = source.source;
    this.mipmaps = source.mipmaps.slice(0);
    this.mapping = source.mapping;
    this.channel = source.channel;
    this.wrapS = source.wrapS;
    this.wrapT = source.wrapT;
    this.magFilter = source.magFilter;
    this.minFilter = source.minFilter;
    this.anisotropy = source.anisotropy;
    this.format = source.format;
    this.internalFormat = source.internalFormat;
    this.type = source.type;
    this.normalized = source.normalized;
    this.offset.copy(source.offset);
    this.repeat.copy(source.repeat);
    this.center.copy(source.center);
    this.rotation = source.rotation;
    this.matrixAutoUpdate = source.matrixAutoUpdate;
    this.matrix.copy(source.matrix);
    this.generateMipmaps = source.generateMipmaps;
    this.mipmapsAutoUpdate = source.mipmapsAutoUpdate;
    this.premultiplyAlpha = source.premultiplyAlpha;
    this.flipY = source.flipY;
    this.unpackAlignment = source.unpackAlignment;
    this.colorSpace = source.colorSpace;
    this.renderTarget = source.renderTarget;
    this.isRenderTargetTexture = source.isRenderTargetTexture;
    this.isPMREMTexture = source.isPMREMTexture;
    this.isArrayTexture = source.isArrayTexture;
    this.userData = JSON.parse(JSON.stringify(source.userData));
    this.needsUpdate = true;
    return this;
  }
  /**
   * Sets this texture's properties based on `values`.
   * @param {Object} values - A container with texture parameters.
   */
  setValues(values) {
    for (const key in values) {
      const newValue = values[key];
      if (newValue === void 0) {
        warn(`Texture.setValues(): parameter '${key}' has value of undefined.`);
        continue;
      }
      const currentValue = this[key];
      if (currentValue === void 0) {
        warn(`Texture.setValues(): property '${key}' does not exist.`);
        continue;
      }
      if (currentValue && newValue && (currentValue.isVector2 && newValue.isVector2)) {
        currentValue.copy(newValue);
      } else if (currentValue && newValue && (currentValue.isVector3 && newValue.isVector3)) {
        currentValue.copy(newValue);
      } else if (currentValue && newValue && (currentValue.isMatrix3 && newValue.isMatrix3)) {
        currentValue.copy(newValue);
      } else {
        this[key] = newValue;
      }
    }
  }
  /**
   * Serializes the texture into JSON.
   *
   * @param {?(Object|string)} meta - An optional value holding meta information about the serialization.
   * @return {Object} A JSON object representing the serialized texture.
   * @see {@link ObjectLoader#parse}
   */
  toJSON(meta) {
    const isRootObject = meta === void 0 || typeof meta === "string";
    if (!isRootObject && meta.textures[this.uuid] !== void 0) {
      return meta.textures[this.uuid];
    }
    const output = {
      metadata: {
        version: 4.7,
        type: "Texture",
        generator: "Texture.toJSON"
      },
      uuid: this.uuid,
      name: this.name,
      image: this.source.toJSON(meta).uuid,
      mapping: this.mapping,
      channel: this.channel,
      repeat: [this.repeat.x, this.repeat.y],
      offset: [this.offset.x, this.offset.y],
      center: [this.center.x, this.center.y],
      rotation: this.rotation,
      wrap: [this.wrapS, this.wrapT],
      format: this.format,
      internalFormat: this.internalFormat,
      type: this.type,
      normalized: this.normalized,
      colorSpace: this.colorSpace,
      minFilter: this.minFilter,
      magFilter: this.magFilter,
      anisotropy: this.anisotropy,
      flipY: this.flipY,
      generateMipmaps: this.generateMipmaps,
      mipmapsAutoUpdate: this.mipmapsAutoUpdate,
      premultiplyAlpha: this.premultiplyAlpha,
      unpackAlignment: this.unpackAlignment
    };
    if (Object.keys(this.userData).length > 0) output.userData = this.userData;
    if (!isRootObject) {
      meta.textures[this.uuid] = output;
    }
    return output;
  }
  /**
   * Frees the GPU-related resources allocated by this instance. Call this
   * method whenever this instance is no longer used in your app.
   *
   * Textures that belong to a render target are managed by the render target.
   * Calling this method on such a texture only dispatches the dispose event but
   * does not free any GPU resources. Use {@link RenderTarget#dispose} instead.
   *
   * @fires Texture#dispose
   */
  dispose() {
    this.dispatchEvent({ type: "dispose" });
  }
  /**
   * Transforms the given uv vector with the textures uv transformation matrix.
   *
   * @param {Vector2} uv - The uv vector.
   * @return {Vector2} The transformed uv vector.
   */
  transformUv(uv) {
    if (this.mapping !== UVMapping) return uv;
    uv.applyMatrix3(this.matrix);
    if (uv.x < 0 || uv.x > 1) {
      switch (this.wrapS) {
        case RepeatWrapping:
          uv.x = uv.x - Math.floor(uv.x);
          break;
        case ClampToEdgeWrapping:
          uv.x = uv.x < 0 ? 0 : 1;
          break;
        case MirroredRepeatWrapping:
          if (Math.abs(Math.floor(uv.x) % 2) === 1) {
            uv.x = Math.ceil(uv.x) - uv.x;
          } else {
            uv.x = uv.x - Math.floor(uv.x);
          }
          break;
      }
    }
    if (uv.y < 0 || uv.y > 1) {
      switch (this.wrapT) {
        case RepeatWrapping:
          uv.y = uv.y - Math.floor(uv.y);
          break;
        case ClampToEdgeWrapping:
          uv.y = uv.y < 0 ? 0 : 1;
          break;
        case MirroredRepeatWrapping:
          if (Math.abs(Math.floor(uv.y) % 2) === 1) {
            uv.y = Math.ceil(uv.y) - uv.y;
          } else {
            uv.y = uv.y - Math.floor(uv.y);
          }
          break;
      }
    }
    if (this.flipY) {
      uv.y = 1 - uv.y;
    }
    return uv;
  }
  /**
   * Setting this property to `true` indicates the engine the texture
   * must be updated in the next render. This triggers a texture upload
   * to the GPU and ensures correct texture parameter configuration.
   *
   * @type {boolean}
   * @default false
   * @param {boolean} value
   */
  set needsUpdate(value) {
    if (value === true) {
      this.version++;
      this.source.needsUpdate = true;
    }
  }
  /**
   * Setting this property to `true` indicates the engine the PMREM
   * must be regenerated. Note that `WebGLRenderer` only honors this
   * property for render target textures.
   *
   * @type {boolean}
   * @default false
   * @param {boolean} value
   */
  set needsPMREMUpdate(value) {
    if (value === true) {
      this.pmremVersion++;
    }
  }
};
Texture.DEFAULT_IMAGE = null;
Texture.DEFAULT_MAPPING = UVMapping;
Texture.DEFAULT_ANISOTROPY = 1;
var Vector4 = class {
  static {
    this.prototype.isVector4 = true;
  }
  /**
   * Constructs a new 4D vector.
   *
   * @param {number} [x=0] - The x value of this vector.
   * @param {number} [y=0] - The y value of this vector.
   * @param {number} [z=0] - The z value of this vector.
   * @param {number} [w=1] - The w value of this vector.
   */
  constructor(x = 0, y = 0, z = 0, w = 1) {
    this.x = x;
    this.y = y;
    this.z = z;
    this.w = w;
  }
  /**
   * Alias for {@link Vector4#z}.
   *
   * @type {number}
   */
  get width() {
    return this.z;
  }
  set width(value) {
    this.z = value;
  }
  /**
   * Alias for {@link Vector4#w}.
   *
   * @type {number}
   */
  get height() {
    return this.w;
  }
  set height(value) {
    this.w = value;
  }
  /**
   * Sets the vector components.
   *
   * @param {number} x - The value of the x component.
   * @param {number} y - The value of the y component.
   * @param {number} z - The value of the z component.
   * @param {number} w - The value of the w component.
   * @return {Vector4} A reference to this vector.
   */
  set(x, y, z, w) {
    this.x = x;
    this.y = y;
    this.z = z;
    this.w = w;
    return this;
  }
  /**
   * Sets the vector components to the same value.
   *
   * @param {number} scalar - The value to set for all vector components.
   * @return {Vector4} A reference to this vector.
   */
  setScalar(scalar) {
    this.x = scalar;
    this.y = scalar;
    this.z = scalar;
    this.w = scalar;
    return this;
  }
  /**
   * Sets the vector's x component to the given value
   *
   * @param {number} x - The value to set.
   * @return {Vector4} A reference to this vector.
   */
  setX(x) {
    this.x = x;
    return this;
  }
  /**
   * Sets the vector's y component to the given value
   *
   * @param {number} y - The value to set.
   * @return {Vector4} A reference to this vector.
   */
  setY(y) {
    this.y = y;
    return this;
  }
  /**
   * Sets the vector's z component to the given value
   *
   * @param {number} z - The value to set.
   * @return {Vector4} A reference to this vector.
   */
  setZ(z) {
    this.z = z;
    return this;
  }
  /**
   * Sets the vector's w component to the given value
   *
   * @param {number} w - The value to set.
   * @return {Vector4} A reference to this vector.
   */
  setW(w) {
    this.w = w;
    return this;
  }
  /**
   * Allows to set a vector component with an index.
   *
   * @param {number} index - The component index. `0` equals to x, `1` equals to y,
   * `2` equals to z, `3` equals to w.
   * @param {number} value - The value to set.
   * @return {Vector4} A reference to this vector.
   */
  setComponent(index, value) {
    switch (index) {
      case 0:
        this.x = value;
        break;
      case 1:
        this.y = value;
        break;
      case 2:
        this.z = value;
        break;
      case 3:
        this.w = value;
        break;
      default:
        throw new Error("THREE.Vector4: index is out of range: " + index);
    }
    return this;
  }
  /**
   * Returns the value of the vector component which matches the given index.
   *
   * @param {number} index - The component index. `0` equals to x, `1` equals to y,
   * `2` equals to z, `3` equals to w.
   * @return {number} A vector component value.
   */
  getComponent(index) {
    switch (index) {
      case 0:
        return this.x;
      case 1:
        return this.y;
      case 2:
        return this.z;
      case 3:
        return this.w;
      default:
        throw new Error("THREE.Vector4: index is out of range: " + index);
    }
  }
  /**
   * Returns a new vector with copied values from this instance.
   *
   * @return {Vector4} A clone of this instance.
   */
  clone() {
    return new this.constructor(this.x, this.y, this.z, this.w);
  }
  /**
   * Copies the values of the given vector to this instance.
   *
   * @param {Vector3|Vector4} v - The vector to copy.
   * @return {Vector4} A reference to this vector.
   */
  copy(v) {
    this.x = v.x;
    this.y = v.y;
    this.z = v.z;
    this.w = v.w !== void 0 ? v.w : 1;
    return this;
  }
  /**
   * Adds the given vector to this instance.
   *
   * @param {Vector4} v - The vector to add.
   * @return {Vector4} A reference to this vector.
   */
  add(v) {
    this.x += v.x;
    this.y += v.y;
    this.z += v.z;
    this.w += v.w;
    return this;
  }
  /**
   * Adds the given scalar value to all components of this instance.
   *
   * @param {number} s - The scalar to add.
   * @return {Vector4} A reference to this vector.
   */
  addScalar(s) {
    this.x += s;
    this.y += s;
    this.z += s;
    this.w += s;
    return this;
  }
  /**
   * Adds the given vectors and stores the result in this instance.
   *
   * @param {Vector4} a - The first vector.
   * @param {Vector4} b - The second vector.
   * @return {Vector4} A reference to this vector.
   */
  addVectors(a, b) {
    this.x = a.x + b.x;
    this.y = a.y + b.y;
    this.z = a.z + b.z;
    this.w = a.w + b.w;
    return this;
  }
  /**
   * Adds the given vector scaled by the given factor to this instance.
   *
   * @param {Vector4} v - The vector.
   * @param {number} s - The factor that scales `v`.
   * @return {Vector4} A reference to this vector.
   */
  addScaledVector(v, s) {
    this.x += v.x * s;
    this.y += v.y * s;
    this.z += v.z * s;
    this.w += v.w * s;
    return this;
  }
  /**
   * Subtracts the given vector from this instance.
   *
   * @param {Vector4} v - The vector to subtract.
   * @return {Vector4} A reference to this vector.
   */
  sub(v) {
    this.x -= v.x;
    this.y -= v.y;
    this.z -= v.z;
    this.w -= v.w;
    return this;
  }
  /**
   * Subtracts the given scalar value from all components of this instance.
   *
   * @param {number} s - The scalar to subtract.
   * @return {Vector4} A reference to this vector.
   */
  subScalar(s) {
    this.x -= s;
    this.y -= s;
    this.z -= s;
    this.w -= s;
    return this;
  }
  /**
   * Subtracts the given vectors and stores the result in this instance.
   *
   * @param {Vector4} a - The first vector.
   * @param {Vector4} b - The second vector.
   * @return {Vector4} A reference to this vector.
   */
  subVectors(a, b) {
    this.x = a.x - b.x;
    this.y = a.y - b.y;
    this.z = a.z - b.z;
    this.w = a.w - b.w;
    return this;
  }
  /**
   * Multiplies the given vector with this instance.
   *
   * @param {Vector4} v - The vector to multiply.
   * @return {Vector4} A reference to this vector.
   */
  multiply(v) {
    this.x *= v.x;
    this.y *= v.y;
    this.z *= v.z;
    this.w *= v.w;
    return this;
  }
  /**
   * Multiplies the given scalar value with all components of this instance.
   *
   * @param {number} scalar - The scalar to multiply.
   * @return {Vector4} A reference to this vector.
   */
  multiplyScalar(scalar) {
    this.x *= scalar;
    this.y *= scalar;
    this.z *= scalar;
    this.w *= scalar;
    return this;
  }
  /**
   * Multiplies this vector with the given 4x4 matrix.
   *
   * @param {Matrix4} m - The 4x4 matrix.
   * @return {Vector4} A reference to this vector.
   */
  applyMatrix4(m) {
    const x = this.x, y = this.y, z = this.z, w = this.w;
    const e = m.elements;
    this.x = e[0] * x + e[4] * y + e[8] * z + e[12] * w;
    this.y = e[1] * x + e[5] * y + e[9] * z + e[13] * w;
    this.z = e[2] * x + e[6] * y + e[10] * z + e[14] * w;
    this.w = e[3] * x + e[7] * y + e[11] * z + e[15] * w;
    return this;
  }
  /**
   * Divides this instance by the given vector.
   *
   * @param {Vector4} v - The vector to divide.
   * @return {Vector4} A reference to this vector.
   */
  divide(v) {
    this.x /= v.x;
    this.y /= v.y;
    this.z /= v.z;
    this.w /= v.w;
    return this;
  }
  /**
   * Divides this vector by the given scalar.
   *
   * @param {number} scalar - The scalar to divide.
   * @return {Vector4} A reference to this vector.
   */
  divideScalar(scalar) {
    return this.multiplyScalar(1 / scalar);
  }
  /**
   * Sets the x, y and z components of this
   * vector to the quaternion's axis and w to the angle.
   *
   * @param {Quaternion} q - The Quaternion to set.
   * @return {Vector4} A reference to this vector.
   */
  setAxisAngleFromQuaternion(q) {
    const qw = clamp(q.w, -1, 1);
    this.w = 2 * Math.acos(qw);
    const s = Math.sqrt(1 - qw * qw);
    if (s < 1e-4) {
      this.x = 1;
      this.y = 0;
      this.z = 0;
    } else {
      this.x = q.x / s;
      this.y = q.y / s;
      this.z = q.z / s;
    }
    return this;
  }
  /**
   * Sets the x, y and z components of this
   * vector to the axis of rotation and w to the angle.
   *
   * @param {Matrix4} m - A 4x4 matrix of which the upper left 3x3 matrix is a pure rotation matrix.
   * @return {Vector4} A reference to this vector.
   */
  setAxisAngleFromRotationMatrix(m) {
    let angle, x, y, z;
    const epsilon = 0.01, epsilon2 = 0.1, te = m.elements, m11 = te[0], m12 = te[4], m13 = te[8], m21 = te[1], m22 = te[5], m23 = te[9], m31 = te[2], m32 = te[6], m33 = te[10];
    if (Math.abs(m12 - m21) < epsilon && Math.abs(m13 - m31) < epsilon && Math.abs(m23 - m32) < epsilon) {
      if (Math.abs(m12 + m21) < epsilon2 && Math.abs(m13 + m31) < epsilon2 && Math.abs(m23 + m32) < epsilon2 && Math.abs(m11 + m22 + m33 - 3) < epsilon2) {
        this.set(1, 0, 0, 0);
        return this;
      }
      angle = Math.PI;
      const xx = (m11 + 1) / 2;
      const yy = (m22 + 1) / 2;
      const zz = (m33 + 1) / 2;
      const xy = (m12 + m21) / 4;
      const xz = (m13 + m31) / 4;
      const yz = (m23 + m32) / 4;
      if (xx > yy && xx > zz) {
        if (xx < epsilon) {
          x = 0;
          y = 0.707106781;
          z = 0.707106781;
        } else {
          x = Math.sqrt(xx);
          y = xy / x;
          z = xz / x;
        }
      } else if (yy > zz) {
        if (yy < epsilon) {
          x = 0.707106781;
          y = 0;
          z = 0.707106781;
        } else {
          y = Math.sqrt(yy);
          x = xy / y;
          z = yz / y;
        }
      } else {
        if (zz < epsilon) {
          x = 0.707106781;
          y = 0.707106781;
          z = 0;
        } else {
          z = Math.sqrt(zz);
          x = xz / z;
          y = yz / z;
        }
      }
      this.set(x, y, z, angle);
      return this;
    }
    let s = Math.sqrt((m32 - m23) * (m32 - m23) + (m13 - m31) * (m13 - m31) + (m21 - m12) * (m21 - m12));
    if (Math.abs(s) < 1e-3) s = 1;
    this.x = (m32 - m23) / s;
    this.y = (m13 - m31) / s;
    this.z = (m21 - m12) / s;
    this.w = Math.acos((m11 + m22 + m33 - 1) / 2);
    return this;
  }
  /**
   * Sets the vector components to the position elements of the
   * given transformation matrix.
   *
   * @param {Matrix4} m - The 4x4 matrix.
   * @return {Vector4} A reference to this vector.
   */
  setFromMatrixPosition(m) {
    const e = m.elements;
    this.x = e[12];
    this.y = e[13];
    this.z = e[14];
    this.w = e[15];
    return this;
  }
  /**
   * If this vector's x, y, z or w value is greater than the given vector's x, y, z or w
   * value, replace that value with the corresponding min value.
   *
   * @param {Vector4} v - The vector.
   * @return {Vector4} A reference to this vector.
   */
  min(v) {
    this.x = Math.min(this.x, v.x);
    this.y = Math.min(this.y, v.y);
    this.z = Math.min(this.z, v.z);
    this.w = Math.min(this.w, v.w);
    return this;
  }
  /**
   * If this vector's x, y, z or w value is less than the given vector's x, y, z or w
   * value, replace that value with the corresponding max value.
   *
   * @param {Vector4} v - The vector.
   * @return {Vector4} A reference to this vector.
   */
  max(v) {
    this.x = Math.max(this.x, v.x);
    this.y = Math.max(this.y, v.y);
    this.z = Math.max(this.z, v.z);
    this.w = Math.max(this.w, v.w);
    return this;
  }
  /**
   * If this vector's x, y, z or w value is greater than the max vector's x, y, z or w
   * value, it is replaced by the corresponding value.
   * If this vector's x, y, z or w value is less than the min vector's x, y, z or w value,
   * it is replaced by the corresponding value.
   *
   * @param {Vector4} min - The minimum x, y and z values.
   * @param {Vector4} max - The maximum x, y and z values in the desired range.
   * @return {Vector4} A reference to this vector.
   */
  clamp(min, max) {
    this.x = clamp(this.x, min.x, max.x);
    this.y = clamp(this.y, min.y, max.y);
    this.z = clamp(this.z, min.z, max.z);
    this.w = clamp(this.w, min.w, max.w);
    return this;
  }
  /**
   * If this vector's x, y, z or w values are greater than the max value, they are
   * replaced by the max value.
   * If this vector's x, y, z or w values are less than the min value, they are
   * replaced by the min value.
   *
   * @param {number} minVal - The minimum value the components will be clamped to.
   * @param {number} maxVal - The maximum value the components will be clamped to.
   * @return {Vector4} A reference to this vector.
   */
  clampScalar(minVal, maxVal) {
    this.x = clamp(this.x, minVal, maxVal);
    this.y = clamp(this.y, minVal, maxVal);
    this.z = clamp(this.z, minVal, maxVal);
    this.w = clamp(this.w, minVal, maxVal);
    return this;
  }
  /**
   * If this vector's length is greater than the max value, it is replaced by
   * the max value.
   * If this vector's length is less than the min value, it is replaced by the
   * min value.
   *
   * @param {number} min - The minimum value the vector length will be clamped to.
   * @param {number} max - The maximum value the vector length will be clamped to.
   * @return {Vector4} A reference to this vector.
   */
  clampLength(min, max) {
    const length = this.length();
    return this.divideScalar(length || 1).multiplyScalar(clamp(length, min, max));
  }
  /**
   * The components of this vector are rounded down to the nearest integer value.
   *
   * @return {Vector4} A reference to this vector.
   */
  floor() {
    this.x = Math.floor(this.x);
    this.y = Math.floor(this.y);
    this.z = Math.floor(this.z);
    this.w = Math.floor(this.w);
    return this;
  }
  /**
   * The components of this vector are rounded up to the nearest integer value.
   *
   * @return {Vector4} A reference to this vector.
   */
  ceil() {
    this.x = Math.ceil(this.x);
    this.y = Math.ceil(this.y);
    this.z = Math.ceil(this.z);
    this.w = Math.ceil(this.w);
    return this;
  }
  /**
   * The components of this vector are rounded to the nearest integer value
   *
   * @return {Vector4} A reference to this vector.
   */
  round() {
    this.x = Math.round(this.x);
    this.y = Math.round(this.y);
    this.z = Math.round(this.z);
    this.w = Math.round(this.w);
    return this;
  }
  /**
   * The components of this vector are rounded towards zero (up if negative,
   * down if positive) to an integer value.
   *
   * @return {Vector4} A reference to this vector.
   */
  roundToZero() {
    this.x = Math.trunc(this.x);
    this.y = Math.trunc(this.y);
    this.z = Math.trunc(this.z);
    this.w = Math.trunc(this.w);
    return this;
  }
  /**
   * Inverts this vector - i.e. sets x = -x, y = -y, z = -z, w = -w.
   *
   * @return {Vector4} A reference to this vector.
   */
  negate() {
    this.x = -this.x;
    this.y = -this.y;
    this.z = -this.z;
    this.w = -this.w;
    return this;
  }
  /**
   * Calculates the dot product of the given vector with this instance.
   *
   * @param {Vector4} v - The vector to compute the dot product with.
   * @return {number} The result of the dot product.
   */
  dot(v) {
    return this.x * v.x + this.y * v.y + this.z * v.z + this.w * v.w;
  }
  /**
   * Computes the square of the Euclidean length (straight-line length) from
   * (0, 0, 0, 0) to (x, y, z, w). If you are comparing the lengths of vectors, you should
   * compare the length squared instead as it is slightly more efficient to calculate.
   *
   * @return {number} The square length of this vector.
   */
  lengthSq() {
    return this.x * this.x + this.y * this.y + this.z * this.z + this.w * this.w;
  }
  /**
   * Computes the  Euclidean length (straight-line length) from (0, 0, 0, 0) to (x, y, z, w).
   *
   * @return {number} The length of this vector.
   */
  length() {
    return Math.sqrt(this.x * this.x + this.y * this.y + this.z * this.z + this.w * this.w);
  }
  /**
   * Computes the Manhattan length of this vector.
   *
   * @return {number} The length of this vector.
   */
  manhattanLength() {
    return Math.abs(this.x) + Math.abs(this.y) + Math.abs(this.z) + Math.abs(this.w);
  }
  /**
   * Converts this vector to a unit vector - that is, sets it equal to a vector
   * with the same direction as this one, but with a vector length of `1`.
   *
   * @return {Vector4} A reference to this vector.
   */
  normalize() {
    return this.divideScalar(this.length() || 1);
  }
  /**
   * Sets this vector to a vector with the same direction as this one, but
   * with the specified length.
   *
   * @param {number} length - The new length of this vector.
   * @return {Vector4} A reference to this vector.
   */
  setLength(length) {
    return this.normalize().multiplyScalar(length);
  }
  /**
   * Linearly interpolates between the given vector and this instance, where
   * alpha is the percent distance along the line - alpha = 0 will be this
   * vector, and alpha = 1 will be the given one.
   *
   * @param {Vector4} v - The vector to interpolate towards.
   * @param {number} alpha - The interpolation factor, typically in the closed interval `[0, 1]`.
   * @return {Vector4} A reference to this vector.
   */
  lerp(v, alpha) {
    this.x += (v.x - this.x) * alpha;
    this.y += (v.y - this.y) * alpha;
    this.z += (v.z - this.z) * alpha;
    this.w += (v.w - this.w) * alpha;
    return this;
  }
  /**
   * Linearly interpolates between the given vectors, where alpha is the percent
   * distance along the line - alpha = 0 will be first vector, and alpha = 1 will
   * be the second one. The result is stored in this instance.
   *
   * @param {Vector4} v1 - The first vector.
   * @param {Vector4} v2 - The second vector.
   * @param {number} alpha - The interpolation factor, typically in the closed interval `[0, 1]`.
   * @return {Vector4} A reference to this vector.
   */
  lerpVectors(v1, v2, alpha) {
    this.x = v1.x + (v2.x - v1.x) * alpha;
    this.y = v1.y + (v2.y - v1.y) * alpha;
    this.z = v1.z + (v2.z - v1.z) * alpha;
    this.w = v1.w + (v2.w - v1.w) * alpha;
    return this;
  }
  /**
   * Returns `true` if this vector is equal with the given one.
   *
   * @param {Vector4} v - The vector to test for equality.
   * @return {boolean} Whether this vector is equal with the given one.
   */
  equals(v) {
    return v.x === this.x && v.y === this.y && v.z === this.z && v.w === this.w;
  }
  /**
   * Sets this vector's x value to be `array[ offset ]`, y value to be `array[ offset + 1 ]`,
   * z value to be `array[ offset + 2 ]`, w value to be `array[ offset + 3 ]`.
   *
   * @param {Array<number>} array - An array holding the vector component values.
   * @param {number} [offset=0] - The offset into the array.
   * @return {Vector4} A reference to this vector.
   */
  fromArray(array, offset = 0) {
    this.x = array[offset];
    this.y = array[offset + 1];
    this.z = array[offset + 2];
    this.w = array[offset + 3];
    return this;
  }
  /**
   * Writes the components of this vector to the given array. If no array is provided,
   * the method returns a new instance.
   *
   * @param {Array<number>} [array=[]] - The target array holding the vector components.
   * @param {number} [offset=0] - Index of the first element in the array.
   * @return {Array<number>} The vector components.
   */
  toArray(array = [], offset = 0) {
    array[offset] = this.x;
    array[offset + 1] = this.y;
    array[offset + 2] = this.z;
    array[offset + 3] = this.w;
    return array;
  }
  /**
   * Sets the components of this vector from the given buffer attribute.
   *
   * @param {BufferAttribute} attribute - The buffer attribute holding vector data.
   * @param {number} index - The index into the attribute.
   * @return {Vector4} A reference to this vector.
   */
  fromBufferAttribute(attribute, index) {
    this.x = attribute.getX(index);
    this.y = attribute.getY(index);
    this.z = attribute.getZ(index);
    this.w = attribute.getW(index);
    return this;
  }
  /**
   * Sets each component of this vector to a pseudo-random value between `0` and
   * `1`, excluding `1`.
   *
   * @return {Vector4} A reference to this vector.
   */
  random() {
    this.x = Math.random();
    this.y = Math.random();
    this.z = Math.random();
    this.w = Math.random();
    return this;
  }
  *[Symbol.iterator]() {
    yield this.x;
    yield this.y;
    yield this.z;
    yield this.w;
  }
};
var Matrix4 = class _Matrix4 {
  static {
    this.prototype.isMatrix4 = true;
  }
  /**
   * Constructs a new 4x4 matrix. The arguments are supposed to be
   * in row-major order. If no arguments are provided, the constructor
   * initializes the matrix as an identity matrix.
   *
   * @param {number} [n11] - 1-1 matrix element.
   * @param {number} [n12] - 1-2 matrix element.
   * @param {number} [n13] - 1-3 matrix element.
   * @param {number} [n14] - 1-4 matrix element.
   * @param {number} [n21] - 2-1 matrix element.
   * @param {number} [n22] - 2-2 matrix element.
   * @param {number} [n23] - 2-3 matrix element.
   * @param {number} [n24] - 2-4 matrix element.
   * @param {number} [n31] - 3-1 matrix element.
   * @param {number} [n32] - 3-2 matrix element.
   * @param {number} [n33] - 3-3 matrix element.
   * @param {number} [n34] - 3-4 matrix element.
   * @param {number} [n41] - 4-1 matrix element.
   * @param {number} [n42] - 4-2 matrix element.
   * @param {number} [n43] - 4-3 matrix element.
   * @param {number} [n44] - 4-4 matrix element.
   */
  constructor(n11, n12, n13, n14, n21, n22, n23, n24, n31, n32, n33, n34, n41, n42, n43, n44) {
    this.elements = [
      1,
      0,
      0,
      0,
      0,
      1,
      0,
      0,
      0,
      0,
      1,
      0,
      0,
      0,
      0,
      1
    ];
    if (n11 !== void 0) {
      this.set(n11, n12, n13, n14, n21, n22, n23, n24, n31, n32, n33, n34, n41, n42, n43, n44);
    }
  }
  /**
   * Sets the elements of the matrix.The arguments are supposed to be
   * in row-major order.
   *
   * @param {number} [n11] - 1-1 matrix element.
   * @param {number} [n12] - 1-2 matrix element.
   * @param {number} [n13] - 1-3 matrix element.
   * @param {number} [n14] - 1-4 matrix element.
   * @param {number} [n21] - 2-1 matrix element.
   * @param {number} [n22] - 2-2 matrix element.
   * @param {number} [n23] - 2-3 matrix element.
   * @param {number} [n24] - 2-4 matrix element.
   * @param {number} [n31] - 3-1 matrix element.
   * @param {number} [n32] - 3-2 matrix element.
   * @param {number} [n33] - 3-3 matrix element.
   * @param {number} [n34] - 3-4 matrix element.
   * @param {number} [n41] - 4-1 matrix element.
   * @param {number} [n42] - 4-2 matrix element.
   * @param {number} [n43] - 4-3 matrix element.
   * @param {number} [n44] - 4-4 matrix element.
   * @return {Matrix4} A reference to this matrix.
   */
  set(n11, n12, n13, n14, n21, n22, n23, n24, n31, n32, n33, n34, n41, n42, n43, n44) {
    const te = this.elements;
    te[0] = n11;
    te[4] = n12;
    te[8] = n13;
    te[12] = n14;
    te[1] = n21;
    te[5] = n22;
    te[9] = n23;
    te[13] = n24;
    te[2] = n31;
    te[6] = n32;
    te[10] = n33;
    te[14] = n34;
    te[3] = n41;
    te[7] = n42;
    te[11] = n43;
    te[15] = n44;
    return this;
  }
  /**
   * Sets this matrix to the 4x4 identity matrix.
   *
   * @return {Matrix4} A reference to this matrix.
   */
  identity() {
    this.set(
      1,
      0,
      0,
      0,
      0,
      1,
      0,
      0,
      0,
      0,
      1,
      0,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Returns a matrix with copied values from this instance.
   *
   * @return {Matrix4} A clone of this instance.
   */
  clone() {
    return new _Matrix4().fromArray(this.elements);
  }
  /**
   * Copies the values of the given matrix to this instance.
   *
   * @param {Matrix4} m - The matrix to copy.
   * @return {Matrix4} A reference to this matrix.
   */
  copy(m) {
    const te = this.elements;
    const me = m.elements;
    te[0] = me[0];
    te[1] = me[1];
    te[2] = me[2];
    te[3] = me[3];
    te[4] = me[4];
    te[5] = me[5];
    te[6] = me[6];
    te[7] = me[7];
    te[8] = me[8];
    te[9] = me[9];
    te[10] = me[10];
    te[11] = me[11];
    te[12] = me[12];
    te[13] = me[13];
    te[14] = me[14];
    te[15] = me[15];
    return this;
  }
  /**
   * Copies the translation component of the given matrix
   * into this matrix's translation component.
   *
   * @param {Matrix4} m - The matrix to copy the translation component.
   * @return {Matrix4} A reference to this matrix.
   */
  copyPosition(m) {
    const te = this.elements, me = m.elements;
    te[12] = me[12];
    te[13] = me[13];
    te[14] = me[14];
    return this;
  }
  /**
   * Sets the upper-left 3x3 elements of this matrix to the values of the given 3x3 matrix
   * and the remaining elements to the identity (the translation is reset).
   *
   * @param {Matrix3} m - The 3x3 matrix.
   * @return {Matrix4} A reference to this matrix.
   */
  setFromMatrix3(m) {
    const me = m.elements;
    this.set(
      me[0],
      me[3],
      me[6],
      0,
      me[1],
      me[4],
      me[7],
      0,
      me[2],
      me[5],
      me[8],
      0,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Extracts the basis vectors of this matrix into the three vectors provided.
   *
   * @param {Vector3} xAxis - The basis's x axis.
   * @param {Vector3} yAxis - The basis's y axis.
   * @param {Vector3} zAxis - The basis's z axis.
   * @return {Matrix4} A reference to this matrix.
   */
  extractBasis(xAxis, yAxis, zAxis) {
    if (this.determinantAffine() === 0) {
      xAxis.set(1, 0, 0);
      yAxis.set(0, 1, 0);
      zAxis.set(0, 0, 1);
      return this;
    }
    xAxis.setFromMatrixColumn(this, 0);
    yAxis.setFromMatrixColumn(this, 1);
    zAxis.setFromMatrixColumn(this, 2);
    return this;
  }
  /**
   * Sets the given basis vectors to this matrix.
   *
   * @param {Vector3} xAxis - The basis's x axis.
   * @param {Vector3} yAxis - The basis's y axis.
   * @param {Vector3} zAxis - The basis's z axis.
   * @return {Matrix4} A reference to this matrix.
   */
  makeBasis(xAxis, yAxis, zAxis) {
    this.set(
      xAxis.x,
      yAxis.x,
      zAxis.x,
      0,
      xAxis.y,
      yAxis.y,
      zAxis.y,
      0,
      xAxis.z,
      yAxis.z,
      zAxis.z,
      0,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Extracts the rotation component of the given matrix
   * into this matrix's rotation component.
   *
   * Note: This method does not support reflection matrices.
   *
   * @param {Matrix4} m - The matrix.
   * @return {Matrix4} A reference to this matrix.
   */
  extractRotation(m) {
    if (m.determinantAffine() === 0) {
      return this.identity();
    }
    const te = this.elements;
    const me = m.elements;
    const scaleX = 1 / _v1$7.setFromMatrixColumn(m, 0).length();
    const scaleY = 1 / _v1$7.setFromMatrixColumn(m, 1).length();
    const scaleZ = 1 / _v1$7.setFromMatrixColumn(m, 2).length();
    te[0] = me[0] * scaleX;
    te[1] = me[1] * scaleX;
    te[2] = me[2] * scaleX;
    te[3] = 0;
    te[4] = me[4] * scaleY;
    te[5] = me[5] * scaleY;
    te[6] = me[6] * scaleY;
    te[7] = 0;
    te[8] = me[8] * scaleZ;
    te[9] = me[9] * scaleZ;
    te[10] = me[10] * scaleZ;
    te[11] = 0;
    te[12] = 0;
    te[13] = 0;
    te[14] = 0;
    te[15] = 1;
    return this;
  }
  /**
   * Sets the rotation component (the upper left 3x3 matrix) of this matrix to
   * the rotation specified by the given Euler angles. The rest of
   * the matrix is set to the identity. Depending on the {@link Euler#order},
   * there are six possible outcomes. See [this page](https://en.wikipedia.org/wiki/Euler_angles#Rotation_matrix)
   * for a complete list.
   *
   * @param {Euler} euler - The Euler angles.
   * @return {Matrix4} A reference to this matrix.
   */
  makeRotationFromEuler(euler) {
    const te = this.elements;
    const x = euler.x, y = euler.y, z = euler.z;
    const a = Math.cos(x), b = Math.sin(x);
    const c = Math.cos(y), d = Math.sin(y);
    const e = Math.cos(z), f = Math.sin(z);
    if (euler.order === "XYZ") {
      const ae = a * e, af = a * f, be = b * e, bf = b * f;
      te[0] = c * e;
      te[4] = -c * f;
      te[8] = d;
      te[1] = af + be * d;
      te[5] = ae - bf * d;
      te[9] = -b * c;
      te[2] = bf - ae * d;
      te[6] = be + af * d;
      te[10] = a * c;
    } else if (euler.order === "YXZ") {
      const ce = c * e, cf = c * f, de = d * e, df = d * f;
      te[0] = ce + df * b;
      te[4] = de * b - cf;
      te[8] = a * d;
      te[1] = a * f;
      te[5] = a * e;
      te[9] = -b;
      te[2] = cf * b - de;
      te[6] = df + ce * b;
      te[10] = a * c;
    } else if (euler.order === "ZXY") {
      const ce = c * e, cf = c * f, de = d * e, df = d * f;
      te[0] = ce - df * b;
      te[4] = -a * f;
      te[8] = de + cf * b;
      te[1] = cf + de * b;
      te[5] = a * e;
      te[9] = df - ce * b;
      te[2] = -a * d;
      te[6] = b;
      te[10] = a * c;
    } else if (euler.order === "ZYX") {
      const ae = a * e, af = a * f, be = b * e, bf = b * f;
      te[0] = c * e;
      te[4] = be * d - af;
      te[8] = ae * d + bf;
      te[1] = c * f;
      te[5] = bf * d + ae;
      te[9] = af * d - be;
      te[2] = -d;
      te[6] = b * c;
      te[10] = a * c;
    } else if (euler.order === "YZX") {
      const ac = a * c, ad = a * d, bc = b * c, bd = b * d;
      te[0] = c * e;
      te[4] = bd - ac * f;
      te[8] = bc * f + ad;
      te[1] = f;
      te[5] = a * e;
      te[9] = -b * e;
      te[2] = -d * e;
      te[6] = ad * f + bc;
      te[10] = ac - bd * f;
    } else if (euler.order === "XZY") {
      const ac = a * c, ad = a * d, bc = b * c, bd = b * d;
      te[0] = c * e;
      te[4] = -f;
      te[8] = d * e;
      te[1] = ac * f + bd;
      te[5] = a * e;
      te[9] = ad * f - bc;
      te[2] = bc * f - ad;
      te[6] = b * e;
      te[10] = bd * f + ac;
    }
    te[3] = 0;
    te[7] = 0;
    te[11] = 0;
    te[12] = 0;
    te[13] = 0;
    te[14] = 0;
    te[15] = 1;
    return this;
  }
  /**
   * Sets the rotation component of this matrix to the rotation specified by
   * the given Quaternion as outlined [here](https://en.wikipedia.org/wiki/Rotation_matrix#Quaternion)
   * The rest of the matrix is set to the identity.
   *
   * @param {Quaternion} q - The Quaternion.
   * @return {Matrix4} A reference to this matrix.
   */
  makeRotationFromQuaternion(q) {
    return this.compose(_zero, q, _one);
  }
  /**
   * Sets the rotation component of the transformation matrix, looking from `eye` towards
   * `target`, and oriented by the up-direction. Following the camera convention, the
   * negative z-axis of the result points towards `target`. The translation is not modified.
   *
   * @param {Vector3} eye - The eye vector.
   * @param {Vector3} target - The target vector.
   * @param {Vector3} up - The up vector.
   * @return {Matrix4} A reference to this matrix.
   */
  lookAt(eye, target, up) {
    const te = this.elements;
    _z.subVectors(eye, target);
    if (_z.lengthSq() === 0) {
      _z.z = 1;
    }
    _z.normalize();
    _x.crossVectors(up, _z);
    if (_x.lengthSq() === 0) {
      if (Math.abs(up.z) === 1) {
        _z.x += 1e-4;
      } else {
        _z.z += 1e-4;
      }
      _z.normalize();
      _x.crossVectors(up, _z);
    }
    _x.normalize();
    _y.crossVectors(_z, _x);
    te[0] = _x.x;
    te[4] = _y.x;
    te[8] = _z.x;
    te[1] = _x.y;
    te[5] = _y.y;
    te[9] = _z.y;
    te[2] = _x.z;
    te[6] = _y.z;
    te[10] = _z.z;
    return this;
  }
  /**
   * Post-multiplies this matrix by the given 4x4 matrix.
   *
   * @param {Matrix4} m - The matrix to multiply with.
   * @return {Matrix4} A reference to this matrix.
   */
  multiply(m) {
    return this.multiplyMatrices(this, m);
  }
  /**
   * Pre-multiplies this matrix by the given 4x4 matrix.
   *
   * @param {Matrix4} m - The matrix to multiply with.
   * @return {Matrix4} A reference to this matrix.
   */
  premultiply(m) {
    return this.multiplyMatrices(m, this);
  }
  /**
   * Multiples the given 4x4 matrices and stores the result
   * in this matrix.
   *
   * @param {Matrix4} a - The first matrix.
   * @param {Matrix4} b - The second matrix.
   * @return {Matrix4} A reference to this matrix.
   */
  multiplyMatrices(a, b) {
    const ae = a.elements;
    const be = b.elements;
    const te = this.elements;
    const a11 = ae[0], a12 = ae[4], a13 = ae[8], a14 = ae[12];
    const a21 = ae[1], a22 = ae[5], a23 = ae[9], a24 = ae[13];
    const a31 = ae[2], a32 = ae[6], a33 = ae[10], a34 = ae[14];
    const a41 = ae[3], a42 = ae[7], a43 = ae[11], a44 = ae[15];
    const b11 = be[0], b12 = be[4], b13 = be[8], b14 = be[12];
    const b21 = be[1], b22 = be[5], b23 = be[9], b24 = be[13];
    const b31 = be[2], b32 = be[6], b33 = be[10], b34 = be[14];
    const b41 = be[3], b42 = be[7], b43 = be[11], b44 = be[15];
    te[0] = a11 * b11 + a12 * b21 + a13 * b31 + a14 * b41;
    te[4] = a11 * b12 + a12 * b22 + a13 * b32 + a14 * b42;
    te[8] = a11 * b13 + a12 * b23 + a13 * b33 + a14 * b43;
    te[12] = a11 * b14 + a12 * b24 + a13 * b34 + a14 * b44;
    te[1] = a21 * b11 + a22 * b21 + a23 * b31 + a24 * b41;
    te[5] = a21 * b12 + a22 * b22 + a23 * b32 + a24 * b42;
    te[9] = a21 * b13 + a22 * b23 + a23 * b33 + a24 * b43;
    te[13] = a21 * b14 + a22 * b24 + a23 * b34 + a24 * b44;
    te[2] = a31 * b11 + a32 * b21 + a33 * b31 + a34 * b41;
    te[6] = a31 * b12 + a32 * b22 + a33 * b32 + a34 * b42;
    te[10] = a31 * b13 + a32 * b23 + a33 * b33 + a34 * b43;
    te[14] = a31 * b14 + a32 * b24 + a33 * b34 + a34 * b44;
    te[3] = a41 * b11 + a42 * b21 + a43 * b31 + a44 * b41;
    te[7] = a41 * b12 + a42 * b22 + a43 * b32 + a44 * b42;
    te[11] = a41 * b13 + a42 * b23 + a43 * b33 + a44 * b43;
    te[15] = a41 * b14 + a42 * b24 + a43 * b34 + a44 * b44;
    return this;
  }
  /**
   * Multiplies every component of the matrix by the given scalar.
   *
   * @param {number} s - The scalar.
   * @return {Matrix4} A reference to this matrix.
   */
  multiplyScalar(s) {
    const te = this.elements;
    te[0] *= s;
    te[4] *= s;
    te[8] *= s;
    te[12] *= s;
    te[1] *= s;
    te[5] *= s;
    te[9] *= s;
    te[13] *= s;
    te[2] *= s;
    te[6] *= s;
    te[10] *= s;
    te[14] *= s;
    te[3] *= s;
    te[7] *= s;
    te[11] *= s;
    te[15] *= s;
    return this;
  }
  /**
   * Computes and returns the determinant of this matrix.
   *
   * @return {number} The determinant.
   */
  determinant() {
    const te = this.elements;
    const n11 = te[0], n12 = te[4], n13 = te[8], n14 = te[12];
    const n21 = te[1], n22 = te[5], n23 = te[9], n24 = te[13];
    const n31 = te[2], n32 = te[6], n33 = te[10], n34 = te[14];
    const n41 = te[3], n42 = te[7], n43 = te[11], n44 = te[15];
    const t11 = n23 * n34 - n24 * n33;
    const t12 = n22 * n34 - n24 * n32;
    const t13 = n22 * n33 - n23 * n32;
    const t21 = n21 * n34 - n24 * n31;
    const t22 = n21 * n33 - n23 * n31;
    const t23 = n21 * n32 - n22 * n31;
    return n11 * (n42 * t11 - n43 * t12 + n44 * t13) - n12 * (n41 * t11 - n43 * t21 + n44 * t22) + n13 * (n41 * t12 - n42 * t21 + n44 * t23) - n14 * (n41 * t13 - n42 * t22 + n43 * t23);
  }
  /**
   * Computes and returns the determinant of the 4x4 matrix, but assumes the
   * matrix is affine, saving some computations.
   *
   * For affine matrices (like an object's world matrix), this value equals the
   * full 4x4 {@link Matrix4#determinant} but is cheaper to compute.
   *
   * Assumes the bottom row is [0, 0, 0, 1].
   *
   * @return {number} The determinant of the matrix.
   */
  determinantAffine() {
    const te = this.elements;
    const n11 = te[0], n12 = te[4], n13 = te[8];
    const n21 = te[1], n22 = te[5], n23 = te[9];
    const n31 = te[2], n32 = te[6], n33 = te[10];
    return n11 * (n22 * n33 - n23 * n32) - n12 * (n21 * n33 - n23 * n31) + n13 * (n21 * n32 - n22 * n31);
  }
  /**
   * Transposes this matrix in place.
   *
   * @return {Matrix4} A reference to this matrix.
   */
  transpose() {
    const te = this.elements;
    let tmp;
    tmp = te[1];
    te[1] = te[4];
    te[4] = tmp;
    tmp = te[2];
    te[2] = te[8];
    te[8] = tmp;
    tmp = te[6];
    te[6] = te[9];
    te[9] = tmp;
    tmp = te[3];
    te[3] = te[12];
    te[12] = tmp;
    tmp = te[7];
    te[7] = te[13];
    te[13] = tmp;
    tmp = te[11];
    te[11] = te[14];
    te[14] = tmp;
    return this;
  }
  /**
   * Sets the position component for this matrix from the given vector,
   * without affecting the rest of the matrix.
   *
   * @param {number|Vector3} x - The x component of the vector or alternatively the vector object.
   * @param {number} y - The y component of the vector.
   * @param {number} z - The z component of the vector.
   * @return {Matrix4} A reference to this matrix.
   */
  setPosition(x, y, z) {
    const te = this.elements;
    if (x.isVector3) {
      te[12] = x.x;
      te[13] = x.y;
      te[14] = x.z;
    } else {
      te[12] = x;
      te[13] = y;
      te[14] = z;
    }
    return this;
  }
  /**
   * Inverts this matrix, using the [analytic method](https://en.wikipedia.org/wiki/Invertible_matrix#Analytic_solution).
   * You can not invert with a determinant of zero. If you attempt this, the method produces
   * a zero matrix instead.
   *
   * @return {Matrix4} A reference to this matrix.
   */
  invert() {
    const te = this.elements, n11 = te[0], n21 = te[1], n31 = te[2], n41 = te[3], n12 = te[4], n22 = te[5], n32 = te[6], n42 = te[7], n13 = te[8], n23 = te[9], n33 = te[10], n43 = te[11], n14 = te[12], n24 = te[13], n34 = te[14], n44 = te[15], t1 = n11 * n22 - n21 * n12, t2 = n11 * n32 - n31 * n12, t3 = n11 * n42 - n41 * n12, t4 = n21 * n32 - n31 * n22, t5 = n21 * n42 - n41 * n22, t6 = n31 * n42 - n41 * n32, t7 = n13 * n24 - n23 * n14, t8 = n13 * n34 - n33 * n14, t9 = n13 * n44 - n43 * n14, t10 = n23 * n34 - n33 * n24, t11 = n23 * n44 - n43 * n24, t12 = n33 * n44 - n43 * n34;
    const det = t1 * t12 - t2 * t11 + t3 * t10 + t4 * t9 - t5 * t8 + t6 * t7;
    if (det === 0) return this.set(0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0);
    const detInv = 1 / det;
    te[0] = (n22 * t12 - n32 * t11 + n42 * t10) * detInv;
    te[1] = (n31 * t11 - n21 * t12 - n41 * t10) * detInv;
    te[2] = (n24 * t6 - n34 * t5 + n44 * t4) * detInv;
    te[3] = (n33 * t5 - n23 * t6 - n43 * t4) * detInv;
    te[4] = (n32 * t9 - n12 * t12 - n42 * t8) * detInv;
    te[5] = (n11 * t12 - n31 * t9 + n41 * t8) * detInv;
    te[6] = (n34 * t3 - n14 * t6 - n44 * t2) * detInv;
    te[7] = (n13 * t6 - n33 * t3 + n43 * t2) * detInv;
    te[8] = (n12 * t11 - n22 * t9 + n42 * t7) * detInv;
    te[9] = (n21 * t9 - n11 * t11 - n41 * t7) * detInv;
    te[10] = (n14 * t5 - n24 * t3 + n44 * t1) * detInv;
    te[11] = (n23 * t3 - n13 * t5 - n43 * t1) * detInv;
    te[12] = (n22 * t8 - n12 * t10 - n32 * t7) * detInv;
    te[13] = (n11 * t10 - n21 * t8 + n31 * t7) * detInv;
    te[14] = (n24 * t2 - n14 * t4 - n34 * t1) * detInv;
    te[15] = (n13 * t4 - n23 * t2 + n33 * t1) * detInv;
    return this;
  }
  /**
   * Scales each of the first three columns of this matrix by the corresponding component of the given vector.
   *
   * @param {Vector3} v - The scale vector.
   * @return {Matrix4} A reference to this matrix.
   */
  scale(v) {
    const te = this.elements;
    const x = v.x, y = v.y, z = v.z;
    te[0] *= x;
    te[4] *= y;
    te[8] *= z;
    te[1] *= x;
    te[5] *= y;
    te[9] *= z;
    te[2] *= x;
    te[6] *= y;
    te[10] *= z;
    te[3] *= x;
    te[7] *= y;
    te[11] *= z;
    return this;
  }
  /**
   * Gets the maximum scale value of the three axes.
   *
   * @return {number} The maximum scale.
   */
  getMaxScaleOnAxis() {
    const te = this.elements;
    const scaleXSq = te[0] * te[0] + te[1] * te[1] + te[2] * te[2];
    const scaleYSq = te[4] * te[4] + te[5] * te[5] + te[6] * te[6];
    const scaleZSq = te[8] * te[8] + te[9] * te[9] + te[10] * te[10];
    return Math.sqrt(Math.max(scaleXSq, scaleYSq, scaleZSq));
  }
  /**
   * Sets this matrix as a translation transform from the given vector.
   *
   * @param {number|Vector3} x - The amount to translate in the X axis or alternatively a translation vector.
   * @param {number} y - The amount to translate in the Y axis.
   * @param {number} z - The amount to translate in the z axis.
   * @return {Matrix4} A reference to this matrix.
   */
  makeTranslation(x, y, z) {
    if (x.isVector3) {
      this.set(
        1,
        0,
        0,
        x.x,
        0,
        1,
        0,
        x.y,
        0,
        0,
        1,
        x.z,
        0,
        0,
        0,
        1
      );
    } else {
      this.set(
        1,
        0,
        0,
        x,
        0,
        1,
        0,
        y,
        0,
        0,
        1,
        z,
        0,
        0,
        0,
        1
      );
    }
    return this;
  }
  /**
   * Sets this matrix as a rotational transformation around the X axis by
   * the given angle.
   *
   * @param {number} theta - The rotation in radians.
   * @return {Matrix4} A reference to this matrix.
   */
  makeRotationX(theta) {
    const c = Math.cos(theta), s = Math.sin(theta);
    this.set(
      1,
      0,
      0,
      0,
      0,
      c,
      -s,
      0,
      0,
      s,
      c,
      0,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Sets this matrix as a rotational transformation around the Y axis by
   * the given angle.
   *
   * @param {number} theta - The rotation in radians.
   * @return {Matrix4} A reference to this matrix.
   */
  makeRotationY(theta) {
    const c = Math.cos(theta), s = Math.sin(theta);
    this.set(
      c,
      0,
      s,
      0,
      0,
      1,
      0,
      0,
      -s,
      0,
      c,
      0,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Sets this matrix as a rotational transformation around the Z axis by
   * the given angle.
   *
   * @param {number} theta - The rotation in radians.
   * @return {Matrix4} A reference to this matrix.
   */
  makeRotationZ(theta) {
    const c = Math.cos(theta), s = Math.sin(theta);
    this.set(
      c,
      -s,
      0,
      0,
      s,
      c,
      0,
      0,
      0,
      0,
      1,
      0,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Sets this matrix as a rotational transformation around the given axis by
   * the given angle.
   *
   * @param {Vector3} axis - The normalized rotation axis.
   * @param {number} angle - The rotation in radians.
   * @return {Matrix4} A reference to this matrix.
   */
  makeRotationAxis(axis, angle) {
    const c = Math.cos(angle);
    const s = Math.sin(angle);
    const t = 1 - c;
    const x = axis.x, y = axis.y, z = axis.z;
    const tx = t * x, ty = t * y;
    this.set(
      tx * x + c,
      tx * y - s * z,
      tx * z + s * y,
      0,
      tx * y + s * z,
      ty * y + c,
      ty * z - s * x,
      0,
      tx * z - s * y,
      ty * z + s * x,
      t * z * z + c,
      0,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Sets this matrix as a scale transformation.
   *
   * @param {number} x - The amount to scale in the X axis.
   * @param {number} y - The amount to scale in the Y axis.
   * @param {number} z - The amount to scale in the Z axis.
   * @return {Matrix4} A reference to this matrix.
   */
  makeScale(x, y, z) {
    this.set(
      x,
      0,
      0,
      0,
      0,
      y,
      0,
      0,
      0,
      0,
      z,
      0,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Sets this matrix as a shear transformation.
   *
   * @param {number} xy - The amount to shear X by Y.
   * @param {number} xz - The amount to shear X by Z.
   * @param {number} yx - The amount to shear Y by X.
   * @param {number} yz - The amount to shear Y by Z.
   * @param {number} zx - The amount to shear Z by X.
   * @param {number} zy - The amount to shear Z by Y.
   * @return {Matrix4} A reference to this matrix.
   */
  makeShear(xy, xz, yx, yz, zx, zy) {
    this.set(
      1,
      yx,
      zx,
      0,
      xy,
      1,
      zy,
      0,
      xz,
      yz,
      1,
      0,
      0,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Sets this matrix to the transformation composed of the given position,
   * rotation (Quaternion) and scale.
   *
   * @param {Vector3} position - The position vector.
   * @param {Quaternion} quaternion - The rotation as a Quaternion.
   * @param {Vector3} scale - The scale vector.
   * @return {Matrix4} A reference to this matrix.
   */
  compose(position, quaternion, scale) {
    const te = this.elements;
    const x = quaternion._x, y = quaternion._y, z = quaternion._z, w = quaternion._w;
    const x2 = x + x, y2 = y + y, z2 = z + z;
    const xx = x * x2, xy = x * y2, xz = x * z2;
    const yy = y * y2, yz = y * z2, zz = z * z2;
    const wx = w * x2, wy = w * y2, wz = w * z2;
    const sx = scale.x, sy = scale.y, sz = scale.z;
    te[0] = (1 - (yy + zz)) * sx;
    te[1] = (xy + wz) * sx;
    te[2] = (xz - wy) * sx;
    te[3] = 0;
    te[4] = (xy - wz) * sy;
    te[5] = (1 - (xx + zz)) * sy;
    te[6] = (yz + wx) * sy;
    te[7] = 0;
    te[8] = (xz + wy) * sz;
    te[9] = (yz - wx) * sz;
    te[10] = (1 - (xx + yy)) * sz;
    te[11] = 0;
    te[12] = position.x;
    te[13] = position.y;
    te[14] = position.z;
    te[15] = 1;
    return this;
  }
  /**
   * Decomposes this matrix into its position, rotation and scale components
   * and provides the result in the given objects.
   *
   * Note: Not all matrices are decomposable in this way. For example, if an
   * object has a non-uniformly scaled parent, then the object's world matrix
   * may not be decomposable, and this method may not be appropriate.
   *
   * @param {Vector3} position - The position vector.
   * @param {Quaternion} quaternion - The rotation as a Quaternion.
   * @param {Vector3} scale - The scale vector.
   * @return {Matrix4} A reference to this matrix.
   */
  decompose(position, quaternion, scale) {
    const te = this.elements;
    position.x = te[12];
    position.y = te[13];
    position.z = te[14];
    const det = this.determinantAffine();
    if (det === 0) {
      scale.set(1, 1, 1);
      quaternion.identity();
      return this;
    }
    let sx = _v1$7.set(te[0], te[1], te[2]).length();
    const sy = _v1$7.set(te[4], te[5], te[6]).length();
    const sz = _v1$7.set(te[8], te[9], te[10]).length();
    if (det < 0) sx = -sx;
    _m1$2.copy(this);
    const invSX = 1 / sx;
    const invSY = 1 / sy;
    const invSZ = 1 / sz;
    _m1$2.elements[0] *= invSX;
    _m1$2.elements[1] *= invSX;
    _m1$2.elements[2] *= invSX;
    _m1$2.elements[4] *= invSY;
    _m1$2.elements[5] *= invSY;
    _m1$2.elements[6] *= invSY;
    _m1$2.elements[8] *= invSZ;
    _m1$2.elements[9] *= invSZ;
    _m1$2.elements[10] *= invSZ;
    quaternion.setFromRotationMatrix(_m1$2);
    scale.x = sx;
    scale.y = sy;
    scale.z = sz;
    return this;
  }
  /**
  	 * Creates a perspective projection matrix. This is used internally by
  	 * {@link PerspectiveCamera#updateProjectionMatrix}.
  
  	 * @param {number} left - Left boundary of the viewing frustum at the near plane.
  	 * @param {number} right - Right boundary of the viewing frustum at the near plane.
  	 * @param {number} top - Top boundary of the viewing frustum at the near plane.
  	 * @param {number} bottom - Bottom boundary of the viewing frustum at the near plane.
  	 * @param {number} near - The distance from the camera to the near plane.
  	 * @param {number} far - The distance from the camera to the far plane.
  	 * @param {(WebGLCoordinateSystem|WebGPUCoordinateSystem)} [coordinateSystem=WebGLCoordinateSystem] - The coordinate system.
  	 * @param {boolean} [reversedDepth=false] - Whether to use a reversed depth.
  	 * @return {Matrix4} A reference to this matrix.
  	 */
  makePerspective(left, right, top, bottom, near, far, coordinateSystem = WebGLCoordinateSystem, reversedDepth = false) {
    const te = this.elements;
    const x = 2 * near / (right - left);
    const y = 2 * near / (top - bottom);
    const a = (right + left) / (right - left);
    const b = (top + bottom) / (top - bottom);
    let c, d;
    if (reversedDepth) {
      c = near / (far - near);
      d = far * near / (far - near);
    } else {
      if (coordinateSystem === WebGLCoordinateSystem) {
        c = -(far + near) / (far - near);
        d = -2 * far * near / (far - near);
      } else if (coordinateSystem === WebGPUCoordinateSystem) {
        c = -far / (far - near);
        d = -far * near / (far - near);
      } else {
        throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: " + coordinateSystem);
      }
    }
    te[0] = x;
    te[4] = 0;
    te[8] = a;
    te[12] = 0;
    te[1] = 0;
    te[5] = y;
    te[9] = b;
    te[13] = 0;
    te[2] = 0;
    te[6] = 0;
    te[10] = c;
    te[14] = d;
    te[3] = 0;
    te[7] = 0;
    te[11] = -1;
    te[15] = 0;
    return this;
  }
  /**
  	 * Creates a orthographic projection matrix. This is used internally by
  	 * {@link OrthographicCamera#updateProjectionMatrix}.
  
  	 * @param {number} left - Left boundary of the viewing frustum at the near plane.
  	 * @param {number} right - Right boundary of the viewing frustum at the near plane.
  	 * @param {number} top - Top boundary of the viewing frustum at the near plane.
  	 * @param {number} bottom - Bottom boundary of the viewing frustum at the near plane.
  	 * @param {number} near - The distance from the camera to the near plane.
  	 * @param {number} far - The distance from the camera to the far plane.
  	 * @param {(WebGLCoordinateSystem|WebGPUCoordinateSystem)} [coordinateSystem=WebGLCoordinateSystem] - The coordinate system.
  	 * @param {boolean} [reversedDepth=false] - Whether to use a reversed depth.
  	 * @return {Matrix4} A reference to this matrix.
  	 */
  makeOrthographic(left, right, top, bottom, near, far, coordinateSystem = WebGLCoordinateSystem, reversedDepth = false) {
    const te = this.elements;
    const x = 2 / (right - left);
    const y = 2 / (top - bottom);
    const a = -(right + left) / (right - left);
    const b = -(top + bottom) / (top - bottom);
    let c, d;
    if (reversedDepth) {
      c = 1 / (far - near);
      d = far / (far - near);
    } else {
      if (coordinateSystem === WebGLCoordinateSystem) {
        c = -2 / (far - near);
        d = -(far + near) / (far - near);
      } else if (coordinateSystem === WebGPUCoordinateSystem) {
        c = -1 / (far - near);
        d = -near / (far - near);
      } else {
        throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: " + coordinateSystem);
      }
    }
    te[0] = x;
    te[4] = 0;
    te[8] = 0;
    te[12] = a;
    te[1] = 0;
    te[5] = y;
    te[9] = 0;
    te[13] = b;
    te[2] = 0;
    te[6] = 0;
    te[10] = c;
    te[14] = d;
    te[3] = 0;
    te[7] = 0;
    te[11] = 0;
    te[15] = 1;
    return this;
  }
  /**
   * Returns `true` if this matrix is equal with the given one.
   *
   * @param {Matrix4} matrix - The matrix to test for equality.
   * @return {boolean} Whether this matrix is equal with the given one.
   */
  equals(matrix) {
    const te = this.elements;
    const me = matrix.elements;
    for (let i = 0; i < 16; i++) {
      if (te[i] !== me[i]) return false;
    }
    return true;
  }
  /**
   * Sets the elements of the matrix from the given array.
   *
   * @param {Array<number>} array - The matrix elements in column-major order.
   * @param {number} [offset=0] - Index of the first element in the array.
   * @return {Matrix4} A reference to this matrix.
   */
  fromArray(array, offset = 0) {
    for (let i = 0; i < 16; i++) {
      this.elements[i] = array[i + offset];
    }
    return this;
  }
  /**
   * Writes the elements of this matrix to the given array. If no array is provided,
   * the method returns a new instance.
   *
   * @param {Array<number>} [array=[]] - The target array holding the matrix elements in column-major order.
   * @param {number} [offset=0] - Index of the first element in the array.
   * @return {Array<number>} The matrix elements in column-major order.
   */
  toArray(array = [], offset = 0) {
    const te = this.elements;
    array[offset] = te[0];
    array[offset + 1] = te[1];
    array[offset + 2] = te[2];
    array[offset + 3] = te[3];
    array[offset + 4] = te[4];
    array[offset + 5] = te[5];
    array[offset + 6] = te[6];
    array[offset + 7] = te[7];
    array[offset + 8] = te[8];
    array[offset + 9] = te[9];
    array[offset + 10] = te[10];
    array[offset + 11] = te[11];
    array[offset + 12] = te[12];
    array[offset + 13] = te[13];
    array[offset + 14] = te[14];
    array[offset + 15] = te[15];
    return array;
  }
};
var _v1$7 = /* @__PURE__ */ new Vector3();
var _m1$2 = /* @__PURE__ */ new Matrix4();
var _zero = /* @__PURE__ */ new Vector3(0, 0, 0);
var _one = /* @__PURE__ */ new Vector3(1, 1, 1);
var _x = /* @__PURE__ */ new Vector3();
var _y = /* @__PURE__ */ new Vector3();
var _z = /* @__PURE__ */ new Vector3();
var _matrix$2 = /* @__PURE__ */ new Matrix4();
var _quaternion$4 = /* @__PURE__ */ new Quaternion();
var Euler = class _Euler {
  /**
   * Constructs a new euler instance.
   *
   * @param {number} [x=0] - The angle of the x axis in radians.
   * @param {number} [y=0] - The angle of the y axis in radians.
   * @param {number} [z=0] - The angle of the z axis in radians.
   * @param {string} [order=Euler.DEFAULT_ORDER] - A string representing the order that the rotations are applied.
   */
  constructor(x = 0, y = 0, z = 0, order = _Euler.DEFAULT_ORDER) {
    this.isEuler = true;
    this._x = x;
    this._y = y;
    this._z = z;
    this._order = order;
  }
  /**
   * The angle of the x axis in radians.
   *
   * @type {number}
   * @default 0
   */
  get x() {
    return this._x;
  }
  set x(value) {
    this._x = value;
    this._onChangeCallback();
  }
  /**
   * The angle of the y axis in radians.
   *
   * @type {number}
   * @default 0
   */
  get y() {
    return this._y;
  }
  set y(value) {
    this._y = value;
    this._onChangeCallback();
  }
  /**
   * The angle of the z axis in radians.
   *
   * @type {number}
   * @default 0
   */
  get z() {
    return this._z;
  }
  set z(value) {
    this._z = value;
    this._onChangeCallback();
  }
  /**
   * A string representing the order that the rotations are applied.
   *
   * three.js uses intrinsic rotations, meaning each rotation is performed around
   * the local axes of the already rotated object. For `'XYZ'`, the object is rotated
   * around its local X axis first, then its local Y axis and finally its local Z axis,
   * which equals the rotation matrix `Rx * Ry * Rz`.
   *
   * @type {string}
   * @default 'XYZ'
   */
  get order() {
    return this._order;
  }
  set order(value) {
    this._order = value;
    this._onChangeCallback();
  }
  /**
   * Sets the Euler components.
   *
   * @param {number} x - The angle of the x axis in radians.
   * @param {number} y - The angle of the y axis in radians.
   * @param {number} z - The angle of the z axis in radians.
   * @param {string} [order] - A string representing the order that the rotations are applied.
   * @return {Euler} A reference to this Euler instance.
   */
  set(x, y, z, order = this._order) {
    this._x = x;
    this._y = y;
    this._z = z;
    this._order = order;
    this._onChangeCallback();
    return this;
  }
  /**
   * Returns a new Euler instance with copied values from this instance.
   *
   * @return {Euler} A clone of this instance.
   */
  clone() {
    return new this.constructor(this._x, this._y, this._z, this._order);
  }
  /**
   * Copies the values of the given Euler instance to this instance.
   *
   * @param {Euler} euler - The Euler instance to copy.
   * @return {Euler} A reference to this Euler instance.
   */
  copy(euler) {
    this._x = euler._x;
    this._y = euler._y;
    this._z = euler._z;
    this._order = euler._order;
    this._onChangeCallback();
    return this;
  }
  /**
   * Sets the angles of this Euler instance from a pure rotation matrix.
   *
   * @param {Matrix4} m - A 4x4 matrix of which the upper 3x3 of matrix is a pure rotation matrix (i.e. unscaled).
   * @param {string} [order] - A string representing the order that the rotations are applied.
   * @param {boolean} [update=true] - Whether the internal `onChange` callback should be executed or not.
   * @return {Euler} A reference to this Euler instance.
   */
  setFromRotationMatrix(m, order = this._order, update = true) {
    const te = m.elements;
    const m11 = te[0], m12 = te[4], m13 = te[8];
    const m21 = te[1], m22 = te[5], m23 = te[9];
    const m31 = te[2], m32 = te[6], m33 = te[10];
    switch (order) {
      case "XYZ":
        this._y = Math.asin(clamp(m13, -1, 1));
        if (Math.abs(m13) < 0.9999999) {
          this._x = Math.atan2(-m23, m33);
          this._z = Math.atan2(-m12, m11);
        } else {
          this._x = Math.atan2(m32, m22);
          this._z = 0;
        }
        break;
      case "YXZ":
        this._x = Math.asin(-clamp(m23, -1, 1));
        if (Math.abs(m23) < 0.9999999) {
          this._y = Math.atan2(m13, m33);
          this._z = Math.atan2(m21, m22);
        } else {
          this._y = Math.atan2(-m31, m11);
          this._z = 0;
        }
        break;
      case "ZXY":
        this._x = Math.asin(clamp(m32, -1, 1));
        if (Math.abs(m32) < 0.9999999) {
          this._y = Math.atan2(-m31, m33);
          this._z = Math.atan2(-m12, m22);
        } else {
          this._y = 0;
          this._z = Math.atan2(m21, m11);
        }
        break;
      case "ZYX":
        this._y = Math.asin(-clamp(m31, -1, 1));
        if (Math.abs(m31) < 0.9999999) {
          this._x = Math.atan2(m32, m33);
          this._z = Math.atan2(m21, m11);
        } else {
          this._x = 0;
          this._z = Math.atan2(-m12, m22);
        }
        break;
      case "YZX":
        this._z = Math.asin(clamp(m21, -1, 1));
        if (Math.abs(m21) < 0.9999999) {
          this._x = Math.atan2(-m23, m22);
          this._y = Math.atan2(-m31, m11);
        } else {
          this._x = 0;
          this._y = Math.atan2(m13, m33);
        }
        break;
      case "XZY":
        this._z = Math.asin(-clamp(m12, -1, 1));
        if (Math.abs(m12) < 0.9999999) {
          this._x = Math.atan2(m32, m22);
          this._y = Math.atan2(m13, m11);
        } else {
          this._x = Math.atan2(-m23, m33);
          this._y = 0;
        }
        break;
      default:
        warn("Euler: .setFromRotationMatrix() encountered an unknown order: " + order);
    }
    this._order = order;
    if (update === true) this._onChangeCallback();
    return this;
  }
  /**
   * Sets the angles of this Euler instance from a normalized quaternion.
   *
   * @param {Quaternion} q - A normalized Quaternion.
   * @param {string} [order] - A string representing the order that the rotations are applied.
   * @param {boolean} [update=true] - Whether the internal `onChange` callback should be executed or not.
   * @return {Euler} A reference to this Euler instance.
   */
  setFromQuaternion(q, order, update) {
    _matrix$2.makeRotationFromQuaternion(q);
    return this.setFromRotationMatrix(_matrix$2, order, update);
  }
  /**
   * Sets the angles of this Euler instance from the given vector.
   *
   * @param {Vector3} v - The vector.
   * @param {string} [order] - A string representing the order that the rotations are applied.
   * @return {Euler} A reference to this Euler instance.
   */
  setFromVector3(v, order = this._order) {
    return this.set(v.x, v.y, v.z, order);
  }
  /**
   * Resets the euler angle with a new order by creating a quaternion from this
   * euler angle and then setting this euler angle with the quaternion and the
   * new order.
   *
   * Warning: This discards revolution information.
   *
   * @param {string} [newOrder] - A string representing the new order that the rotations are applied.
   * @return {Euler} A reference to this Euler instance.
   */
  reorder(newOrder) {
    _quaternion$4.setFromEuler(this);
    return this.setFromQuaternion(_quaternion$4, newOrder);
  }
  /**
   * Returns `true` if this Euler instance is equal with the given one.
   *
   * @param {Euler} euler - The Euler instance to test for equality.
   * @return {boolean} Whether this Euler instance is equal with the given one.
   */
  equals(euler) {
    return euler._x === this._x && euler._y === this._y && euler._z === this._z && euler._order === this._order;
  }
  /**
   * Sets this Euler instance's components to values from the given array. The first three
   * entries of the array are assign to the x,y and z components. An optional fourth entry
   * defines the Euler order.
   *
   * @param {Array<number,number,number,?string>} array - An array holding the Euler component values.
   * @return {Euler} A reference to this Euler instance.
   */
  fromArray(array) {
    this._x = array[0];
    this._y = array[1];
    this._z = array[2];
    if (array[3] !== void 0) this._order = array[3];
    this._onChangeCallback();
    return this;
  }
  /**
   * Writes the components of this Euler instance to the given array. If no array is provided,
   * the method returns a new instance.
   *
   * @param {Array<number,number,number,string>} [array=[]] - The target array holding the Euler components.
   * @param {number} [offset=0] - Index of the first element in the array.
   * @return {Array<number,number,number,string>} The Euler components.
   */
  toArray(array = [], offset = 0) {
    array[offset] = this._x;
    array[offset + 1] = this._y;
    array[offset + 2] = this._z;
    array[offset + 3] = this._order;
    return array;
  }
  _onChange(callback) {
    this._onChangeCallback = callback;
    return this;
  }
  _onChangeCallback() {
  }
  *[Symbol.iterator]() {
    yield this._x;
    yield this._y;
    yield this._z;
    yield this._order;
  }
};
Euler.DEFAULT_ORDER = "XYZ";
var Layers = class {
  /**
   * Constructs a new layers instance, with membership
   * initially set to layer `0`.
   */
  constructor() {
    this.mask = 1 | 0;
  }
  /**
   * Sets membership to the given layer, and remove membership all other layers.
   *
   * @param {number} layer - The layer to set.
   */
  set(layer) {
    this.mask = (1 << layer | 0) >>> 0;
  }
  /**
   * Adds membership of the given layer.
   *
   * @param {number} layer - The layer to enable.
   */
  enable(layer) {
    this.mask |= 1 << layer | 0;
  }
  /**
   * Adds membership to all layers.
   */
  enableAll() {
    this.mask = 4294967295 | 0;
  }
  /**
   * Toggles the membership of the given layer.
   *
   * @param {number} layer - The layer to toggle.
   */
  toggle(layer) {
    this.mask ^= 1 << layer | 0;
  }
  /**
   * Removes membership of the given layer.
   *
   * @param {number} layer - The layer to enable.
   */
  disable(layer) {
    this.mask &= ~(1 << layer | 0);
  }
  /**
   * Removes the membership from all layers.
   */
  disableAll() {
    this.mask = 0;
  }
  /**
   * Returns `true` if this and the given layers object have at least one
   * layer in common.
   *
   * @param {Layers} layers - The layers to test.
   * @return {boolean } Whether this and the given layers object have at least one layer in common or not.
   */
  test(layers) {
    return (this.mask & layers.mask) !== 0;
  }
  /**
   * Returns `true` if the given layer is enabled.
   *
   * @param {number} layer - The layer to test.
   * @return {boolean } Whether the given layer is enabled or not.
   */
  isEnabled(layer) {
    return (this.mask & (1 << layer | 0)) !== 0;
  }
};
var _object3DId = 0;
var _v1$6 = /* @__PURE__ */ new Vector3();
var _q1 = /* @__PURE__ */ new Quaternion();
var _m1$1 = /* @__PURE__ */ new Matrix4();
var _target = /* @__PURE__ */ new Vector3();
var _position$4 = /* @__PURE__ */ new Vector3();
var _scale$3 = /* @__PURE__ */ new Vector3();
var _quaternion$3 = /* @__PURE__ */ new Quaternion();
var _xAxis = /* @__PURE__ */ new Vector3(1, 0, 0);
var _yAxis = /* @__PURE__ */ new Vector3(0, 1, 0);
var _zAxis = /* @__PURE__ */ new Vector3(0, 0, 1);
var _addedEvent = { type: "added" };
var _removedEvent = { type: "removed" };
var _childaddedEvent = { type: "childadded", child: null };
var _childremovedEvent = { type: "childremoved", child: null };
var _defaultMatrixAutoUpdate = true;
var _defaultMatrixWorldAutoUpdate = true;
var Object3D = class _Object3D extends EventDispatcher {
  /**
   * Constructs a new 3D object.
   */
  constructor() {
    super();
    this.isObject3D = true;
    Object.defineProperty(this, "id", { value: _object3DId++ });
    this.uuid = generateUUID();
    this.name = "";
    this.type = "Object3D";
    this.parent = null;
    this.children = [];
    this.up = _Object3D.DEFAULT_UP.clone();
    const position = new Vector3();
    const rotation = new Euler();
    const quaternion = new Quaternion();
    const scale = new Vector3(1, 1, 1);
    function onRotationChange() {
      quaternion.setFromEuler(rotation, false);
    }
    function onQuaternionChange() {
      rotation.setFromQuaternion(quaternion, void 0, false);
    }
    rotation._onChange(onRotationChange);
    quaternion._onChange(onQuaternionChange);
    Object.defineProperties(this, {
      /**
       * Represents the object's local position.
       *
       * @name Object3D#position
       * @type {Vector3}
       * @default (0,0,0)
       */
      position: {
        configurable: true,
        enumerable: true,
        value: position
      },
      /**
       * Represents the object's local rotation as Euler angles, in radians.
       *
       * @name Object3D#rotation
       * @type {Euler}
       * @default (0,0,0)
       */
      rotation: {
        configurable: true,
        enumerable: true,
        value: rotation
      },
      /**
       * Represents the object's local rotation as Quaternions.
       *
       * @name Object3D#quaternion
       * @type {Quaternion}
       */
      quaternion: {
        configurable: true,
        enumerable: true,
        value: quaternion
      },
      /**
       * Represents the object's local scale.
       *
       * @name Object3D#scale
       * @type {Vector3}
       * @default (1,1,1)
       */
      scale: {
        configurable: true,
        enumerable: true,
        value: scale
      },
      /**
       * Represents the object's model-view matrix.
       *
       * @name Object3D#modelViewMatrix
       * @type {Matrix4}
       */
      modelViewMatrix: {
        value: new Matrix4()
      },
      /**
       * Represents the object's normal matrix.
       *
       * @name Object3D#normalMatrix
       * @type {Matrix3}
       */
      normalMatrix: {
        value: new Matrix3()
      }
    });
    this.matrix = new Matrix4();
    this.matrixWorld = new Matrix4();
    this.matrixAutoUpdate = _defaultMatrixAutoUpdate;
    this.matrixWorldAutoUpdate = _defaultMatrixWorldAutoUpdate;
    this.matrixWorldNeedsUpdate = false;
    this.layers = new Layers();
    this.visible = true;
    this.castShadow = false;
    this.receiveShadow = false;
    this.frustumCulled = true;
    this.renderOrder = 0;
    this.animations = [];
    this.customDepthMaterial = void 0;
    this.customDistanceMaterial = void 0;
    this.static = false;
    this.userData = {};
    this.pivot = null;
  }
  /**
   * A callback that is executed immediately before a 3D object is rendered to a shadow map.
   *
   * @param {Renderer|WebGLRenderer} renderer - The renderer.
   * @param {Object3D} object - The 3D object.
   * @param {Camera} camera - The camera that is used to render the scene.
   * @param {Camera} shadowCamera - The shadow camera.
   * @param {BufferGeometry} geometry - The 3D object's geometry.
   * @param {Material} depthMaterial - The depth material.
   * @param {Object} group - The geometry group data.
   */
  onBeforeShadow() {
  }
  /**
   * A callback that is executed immediately after a 3D object is rendered to a shadow map.
   *
   * @param {Renderer|WebGLRenderer} renderer - The renderer.
   * @param {Object3D} object - The 3D object.
   * @param {Camera} camera - The camera that is used to render the scene.
   * @param {Camera} shadowCamera - The shadow camera.
   * @param {BufferGeometry} geometry - The 3D object's geometry.
   * @param {Material} depthMaterial - The depth material.
   * @param {Object} group - The geometry group data.
   */
  onAfterShadow() {
  }
  /**
   * A callback that is executed immediately before a 3D object is rendered.
   * Only invoked for renderable 3D objects like meshes, lines, points or sprites, and for
   * the scene passed to `render()` (with different arguments).
   *
   * @param {Renderer|WebGLRenderer} renderer - The renderer.
   * @param {Object3D} scene - The scene.
   * @param {Camera} camera - The camera that is used to render the scene.
   * @param {BufferGeometry} geometry - The 3D object's geometry.
   * @param {Material} material - The 3D object's material.
   * @param {Object} group - The geometry group data.
   */
  onBeforeRender() {
  }
  /**
   * A callback that is executed immediately after a 3D object is rendered.
   * Only invoked for renderable 3D objects like meshes, lines, points or sprites, and for
   * the scene passed to `render()` (with different arguments).
   *
   * @param {Renderer|WebGLRenderer} renderer - The renderer.
   * @param {Object3D} scene - The scene.
   * @param {Camera} camera - The camera that is used to render the scene.
   * @param {BufferGeometry} geometry - The 3D object's geometry.
   * @param {Material} material - The 3D object's material.
   * @param {Object} group - The geometry group data.
   */
  onAfterRender() {
  }
  /**
   * Applies the given transformation matrix to the object and updates the object's position,
   * rotation and scale.
   *
   * @param {Matrix4} matrix - The transformation matrix.
   */
  applyMatrix4(matrix) {
    if (this.matrixAutoUpdate) this.updateMatrix();
    this.matrix.premultiply(matrix);
    this.matrix.decompose(this.position, this.quaternion, this.scale);
    if (this.pivot !== null) {
      this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot);
    }
  }
  /**
   * Applies a rotation represented by given the quaternion to the 3D object.
   *
   * @param {Quaternion} q - The quaternion.
   * @return {Object3D} A reference to this instance.
   */
  applyQuaternion(q) {
    this.quaternion.premultiply(q);
    return this;
  }
  /**
   * Sets the given rotation represented as an axis/angle couple to the 3D object.
   *
   * @param {Vector3} axis - The (normalized) axis vector.
   * @param {number} angle - The angle in radians.
   */
  setRotationFromAxisAngle(axis, angle) {
    this.quaternion.setFromAxisAngle(axis, angle);
  }
  /**
   * Sets the given rotation represented as Euler angles to the 3D object.
   *
   * @param {Euler} euler - The Euler angles.
   */
  setRotationFromEuler(euler) {
    this.quaternion.setFromEuler(euler, true);
  }
  /**
   * Sets the given rotation represented as rotation matrix to the 3D object.
   *
   * @param {Matrix4} m - Although a 4x4 matrix is expected, the upper 3x3 portion must be
   * a pure rotation matrix (i.e, unscaled).
   */
  setRotationFromMatrix(m) {
    this.quaternion.setFromRotationMatrix(m);
  }
  /**
   * Sets the given rotation represented as a Quaternion to the 3D object.
   *
   * @param {Quaternion} q - The Quaternion
   */
  setRotationFromQuaternion(q) {
    this.quaternion.copy(q);
  }
  /**
   * Rotates the 3D object along an axis in local space.
   *
   * @param {Vector3} axis - The (normalized) axis vector.
   * @param {number} angle - The angle in radians.
   * @return {Object3D} A reference to this instance.
   */
  rotateOnAxis(axis, angle) {
    _q1.setFromAxisAngle(axis, angle);
    this.quaternion.multiply(_q1);
    return this;
  }
  /**
   * Rotates the 3D object along an axis in world space. The method assumes the
   * 3D object has no rotated parent; otherwise the axis is interpreted in the
   * parent's space.
   *
   * @param {Vector3} axis - The (normalized) axis vector.
   * @param {number} angle - The angle in radians.
   * @return {Object3D} A reference to this instance.
   */
  rotateOnWorldAxis(axis, angle) {
    _q1.setFromAxisAngle(axis, angle);
    this.quaternion.premultiply(_q1);
    return this;
  }
  /**
   * Rotates the 3D object around its X axis in local space.
   *
   * @param {number} angle - The angle in radians.
   * @return {Object3D} A reference to this instance.
   */
  rotateX(angle) {
    return this.rotateOnAxis(_xAxis, angle);
  }
  /**
   * Rotates the 3D object around its Y axis in local space.
   *
   * @param {number} angle - The angle in radians.
   * @return {Object3D} A reference to this instance.
   */
  rotateY(angle) {
    return this.rotateOnAxis(_yAxis, angle);
  }
  /**
   * Rotates the 3D object around its Z axis in local space.
   *
   * @param {number} angle - The angle in radians.
   * @return {Object3D} A reference to this instance.
   */
  rotateZ(angle) {
    return this.rotateOnAxis(_zAxis, angle);
  }
  /**
   * Translate the 3D object by a distance along the given axis in local space.
   *
   * @param {Vector3} axis - The (normalized) axis vector.
   * @param {number} distance - The distance in world units.
   * @return {Object3D} A reference to this instance.
   */
  translateOnAxis(axis, distance) {
    _v1$6.copy(axis).applyQuaternion(this.quaternion);
    this.position.add(_v1$6.multiplyScalar(distance));
    return this;
  }
  /**
   * Translate the 3D object by a distance along its X-axis in local space.
   *
   * @param {number} distance - The distance in world units.
   * @return {Object3D} A reference to this instance.
   */
  translateX(distance) {
    return this.translateOnAxis(_xAxis, distance);
  }
  /**
   * Translate the 3D object by a distance along its Y-axis in local space.
   *
   * @param {number} distance - The distance in world units.
   * @return {Object3D} A reference to this instance.
   */
  translateY(distance) {
    return this.translateOnAxis(_yAxis, distance);
  }
  /**
   * Translate the 3D object by a distance along its Z-axis in local space.
   *
   * @param {number} distance - The distance in world units.
   * @return {Object3D} A reference to this instance.
   */
  translateZ(distance) {
    return this.translateOnAxis(_zAxis, distance);
  }
  /**
   * Converts the given vector from this 3D object's local space to world space.
   * The vector is interpreted as a position, so the translation is applied as well.
   *
   * @param {Vector3} vector - The vector to convert.
   * @return {Vector3} The converted vector.
   */
  localToWorld(vector) {
    this.updateWorldMatrix(true, false);
    return vector.applyMatrix4(this.matrixWorld);
  }
  /**
   * Converts the given vector from world space to this 3D object's local space.
   * The vector is interpreted as a position, so the translation is applied as well.
   *
   * @param {Vector3} vector - The vector to convert.
   * @return {Vector3} The converted vector.
   */
  worldToLocal(vector) {
    this.updateWorldMatrix(true, false);
    return vector.applyMatrix4(_m1$1.copy(this.matrixWorld).invert());
  }
  /**
   * Rotates the object to face a point in world space.
   *
   * This method does not support objects having non-uniformly-scaled parent(s).
   *
   * @param {number|Vector3} x - The x coordinate in world space. Alternatively, a vector representing a position in world space
   * @param {number} [y] - The y coordinate in world space.
   * @param {number} [z] - The z coordinate in world space.
   */
  lookAt(x, y, z) {
    if (x.isVector3) {
      _target.copy(x);
    } else {
      _target.set(x, y, z);
    }
    const parent = this.parent;
    this.updateWorldMatrix(true, false);
    _position$4.setFromMatrixPosition(this.matrixWorld);
    if (this.isCamera || this.isLight) {
      _m1$1.lookAt(_position$4, _target, this.up);
    } else {
      _m1$1.lookAt(_target, _position$4, this.up);
    }
    this.quaternion.setFromRotationMatrix(_m1$1);
    if (parent) {
      _m1$1.extractRotation(parent.matrixWorld);
      _q1.setFromRotationMatrix(_m1$1);
      this.quaternion.premultiply(_q1.invert());
    }
  }
  /**
   * Adds the given 3D object as a child to this 3D object. An arbitrary number of
   * objects may be added. Any current parent on an object passed in here will be
   * removed, since an object can have at most one parent.
   *
   * @fires Object3D#added
   * @fires Object3D#childadded
   * @param {Object3D} object - The 3D object to add.
   * @return {Object3D} A reference to this instance.
   */
  add(object) {
    if (arguments.length > 1) {
      for (let i = 0; i < arguments.length; i++) {
        this.add(arguments[i]);
      }
      return this;
    }
    if (object === this) {
      error("Object3D.add: object can't be added as a child of itself.", object);
      return this;
    }
    if (object && object.isObject3D) {
      object.removeFromParent();
      object.parent = this;
      this.children.push(object);
      object.dispatchEvent(_addedEvent);
      _childaddedEvent.child = object;
      this.dispatchEvent(_childaddedEvent);
      _childaddedEvent.child = null;
    } else {
      error("Object3D.add: object not an instance of THREE.Object3D.", object);
    }
    return this;
  }
  /**
   * Removes the given 3D object as child from this 3D object.
   * An arbitrary number of objects may be removed.
   *
   * @fires Object3D#removed
   * @fires Object3D#childremoved
   * @param {Object3D} object - The 3D object to remove.
   * @return {Object3D} A reference to this instance.
   */
  remove(object) {
    if (arguments.length > 1) {
      for (let i = 0; i < arguments.length; i++) {
        this.remove(arguments[i]);
      }
      return this;
    }
    const index = this.children.indexOf(object);
    if (index !== -1) {
      object.parent = null;
      this.children.splice(index, 1);
      object.dispatchEvent(_removedEvent);
      _childremovedEvent.child = object;
      this.dispatchEvent(_childremovedEvent);
      _childremovedEvent.child = null;
    }
    return this;
  }
  /**
   * Removes this 3D object from its current parent.
   *
   * @fires Object3D#removed
   * @fires Object3D#childremoved
   * @return {Object3D} A reference to this instance.
   */
  removeFromParent() {
    const parent = this.parent;
    if (parent !== null) {
      parent.remove(this);
    }
    return this;
  }
  /**
   * Removes all child objects.
   *
   * @fires Object3D#removed
   * @fires Object3D#childremoved
   * @return {Object3D} A reference to this instance.
   */
  clear() {
    return this.remove(...this.children);
  }
  /**
   * Adds the given 3D object as a child of this 3D object, while maintaining the object's world
   * transform. This method does not support scene graphs having non-uniformly-scaled nodes(s).
   *
   * @fires Object3D#added
   * @fires Object3D#childadded
   * @param {Object3D} object - The 3D object to attach.
   * @return {Object3D} A reference to this instance.
   */
  attach(object) {
    this.updateWorldMatrix(true, false);
    _m1$1.copy(this.matrixWorld).invert();
    if (object.parent !== null) {
      object.parent.updateWorldMatrix(true, false);
      _m1$1.multiply(object.parent.matrixWorld);
    }
    object.applyMatrix4(_m1$1);
    object.removeFromParent();
    object.parent = this;
    this.children.push(object);
    object.updateWorldMatrix(false, true);
    object.dispatchEvent(_addedEvent);
    _childaddedEvent.child = object;
    this.dispatchEvent(_childaddedEvent);
    _childaddedEvent.child = null;
    return this;
  }
  /**
   * Searches through the 3D object and its children, starting with the 3D object
   * itself, and returns the first with a matching ID.
   *
   * @param {number} id - The id.
   * @return {Object3D|undefined} The found 3D object. Returns `undefined` if no 3D object has been found.
   */
  getObjectById(id) {
    return this.getObjectByProperty("id", id);
  }
  /**
   * Searches through the 3D object and its children, starting with the 3D object
   * itself, and returns the first with a matching name.
   *
   * @param {string} name - The name.
   * @return {Object3D|undefined} The found 3D object. Returns `undefined` if no 3D object has been found.
   */
  getObjectByName(name) {
    return this.getObjectByProperty("name", name);
  }
  /**
   * Searches through the 3D object and its children, starting with the 3D object
   * itself, and returns the first with a matching property value.
   *
   * @param {string} name - The name of the property.
   * @param {any} value - The value.
   * @return {Object3D|undefined} The found 3D object. Returns `undefined` if no 3D object has been found.
   */
  getObjectByProperty(name, value) {
    if (this[name] === value) return this;
    for (let i = 0, l = this.children.length; i < l; i++) {
      const child = this.children[i];
      const object = child.getObjectByProperty(name, value);
      if (object !== void 0) {
        return object;
      }
    }
    return void 0;
  }
  /**
   * Searches through the 3D object and its children, starting with the 3D object
   * itself, and returns all 3D objects with a matching property value.
   *
   * @param {string} name - The name of the property.
   * @param {any} value - The value.
   * @param {Array<Object3D>} [result=[]] - The method stores the result in this array.
   * @return {Array<Object3D>} The found 3D objects.
   */
  getObjectsByProperty(name, value, result = []) {
    if (this[name] === value) result.push(this);
    const children = this.children;
    for (let i = 0, l = children.length; i < l; i++) {
      children[i].getObjectsByProperty(name, value, result);
    }
    return result;
  }
  /**
   * Returns a vector representing the position of the 3D object in world space.
   *
   * @param {Vector3} target - The target vector the result is stored to.
   * @return {Vector3} The 3D object's position in world space.
   */
  getWorldPosition(target) {
    this.updateWorldMatrix(true, false);
    return target.setFromMatrixPosition(this.matrixWorld);
  }
  /**
   * Returns a Quaternion representing the rotation of the 3D object in world space.
   *
   * @param {Quaternion} target - The target Quaternion the result is stored to.
   * @return {Quaternion} The 3D object's rotation in world space.
   */
  getWorldQuaternion(target) {
    this.updateWorldMatrix(true, false);
    this.matrixWorld.decompose(_position$4, target, _scale$3);
    return target;
  }
  /**
   * Returns a vector representing the scale of the 3D object in world space.
   *
   * @param {Vector3} target - The target vector the result is stored to.
   * @return {Vector3} The 3D object's scale in world space.
   */
  getWorldScale(target) {
    this.updateWorldMatrix(true, false);
    this.matrixWorld.decompose(_position$4, _quaternion$3, target);
    return target;
  }
  /**
   * Returns a vector representing the ("look") direction of the 3D object in world space.
   *
   * @param {Vector3} target - The target vector the result is stored to.
   * @return {Vector3} The 3D object's direction in world space.
   */
  getWorldDirection(target) {
    this.updateWorldMatrix(true, false);
    const e = this.matrixWorld.elements;
    return target.set(e[8], e[9], e[10]).normalize();
  }
  /**
   * Abstract method to get intersections between a casted ray and this
   * 3D object. Renderable 3D objects such as {@link Mesh}, {@link Line} or {@link Points}
   * implement this method in order to use raycasting.
   *
   * @abstract
   * @param {Raycaster} raycaster - The raycaster.
   * @param {Array<Object>} intersects - An array holding the result of the method.
   */
  raycast() {
  }
  /**
   * Returns `true` if this 3D object intersects the given frustum. Renderable 3D objects
   * such as {@link Mesh}, {@link Line} or {@link Points} override this method in order
   * to use frustum culling. The default implementation always returns `true`.
   *
   * @param {Frustum|FrustumArray} frustum - The frustum to test.
   * @return {boolean} Whether this 3D object intersects the given frustum or not.
   */
  intersectsFrustum() {
    return true;
  }
  /**
   * Executes the callback on this 3D object and all descendants.
   *
   * Note: Modifying the scene graph inside the callback is discouraged.
   *
   * @param {Function} callback - A callback function that allows to process the current 3D object.
   */
  traverse(callback) {
    callback(this);
    const children = this.children;
    for (let i = 0, l = children.length; i < l; i++) {
      children[i].traverse(callback);
    }
  }
  /**
   * Like {@link Object3D#traverse}, but the callback will only be executed for visible 3D objects.
   * Descendants of invisible 3D objects are not traversed.
   *
   * Note: Modifying the scene graph inside the callback is discouraged.
   *
   * @param {Function} callback - A callback function that allows to process the current 3D object.
   */
  traverseVisible(callback) {
    if (this.visible === false) return;
    callback(this);
    const children = this.children;
    for (let i = 0, l = children.length; i < l; i++) {
      children[i].traverseVisible(callback);
    }
  }
  /**
   * Like {@link Object3D#traverse}, but the callback will only be executed for all ancestors.
   *
   * Note: Modifying the scene graph inside the callback is discouraged.
   *
   * @param {Function} callback - A callback function that allows to process the current 3D object.
   */
  traverseAncestors(callback) {
    const parent = this.parent;
    if (parent !== null) {
      callback(parent);
      parent.traverseAncestors(callback);
    }
  }
  /**
   * Updates the transformation matrix in local space by computing it from the current
   * position, rotation and scale values.
   */
  updateMatrix() {
    this.matrix.compose(this.position, this.quaternion, this.scale);
    const pivot = this.pivot;
    if (pivot !== null) {
      const px = pivot.x, py = pivot.y, pz = pivot.z;
      const te = this.matrix.elements;
      te[12] += px - te[0] * px - te[4] * py - te[8] * pz;
      te[13] += py - te[1] * px - te[5] * py - te[9] * pz;
      te[14] += pz - te[2] * px - te[6] * py - te[10] * pz;
    }
    this.matrixWorldNeedsUpdate = true;
  }
  /**
   * Updates the transformation matrix in world space of this 3D objects and its descendants.
   *
   * To ensure correct results, this method also recomputes the 3D object's transformation matrix in
   * local space. The computation of the local and world matrix can be controlled with the
   * {@link Object3D#matrixAutoUpdate} and {@link Object3D#matrixWorldAutoUpdate} flags which are both
   * `true` by default.  Set these flags to `false` if you need more control over the update matrix process.
   *
   * @param {boolean} [force=false] - When set to `true`, a recomputation of world matrices is forced even
   * when {@link Object3D#matrixWorldNeedsUpdate} is `false`.
   */
  updateMatrixWorld(force) {
    if (this.matrixAutoUpdate) this.updateMatrix();
    if (this.matrixWorldNeedsUpdate || force) {
      if (this.matrixWorldAutoUpdate === true) {
        if (this.parent === null) {
          this.matrixWorld.copy(this.matrix);
        } else {
          this.matrixWorld.multiplyMatrices(this.parent.matrixWorld, this.matrix);
        }
      }
      this.matrixWorldNeedsUpdate = false;
      force = true;
    }
    const children = this.children;
    for (let i = 0, l = children.length; i < l; i++) {
      const child = children[i];
      child.updateMatrixWorld(force);
    }
  }
  /**
   * An alternative version of {@link Object3D#updateMatrixWorld} with more control over the
   * update of ancestor and descendant nodes.
   *
   * @param {boolean} [updateParents=false] Whether ancestor nodes should be updated or not.
   * @param {boolean} [updateChildren=false] Whether descendant nodes should be updated or not.
   * @param {boolean} [force=false] - When set to `true`, a recomputation of world matrices is forced even
   * when {@link Object3D#matrixWorldNeedsUpdate} is `false`.
   * @return {boolean} Whether the world matrix has changed or not.
   */
  updateWorldMatrix(updateParents, updateChildren, force = false) {
    const parent = this.parent;
    if (updateParents === true && parent !== null) {
      if (parent.updateWorldMatrix(true, false) === true) force = true;
    }
    if (this.matrixAutoUpdate) this.updateMatrix();
    if (this.matrixWorldNeedsUpdate || force) {
      if (this.matrixWorldAutoUpdate === true) {
        if (this.parent === null) {
          this.matrixWorld.copy(this.matrix);
        } else {
          this.matrixWorld.multiplyMatrices(this.parent.matrixWorld, this.matrix);
        }
      }
      this.matrixWorldNeedsUpdate = false;
      force = true;
    }
    if (updateChildren === true) {
      const children = this.children;
      for (let i = 0, l = children.length; i < l; i++) {
        const child = children[i];
        child.updateWorldMatrix(false, true, force);
      }
    }
    return force;
  }
  /**
   * Serializes the 3D object into JSON.
   *
   * @param {?(Object|string)} meta - An optional value holding meta information about the serialization.
   * @return {Object} A JSON object representing the serialized 3D object.
   * @see {@link ObjectLoader#parse}
   */
  toJSON(meta) {
    const isRootObject = meta === void 0 || typeof meta === "string";
    const output = {};
    if (isRootObject) {
      meta = {
        geometries: {},
        materials: {},
        textures: {},
        images: {},
        shapes: {},
        skeletons: {},
        animations: {},
        nodes: {}
      };
      output.metadata = {
        version: 4.7,
        type: "Object",
        generator: "Object3D.toJSON"
      };
    }
    const object = {};
    object.uuid = this.uuid;
    object.type = this.type;
    object.name = this.name;
    object.castShadow = this.castShadow;
    object.receiveShadow = this.receiveShadow;
    object.visible = this.visible;
    object.frustumCulled = this.frustumCulled;
    object.renderOrder = this.renderOrder;
    object.static = this.static;
    object.matrixAutoUpdate = this.matrixAutoUpdate;
    object.matrixWorldAutoUpdate = this.matrixWorldAutoUpdate;
    if (Object.keys(this.userData).length > 0) object.userData = this.userData;
    object.layers = this.layers.mask;
    object.matrix = this.matrix.toArray();
    object.up = this.up.toArray();
    if (this.pivot !== null) object.pivot = this.pivot.toArray();
    if (this.morphTargetDictionary !== void 0) object.morphTargetDictionary = Object.assign({}, this.morphTargetDictionary);
    if (this.morphTargetInfluences !== void 0) object.morphTargetInfluences = this.morphTargetInfluences.slice();
    if (this.isMesh) object.count = this.count;
    if (this.isInstancedMesh) {
      object.type = "InstancedMesh";
      object.instanceMatrix = this.instanceMatrix.toJSON();
      if (this.instanceColor !== null) object.instanceColor = this.instanceColor.toJSON();
      if (this.morphTexture !== null) object.morphTexture = this.morphTexture.toJSON(meta);
    }
    if (this.isBatchedMesh) {
      object.type = "BatchedMesh";
      object.perObjectFrustumCulled = this.perObjectFrustumCulled;
      object.sortObjects = this.sortObjects;
      object.drawRanges = this._drawRanges;
      object.reservedRanges = this._reservedRanges;
      object.geometryInfo = this._geometryInfo.map((info) => ({
        ...info,
        boundingBox: info.boundingBox ? info.boundingBox.toJSON() : void 0,
        boundingSphere: info.boundingSphere ? info.boundingSphere.toJSON() : void 0
      }));
      object.instanceInfo = this._instanceInfo.map((info) => ({ ...info }));
      object.availableInstanceIds = this._availableInstanceIds.slice();
      object.availableGeometryIds = this._availableGeometryIds.slice();
      object.nextIndexStart = this._nextIndexStart;
      object.nextVertexStart = this._nextVertexStart;
      object.geometryCount = this._geometryCount;
      object.maxInstanceCount = this._maxInstanceCount;
      object.maxVertexCount = this._maxVertexCount;
      object.maxIndexCount = this._maxIndexCount;
      object.geometryInitialized = this._geometryInitialized;
      object.matricesTexture = this._matricesTexture.toJSON(meta);
      object.indirectTexture = this._indirectTexture.toJSON(meta);
      if (this._colorsTexture !== null) {
        object.colorsTexture = this._colorsTexture.toJSON(meta);
      }
      if (this.boundingSphere !== null) {
        object.boundingSphere = this.boundingSphere.toJSON();
      }
      if (this.boundingBox !== null) {
        object.boundingBox = this.boundingBox.toJSON();
      }
    }
    function serialize(library, element) {
      if (library[element.uuid] === void 0) {
        library[element.uuid] = element.toJSON(meta);
      }
      return element.uuid;
    }
    if (this.isScene) {
      if (this.background) {
        if (this.background.isColor) {
          object.background = this.background.toJSON();
        } else if (this.background.isTexture) {
          object.background = this.background.toJSON(meta).uuid;
        }
      }
      if (this.environment && this.environment.isTexture && this.environment.isRenderTargetTexture !== true) {
        object.environment = this.environment.toJSON(meta).uuid;
      }
    } else if (this.isMesh || this.isLine || this.isPoints) {
      object.geometry = serialize(meta.geometries, this.geometry);
      const parameters = this.geometry.parameters;
      if (parameters !== void 0 && parameters.shapes !== void 0) {
        const shapes = parameters.shapes;
        if (Array.isArray(shapes)) {
          for (let i = 0, l = shapes.length; i < l; i++) {
            const shape = shapes[i];
            serialize(meta.shapes, shape);
          }
        } else {
          serialize(meta.shapes, shapes);
        }
      }
    }
    if (this.isSkinnedMesh) {
      object.bindMode = this.bindMode;
      object.bindMatrix = this.bindMatrix.toArray();
      if (this.skeleton !== void 0) {
        serialize(meta.skeletons, this.skeleton);
        object.skeleton = this.skeleton.uuid;
      }
    }
    if (this.material !== void 0) {
      if (Array.isArray(this.material)) {
        const uuids = [];
        for (let i = 0, l = this.material.length; i < l; i++) {
          uuids.push(serialize(meta.materials, this.material[i]));
        }
        object.material = uuids;
      } else {
        object.material = serialize(meta.materials, this.material);
      }
    }
    if (this.children.length > 0) {
      object.children = [];
      for (let i = 0; i < this.children.length; i++) {
        object.children.push(this.children[i].toJSON(meta).object);
      }
    }
    if (this.animations.length > 0) {
      object.animations = [];
      for (let i = 0; i < this.animations.length; i++) {
        const animation = this.animations[i];
        object.animations.push(serialize(meta.animations, animation));
      }
    }
    if (isRootObject) {
      const geometries = extractFromCache(meta.geometries);
      const materials = extractFromCache(meta.materials);
      const textures = extractFromCache(meta.textures);
      const images = extractFromCache(meta.images);
      const shapes = extractFromCache(meta.shapes);
      const skeletons = extractFromCache(meta.skeletons);
      const animations = extractFromCache(meta.animations);
      const nodes = extractFromCache(meta.nodes);
      if (geometries.length > 0) output.geometries = geometries;
      if (materials.length > 0) output.materials = materials;
      if (textures.length > 0) output.textures = textures;
      if (images.length > 0) output.images = images;
      if (shapes.length > 0) output.shapes = shapes;
      if (skeletons.length > 0) output.skeletons = skeletons;
      if (animations.length > 0) output.animations = animations;
      if (nodes.length > 0) output.nodes = nodes;
    }
    output.object = object;
    return output;
    function extractFromCache(cache) {
      const values = [];
      for (const key in cache) {
        const data = cache[key];
        delete data.metadata;
        values.push(data);
      }
      return values;
    }
  }
  /**
   * Returns a new 3D object with copied values from this instance.
   *
   * @param {boolean} [recursive=true] - When set to `true`, descendants of the 3D object are also cloned.
   * @return {Object3D} A clone of this instance.
   */
  clone(recursive) {
    return new this.constructor().copy(this, recursive);
  }
  /**
   * Copies the values of the given 3D object to this instance.
   *
   * @param {Object3D} source - The 3D object to copy.
   * @param {boolean} [recursive=true] - When set to `true`, descendants of the 3D object are cloned.
   * @return {Object3D} A reference to this instance.
   */
  copy(source, recursive = true) {
    this.name = source.name;
    this.up.copy(source.up);
    this.position.copy(source.position);
    this.rotation.order = source.rotation.order;
    this.quaternion.copy(source.quaternion);
    this.scale.copy(source.scale);
    this.pivot = source.pivot !== null ? source.pivot.clone() : null;
    this.matrix.copy(source.matrix);
    this.matrixWorld.copy(source.matrixWorld);
    this.matrixAutoUpdate = source.matrixAutoUpdate;
    this.matrixWorldAutoUpdate = source.matrixWorldAutoUpdate;
    this.matrixWorldNeedsUpdate = source.matrixWorldNeedsUpdate;
    this.layers.mask = source.layers.mask;
    this.visible = source.visible;
    this.castShadow = source.castShadow;
    this.receiveShadow = source.receiveShadow;
    this.frustumCulled = source.frustumCulled;
    this.renderOrder = source.renderOrder;
    this.static = source.static;
    this.animations = source.animations.slice();
    this.userData = JSON.parse(JSON.stringify(source.userData));
    if (recursive === true) {
      for (let i = 0; i < source.children.length; i++) {
        const child = source.children[i];
        this.add(child.clone());
      }
    }
    return this;
  }
  /**
   * Frees the GPU-related resources allocated by this instance. Call this
   * method whenever this instance is no longer used in your app.
   *
   * Geometries, materials and textures are potentially shared with other
   * 3D objects and must be disposed of separately.
   *
   * @fires Object3D#dispose
   */
  dispose() {
    this.dispatchEvent({ type: "dispose" });
  }
  /**
   * The default setting for {@link Object3D#matrixAutoUpdate} for
   * newly created 3D objects.
   *
   * @static
   * @type {boolean}
   * @default true
   * @deprecated since r188. Set {@link Object3D#matrixAutoUpdate} per object instead.
   */
  static get DEFAULT_MATRIX_AUTO_UPDATE() {
    warnOnce('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.');
    return _defaultMatrixAutoUpdate;
  }
  static set DEFAULT_MATRIX_AUTO_UPDATE(value) {
    warnOnce('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.');
    _defaultMatrixAutoUpdate = value;
  }
  /**
   * The default setting for {@link Object3D#matrixWorldAutoUpdate} for
   * newly created 3D objects.
   *
   * @static
   * @type {boolean}
   * @default true
   * @deprecated since r188. Set {@link Object3D#matrixWorldAutoUpdate} per object instead.
   */
  static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE() {
    warnOnce('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.');
    return _defaultMatrixWorldAutoUpdate;
  }
  static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(value) {
    warnOnce('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.');
    _defaultMatrixWorldAutoUpdate = value;
  }
};
Object3D.DEFAULT_UP = /* @__PURE__ */ new Vector3(0, 1, 0);
var Group = class extends Object3D {
  constructor() {
    super();
    this.isGroup = true;
    this.type = "Group";
  }
};
var _colorKeywords = {
  "aliceblue": 15792383,
  "antiquewhite": 16444375,
  "aqua": 65535,
  "aquamarine": 8388564,
  "azure": 15794175,
  "beige": 16119260,
  "bisque": 16770244,
  "black": 0,
  "blanchedalmond": 16772045,
  "blue": 255,
  "blueviolet": 9055202,
  "brown": 10824234,
  "burlywood": 14596231,
  "cadetblue": 6266528,
  "chartreuse": 8388352,
  "chocolate": 13789470,
  "coral": 16744272,
  "cornflowerblue": 6591981,
  "cornsilk": 16775388,
  "crimson": 14423100,
  "cyan": 65535,
  "darkblue": 139,
  "darkcyan": 35723,
  "darkgoldenrod": 12092939,
  "darkgray": 11119017,
  "darkgreen": 25600,
  "darkgrey": 11119017,
  "darkkhaki": 12433259,
  "darkmagenta": 9109643,
  "darkolivegreen": 5597999,
  "darkorange": 16747520,
  "darkorchid": 10040012,
  "darkred": 9109504,
  "darksalmon": 15308410,
  "darkseagreen": 9419919,
  "darkslateblue": 4734347,
  "darkslategray": 3100495,
  "darkslategrey": 3100495,
  "darkturquoise": 52945,
  "darkviolet": 9699539,
  "deeppink": 16716947,
  "deepskyblue": 49151,
  "dimgray": 6908265,
  "dimgrey": 6908265,
  "dodgerblue": 2003199,
  "firebrick": 11674146,
  "floralwhite": 16775920,
  "forestgreen": 2263842,
  "fuchsia": 16711935,
  "gainsboro": 14474460,
  "ghostwhite": 16316671,
  "gold": 16766720,
  "goldenrod": 14329120,
  "gray": 8421504,
  "green": 32768,
  "greenyellow": 11403055,
  "grey": 8421504,
  "honeydew": 15794160,
  "hotpink": 16738740,
  "indianred": 13458524,
  "indigo": 4915330,
  "ivory": 16777200,
  "khaki": 15787660,
  "lavender": 15132410,
  "lavenderblush": 16773365,
  "lawngreen": 8190976,
  "lemonchiffon": 16775885,
  "lightblue": 11393254,
  "lightcoral": 15761536,
  "lightcyan": 14745599,
  "lightgoldenrodyellow": 16448210,
  "lightgray": 13882323,
  "lightgreen": 9498256,
  "lightgrey": 13882323,
  "lightpink": 16758465,
  "lightsalmon": 16752762,
  "lightseagreen": 2142890,
  "lightskyblue": 8900346,
  "lightslategray": 7833753,
  "lightslategrey": 7833753,
  "lightsteelblue": 11584734,
  "lightyellow": 16777184,
  "lime": 65280,
  "limegreen": 3329330,
  "linen": 16445670,
  "magenta": 16711935,
  "maroon": 8388608,
  "mediumaquamarine": 6737322,
  "mediumblue": 205,
  "mediumorchid": 12211667,
  "mediumpurple": 9662683,
  "mediumseagreen": 3978097,
  "mediumslateblue": 8087790,
  "mediumspringgreen": 64154,
  "mediumturquoise": 4772300,
  "mediumvioletred": 13047173,
  "midnightblue": 1644912,
  "mintcream": 16121850,
  "mistyrose": 16770273,
  "moccasin": 16770229,
  "navajowhite": 16768685,
  "navy": 128,
  "oldlace": 16643558,
  "olive": 8421376,
  "olivedrab": 7048739,
  "orange": 16753920,
  "orangered": 16729344,
  "orchid": 14315734,
  "palegoldenrod": 15657130,
  "palegreen": 10025880,
  "paleturquoise": 11529966,
  "palevioletred": 14381203,
  "papayawhip": 16773077,
  "peachpuff": 16767673,
  "peru": 13468991,
  "pink": 16761035,
  "plum": 14524637,
  "powderblue": 11591910,
  "purple": 8388736,
  "rebeccapurple": 6697881,
  "red": 16711680,
  "rosybrown": 12357519,
  "royalblue": 4286945,
  "saddlebrown": 9127187,
  "salmon": 16416882,
  "sandybrown": 16032864,
  "seagreen": 3050327,
  "seashell": 16774638,
  "sienna": 10506797,
  "silver": 12632256,
  "skyblue": 8900331,
  "slateblue": 6970061,
  "slategray": 7372944,
  "slategrey": 7372944,
  "snow": 16775930,
  "springgreen": 65407,
  "steelblue": 4620980,
  "tan": 13808780,
  "teal": 32896,
  "thistle": 14204888,
  "tomato": 16737095,
  "turquoise": 4251856,
  "violet": 15631086,
  "wheat": 16113331,
  "white": 16777215,
  "whitesmoke": 16119285,
  "yellow": 16776960,
  "yellowgreen": 10145074
};
var _hslA = { h: 0, s: 0, l: 0 };
var _hslB = { h: 0, s: 0, l: 0 };
function hue2rgb(p, q, t) {
  if (t < 0) t += 1;
  if (t > 1) t -= 1;
  if (t < 1 / 6) return p + (q - p) * 6 * t;
  if (t < 1 / 2) return q;
  if (t < 2 / 3) return p + (q - p) * 6 * (2 / 3 - t);
  return p;
}
var Color = class {
  /**
   * Constructs a new color.
   *
   * Note that standard method of specifying color in three.js is with a hexadecimal triplet,
   * and that method is used throughout the rest of the documentation.
   *
   * @param {(number|string|Color)} [r] - The red component of the color. If `g` and `b` are
   * not provided, it can be hexadecimal triplet, a CSS-style string or another `Color` instance.
   * @param {number} [g] - The green component.
   * @param {number} [b] - The blue component.
   */
  constructor(r, g, b) {
    this.isColor = true;
    this.r = 1;
    this.g = 1;
    this.b = 1;
    return this.set(r, g, b);
  }
  /**
   * Sets the colors's components from the given values.
   *
   * @param {(number|string|Color)} [r] - The red component of the color. If `g` and `b` are
   * not provided, it can be hexadecimal triplet, a CSS-style string or another `Color` instance.
   * @param {number} [g] - The green component.
   * @param {number} [b] - The blue component.
   * @return {Color} A reference to this color.
   */
  set(r, g, b) {
    if (g === void 0 && b === void 0) {
      const value = r;
      if (value && value.isColor) {
        this.copy(value);
      } else if (typeof value === "number") {
        this.setHex(value);
      } else if (typeof value === "string") {
        this.setStyle(value);
      }
    } else {
      this.setRGB(r, g, b);
    }
    return this;
  }
  /**
   * Sets the colors's components to the given scalar value.
   *
   * @param {number} scalar - The scalar value.
   * @return {Color} A reference to this color.
   */
  setScalar(scalar) {
    this.r = scalar;
    this.g = scalar;
    this.b = scalar;
    return this;
  }
  /**
   * Sets this color from a hexadecimal value.
   *
   * @param {number} hex - The hexadecimal value.
   * @param {string} [colorSpace=SRGBColorSpace] - The color space.
   * @return {Color} A reference to this color.
   */
  setHex(hex, colorSpace = SRGBColorSpace) {
    hex = Math.floor(hex);
    this.r = (hex >> 16 & 255) / 255;
    this.g = (hex >> 8 & 255) / 255;
    this.b = (hex & 255) / 255;
    ColorManagement.colorSpaceToWorking(this, colorSpace);
    return this;
  }
  /**
   * Sets this color from RGB values.
   *
   * @param {number} r - Red channel value between `0.0` and `1.0`.
   * @param {number} g - Green channel value between `0.0` and `1.0`.
   * @param {number} b - Blue channel value between `0.0` and `1.0`.
   * @param {string} [colorSpace=ColorManagement.workingColorSpace] - The color space.
   * @return {Color} A reference to this color.
   */
  setRGB(r, g, b, colorSpace = ColorManagement.workingColorSpace) {
    this.r = r;
    this.g = g;
    this.b = b;
    ColorManagement.colorSpaceToWorking(this, colorSpace);
    return this;
  }
  /**
   * Sets this color from HSL values.
   *
   * @param {number} h - Hue value between `0.0` and `1.0`.
   * @param {number} s - Saturation value between `0.0` and `1.0`.
   * @param {number} l - Lightness value between `0.0` and `1.0`.
   * @param {string} [colorSpace=ColorManagement.workingColorSpace] - The color space.
   * @return {Color} A reference to this color.
   */
  setHSL(h, s, l, colorSpace = ColorManagement.workingColorSpace) {
    h = euclideanModulo(h, 1);
    s = clamp(s, 0, 1);
    l = clamp(l, 0, 1);
    if (s === 0) {
      this.r = this.g = this.b = l;
    } else {
      const p = l <= 0.5 ? l * (1 + s) : l + s - l * s;
      const q = 2 * l - p;
      this.r = hue2rgb(q, p, h + 1 / 3);
      this.g = hue2rgb(q, p, h);
      this.b = hue2rgb(q, p, h - 1 / 3);
    }
    ColorManagement.colorSpaceToWorking(this, colorSpace);
    return this;
  }
  /**
   * Sets this color from a CSS-style string. For example, `rgb(250, 0,0)`,
   * `rgb(100%, 0%, 0%)`, `hsl(0, 100%, 50%)`, `#ff0000`, `#f00`, or `red` ( or
   * any [X11 color name](https://en.wikipedia.org/wiki/X11_color_names#Color_name_chart) -
   * all 140 color names are supported).
   *
   * @param {string} style - Color as a CSS-style string.
   * @param {string} [colorSpace=SRGBColorSpace] - The color space.
   * @return {Color} A reference to this color.
   */
  setStyle(style, colorSpace = SRGBColorSpace) {
    function handleAlpha(string) {
      if (string === void 0) return;
      if (parseFloat(string) < 1) {
        warn("Color: Alpha component of " + style + " will be ignored.");
      }
    }
    let m;
    if (m = /^(\w+)\(([^\)]*)\)/.exec(style)) {
      let color;
      const name = m[1];
      const components = m[2];
      switch (name) {
        case "rgb":
        case "rgba":
          if (color = /^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(components)) {
            handleAlpha(color[4]);
            return this.setRGB(
              Math.min(255, parseInt(color[1], 10)) / 255,
              Math.min(255, parseInt(color[2], 10)) / 255,
              Math.min(255, parseInt(color[3], 10)) / 255,
              colorSpace
            );
          }
          if (color = /^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(components)) {
            handleAlpha(color[4]);
            return this.setRGB(
              Math.min(100, parseFloat(color[1])) / 100,
              Math.min(100, parseFloat(color[2])) / 100,
              Math.min(100, parseFloat(color[3])) / 100,
              colorSpace
            );
          }
          break;
        case "hsl":
        case "hsla":
          if (color = /^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(components)) {
            handleAlpha(color[4]);
            return this.setHSL(
              parseFloat(color[1]) / 360,
              parseFloat(color[2]) / 100,
              parseFloat(color[3]) / 100,
              colorSpace
            );
          }
          break;
        default:
          warn("Color: Unknown color model " + style);
      }
    } else if (m = /^\#([A-Fa-f\d]+)$/.exec(style)) {
      const hex = m[1];
      const size = hex.length;
      if (size === 3) {
        return this.setRGB(
          parseInt(hex.charAt(0), 16) / 15,
          parseInt(hex.charAt(1), 16) / 15,
          parseInt(hex.charAt(2), 16) / 15,
          colorSpace
        );
      } else if (size === 6) {
        return this.setHex(parseInt(hex, 16), colorSpace);
      } else {
        warn("Color: Invalid hex color " + style);
      }
    } else if (style && style.length > 0) {
      return this.setColorName(style, colorSpace);
    }
    return this;
  }
  /**
   * Sets this color from a color name. Faster than {@link Color#setStyle} if
   * you don't need the other CSS-style formats.
   *
   * For convenience, the list of names is exposed in `Color.NAMES` as a hash.
   * ```js
   * Color.NAMES.aliceblue // returns 0xF0F8FF
   * ```
   *
   * @param {string} style - The color name.
   * @param {string} [colorSpace=SRGBColorSpace] - The color space.
   * @return {Color} A reference to this color.
   */
  setColorName(style, colorSpace = SRGBColorSpace) {
    const hex = _colorKeywords[style.toLowerCase()];
    if (hex !== void 0) {
      this.setHex(hex, colorSpace);
    } else {
      warn("Color: Unknown color " + style);
    }
    return this;
  }
  /**
   * Returns a new color with copied values from this instance.
   *
   * @return {Color} A clone of this instance.
   */
  clone() {
    return new this.constructor(this.r, this.g, this.b);
  }
  /**
   * Copies the values of the given color to this instance.
   *
   * @param {Color} color - The color to copy.
   * @return {Color} A reference to this color.
   */
  copy(color) {
    this.r = color.r;
    this.g = color.g;
    this.b = color.b;
    return this;
  }
  /**
   * Copies the given color into this color, and then converts this color from
   * `SRGBColorSpace` to `LinearSRGBColorSpace`.
   *
   * @param {Color} color - The color to copy/convert.
   * @return {Color} A reference to this color.
   */
  copySRGBToLinear(color) {
    this.r = SRGBToLinear(color.r);
    this.g = SRGBToLinear(color.g);
    this.b = SRGBToLinear(color.b);
    return this;
  }
  /**
   * Copies the given color into this color, and then converts this color from
   * `LinearSRGBColorSpace` to `SRGBColorSpace`.
   *
   * @param {Color} color - The color to copy/convert.
   * @return {Color} A reference to this color.
   */
  copyLinearToSRGB(color) {
    this.r = LinearToSRGB(color.r);
    this.g = LinearToSRGB(color.g);
    this.b = LinearToSRGB(color.b);
    return this;
  }
  /**
   * Converts this color from `SRGBColorSpace` to `LinearSRGBColorSpace`.
   *
   * @return {Color} A reference to this color.
   */
  convertSRGBToLinear() {
    this.copySRGBToLinear(this);
    return this;
  }
  /**
   * Converts this color from `LinearSRGBColorSpace` to `SRGBColorSpace`.
   *
   * @return {Color} A reference to this color.
   */
  convertLinearToSRGB() {
    this.copyLinearToSRGB(this);
    return this;
  }
  /**
   * Returns the hexadecimal value of this color.
   *
   * @param {string} [colorSpace=SRGBColorSpace] - The color space.
   * @return {number} The hexadecimal value.
   */
  getHex(colorSpace = SRGBColorSpace) {
    ColorManagement.workingToColorSpace(_color.copy(this), colorSpace);
    return Math.round(clamp(_color.r * 255, 0, 255)) * 65536 + Math.round(clamp(_color.g * 255, 0, 255)) * 256 + Math.round(clamp(_color.b * 255, 0, 255));
  }
  /**
   * Returns the hexadecimal value of this color as a string (for example, 'FFFFFF').
   *
   * @param {string} [colorSpace=SRGBColorSpace] - The color space.
   * @return {string} The hexadecimal value as a string.
   */
  getHexString(colorSpace = SRGBColorSpace) {
    return ("000000" + this.getHex(colorSpace).toString(16)).slice(-6);
  }
  /**
   * Converts the colors RGB values into the HSL format and stores them into the
   * given target object.
   *
   * @param {{h:number,s:number,l:number}} target - The target object that is used to store the method's result.
   * @param {string} [colorSpace=ColorManagement.workingColorSpace] - The color space.
   * @return {{h:number,s:number,l:number}} The HSL representation of this color.
   */
  getHSL(target, colorSpace = ColorManagement.workingColorSpace) {
    ColorManagement.workingToColorSpace(_color.copy(this), colorSpace);
    const r = _color.r, g = _color.g, b = _color.b;
    const max = Math.max(r, g, b);
    const min = Math.min(r, g, b);
    let hue, saturation;
    const lightness = (min + max) / 2;
    if (min === max) {
      hue = 0;
      saturation = 0;
    } else {
      const delta = max - min;
      saturation = lightness <= 0.5 ? delta / (max + min) : delta / (2 - max - min);
      switch (max) {
        case r:
          hue = (g - b) / delta + (g < b ? 6 : 0);
          break;
        case g:
          hue = (b - r) / delta + 2;
          break;
        case b:
          hue = (r - g) / delta + 4;
          break;
      }
      hue /= 6;
    }
    target.h = hue;
    target.s = saturation;
    target.l = lightness;
    return target;
  }
  /**
   * Returns the RGB values of this color and stores them into the given target object.
   *
   * @param {Color} target - The target color that is used to store the method's result.
   * @param {string} [colorSpace=ColorManagement.workingColorSpace] - The color space.
   * @return {Color} The RGB representation of this color.
   */
  getRGB(target, colorSpace = ColorManagement.workingColorSpace) {
    ColorManagement.workingToColorSpace(_color.copy(this), colorSpace);
    target.r = _color.r;
    target.g = _color.g;
    target.b = _color.b;
    return target;
  }
  /**
   * Returns the value of this color as a CSS style string. Example: `rgb(255,0,0)`.
   *
   * @param {string} [colorSpace=SRGBColorSpace] - The color space.
   * @return {string} The CSS representation of this color.
   */
  getStyle(colorSpace = SRGBColorSpace) {
    ColorManagement.workingToColorSpace(_color.copy(this), colorSpace);
    const r = _color.r, g = _color.g, b = _color.b;
    if (colorSpace !== SRGBColorSpace) {
      return `color(${colorSpace} ${r.toFixed(3)} ${g.toFixed(3)} ${b.toFixed(3)})`;
    }
    return `rgb(${Math.round(r * 255)},${Math.round(g * 255)},${Math.round(b * 255)})`;
  }
  /**
   * Adds the given HSL values to this color's values.
   * Internally, this converts the color's RGB values to HSL, adds HSL
   * and then converts the color back to RGB.
   *
   * @param {number} h - Hue value between `0.0` and `1.0`.
   * @param {number} s - Saturation value between `0.0` and `1.0`.
   * @param {number} l - Lightness value between `0.0` and `1.0`.
   * @return {Color} A reference to this color.
   */
  offsetHSL(h, s, l) {
    this.getHSL(_hslA);
    return this.setHSL(_hslA.h + h, _hslA.s + s, _hslA.l + l);
  }
  /**
   * Adds the RGB values of the given color to the RGB values of this color.
   *
   * @param {Color} color - The color to add.
   * @return {Color} A reference to this color.
   */
  add(color) {
    this.r += color.r;
    this.g += color.g;
    this.b += color.b;
    return this;
  }
  /**
   * Adds the RGB values of the given colors and stores the result in this instance.
   *
   * @param {Color} color1 - The first color.
   * @param {Color} color2 - The second color.
   * @return {Color} A reference to this color.
   */
  addColors(color1, color2) {
    this.r = color1.r + color2.r;
    this.g = color1.g + color2.g;
    this.b = color1.b + color2.b;
    return this;
  }
  /**
   * Adds the given scalar value to the RGB values of this color.
   *
   * @param {number} s - The scalar to add.
   * @return {Color} A reference to this color.
   */
  addScalar(s) {
    this.r += s;
    this.g += s;
    this.b += s;
    return this;
  }
  /**
   * Subtracts the RGB values of the given color from the RGB values of this color.
   * The resulting components are clamped to a minimum of `0`.
   *
   * @param {Color} color - The color to subtract.
   * @return {Color} A reference to this color.
   */
  sub(color) {
    this.r = Math.max(0, this.r - color.r);
    this.g = Math.max(0, this.g - color.g);
    this.b = Math.max(0, this.b - color.b);
    return this;
  }
  /**
   * Multiplies the RGB values of the given color with the RGB values of this color.
   *
   * @param {Color} color - The color to multiply.
   * @return {Color} A reference to this color.
   */
  multiply(color) {
    this.r *= color.r;
    this.g *= color.g;
    this.b *= color.b;
    return this;
  }
  /**
   * Multiplies the given scalar value with the RGB values of this color.
   *
   * @param {number} s - The scalar to multiply.
   * @return {Color} A reference to this color.
   */
  multiplyScalar(s) {
    this.r *= s;
    this.g *= s;
    this.b *= s;
    return this;
  }
  /**
   * Linearly interpolates this color's RGB values toward the RGB values of the
   * given color. The alpha argument can be thought of as the ratio between
   * the two colors, where `0.0` is this color and `1.0` is the first argument.
   *
   * @param {Color} color - The color to converge on.
   * @param {number} alpha - The interpolation factor in the closed interval `[0,1]`.
   * @return {Color} A reference to this color.
   */
  lerp(color, alpha) {
    this.r += (color.r - this.r) * alpha;
    this.g += (color.g - this.g) * alpha;
    this.b += (color.b - this.b) * alpha;
    return this;
  }
  /**
   * Linearly interpolates between the given colors and stores the result in this instance.
   * The alpha argument can be thought of as the ratio between the two colors, where `0.0`
   * is the first and `1.0` is the second color.
   *
   * @param {Color} color1 - The first color.
   * @param {Color} color2 - The second color.
   * @param {number} alpha - The interpolation factor in the closed interval `[0,1]`.
   * @return {Color} A reference to this color.
   */
  lerpColors(color1, color2, alpha) {
    this.r = color1.r + (color2.r - color1.r) * alpha;
    this.g = color1.g + (color2.g - color1.g) * alpha;
    this.b = color1.b + (color2.b - color1.b) * alpha;
    return this;
  }
  /**
   * Linearly interpolates this color's HSL values toward the HSL values of the
   * given color. It differs from {@link Color#lerp} by not interpolating straight
   * from one color to the other, but instead going through all the hues in between
   * those two colors. The alpha argument can be thought of as the ratio between
   * the two colors, where 0.0 is this color and 1.0 is the first argument.
   *
   * @param {Color} color - The color to converge on.
   * @param {number} alpha - The interpolation factor in the closed interval `[0,1]`.
   * @return {Color} A reference to this color.
   */
  lerpHSL(color, alpha) {
    this.getHSL(_hslA);
    color.getHSL(_hslB);
    if (_hslA.s === 0) _hslA.h = _hslB.h;
    if (_hslB.s === 0) _hslB.h = _hslA.h;
    const h = lerp(_hslA.h, _hslB.h, alpha);
    const s = lerp(_hslA.s, _hslB.s, alpha);
    const l = lerp(_hslA.l, _hslB.l, alpha);
    this.setHSL(h, s, l);
    return this;
  }
  /**
   * Sets the color's RGB components from the given 3D vector.
   *
   * @param {Vector3} v - The vector to set.
   * @return {Color} A reference to this color.
   */
  setFromVector3(v) {
    this.r = v.x;
    this.g = v.y;
    this.b = v.z;
    return this;
  }
  /**
   * Transforms this color with the given 3x3 matrix.
   *
   * @param {Matrix3} m - The matrix.
   * @return {Color} A reference to this color.
   */
  applyMatrix3(m) {
    const r = this.r, g = this.g, b = this.b;
    const e = m.elements;
    this.r = e[0] * r + e[3] * g + e[6] * b;
    this.g = e[1] * r + e[4] * g + e[7] * b;
    this.b = e[2] * r + e[5] * g + e[8] * b;
    return this;
  }
  /**
   * Returns `true` if this color is equal with the given one.
   *
   * @param {Color} c - The color to test for equality.
   * @return {boolean} Whether this bounding color is equal with the given one.
   */
  equals(c) {
    return c.r === this.r && c.g === this.g && c.b === this.b;
  }
  /**
   * Sets this color's RGB components from the given array.
   *
   * @param {Array<number>} array - An array holding the RGB values.
   * @param {number} [offset=0] - The offset into the array.
   * @return {Color} A reference to this color.
   */
  fromArray(array, offset = 0) {
    this.r = array[offset];
    this.g = array[offset + 1];
    this.b = array[offset + 2];
    return this;
  }
  /**
   * Writes the RGB components of this color to the given array. If no array is provided,
   * the method returns a new instance.
   *
   * @param {Array<number>} [array=[]] - The target array holding the color components.
   * @param {number} [offset=0] - Index of the first element in the array.
   * @return {Array<number>} The color components.
   */
  toArray(array = [], offset = 0) {
    array[offset] = this.r;
    array[offset + 1] = this.g;
    array[offset + 2] = this.b;
    return array;
  }
  /**
   * Sets the components of this color from the given buffer attribute.
   *
   * @param {BufferAttribute} attribute - The buffer attribute holding color data.
   * @param {number} index - The index into the attribute.
   * @return {Color} A reference to this color.
   */
  fromBufferAttribute(attribute, index) {
    this.r = attribute.getX(index);
    this.g = attribute.getY(index);
    this.b = attribute.getZ(index);
    return this;
  }
  /**
   * This methods defines the serialization result of this class. Returns the color
   * as a hexadecimal value.
   *
   * @return {number} The hexadecimal value.
   */
  toJSON() {
    return this.getHex();
  }
  *[Symbol.iterator]() {
    yield this.r;
    yield this.g;
    yield this.b;
  }
};
var _color = /* @__PURE__ */ new Color();
Color.NAMES = _colorKeywords;
var _v0$2 = /* @__PURE__ */ new Vector3();
var _v1$5 = /* @__PURE__ */ new Vector3();
var _v2$4 = /* @__PURE__ */ new Vector3();
var _v3$2 = /* @__PURE__ */ new Vector3();
var _vab = /* @__PURE__ */ new Vector3();
var _vac = /* @__PURE__ */ new Vector3();
var _vbc = /* @__PURE__ */ new Vector3();
var _vap = /* @__PURE__ */ new Vector3();
var _vbp = /* @__PURE__ */ new Vector3();
var _vcp = /* @__PURE__ */ new Vector3();
var _v40 = /* @__PURE__ */ new Vector4();
var _v41 = /* @__PURE__ */ new Vector4();
var _v42 = /* @__PURE__ */ new Vector4();
var Triangle = class _Triangle {
  /**
   * Constructs a new triangle.
   *
   * @param {Vector3} [a=(0,0,0)] - The first corner of the triangle.
   * @param {Vector3} [b=(0,0,0)] - The second corner of the triangle.
   * @param {Vector3} [c=(0,0,0)] - The third corner of the triangle.
   */
  constructor(a = new Vector3(), b = new Vector3(), c = new Vector3()) {
    this.a = a;
    this.b = b;
    this.c = c;
  }
  /**
   * Computes the normal vector of a triangle.
   *
   * @param {Vector3} a - The first corner of the triangle.
   * @param {Vector3} b - The second corner of the triangle.
   * @param {Vector3} c - The third corner of the triangle.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} The triangle's normal.
   */
  static getNormal(a, b, c, target) {
    target.subVectors(c, b);
    _v0$2.subVectors(a, b);
    target.cross(_v0$2);
    const targetLengthSq = target.lengthSq();
    if (targetLengthSq > 0) {
      return target.multiplyScalar(1 / Math.sqrt(targetLengthSq));
    }
    return target.set(0, 0, 0);
  }
  /**
   * Computes a barycentric coordinates from the given vector.
   * Returns `null` if the triangle is degenerate.
   *
   * @param {Vector3} point - A point in 3D space.
   * @param {Vector3} a - The first corner of the triangle.
   * @param {Vector3} b - The second corner of the triangle.
   * @param {Vector3} c - The third corner of the triangle.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {?Vector3} The barycentric coordinates for the given point
   */
  static getBarycoord(point, a, b, c, target) {
    _v0$2.subVectors(c, a);
    _v1$5.subVectors(b, a);
    _v2$4.subVectors(point, a);
    const dot00 = _v0$2.dot(_v0$2);
    const dot01 = _v0$2.dot(_v1$5);
    const dot02 = _v0$2.dot(_v2$4);
    const dot11 = _v1$5.dot(_v1$5);
    const dot12 = _v1$5.dot(_v2$4);
    const denom = dot00 * dot11 - dot01 * dot01;
    if (denom === 0) {
      target.set(0, 0, 0);
      return null;
    }
    const invDenom = 1 / denom;
    const u = (dot11 * dot02 - dot01 * dot12) * invDenom;
    const v = (dot00 * dot12 - dot01 * dot02) * invDenom;
    return target.set(1 - u - v, v, u);
  }
  /**
   * Returns `true` if the given point, when projected onto the plane of the
   * triangle, lies within the triangle.
   *
   * @param {Vector3} point - The point in 3D space to test.
   * @param {Vector3} a - The first corner of the triangle.
   * @param {Vector3} b - The second corner of the triangle.
   * @param {Vector3} c - The third corner of the triangle.
   * @return {boolean} Whether the given point, when projected onto the plane of the
   * triangle, lies within the triangle or not.
   */
  static containsPoint(point, a, b, c) {
    if (this.getBarycoord(point, a, b, c, _v3$2) === null) {
      return false;
    }
    return _v3$2.x >= 0 && _v3$2.y >= 0 && _v3$2.x + _v3$2.y <= 1;
  }
  /**
   * Computes the value barycentrically interpolated for the given point on the
   * triangle. Returns `null` if the triangle is degenerate.
   *
   * @param {Vector3} point - Position of interpolated point.
   * @param {Vector3} p1 - The first corner of the triangle.
   * @param {Vector3} p2 - The second corner of the triangle.
   * @param {Vector3} p3 - The third corner of the triangle.
   * @param {(Vector2|Vector3|Vector4)} v1 - Value to interpolate of first vertex.
   * @param {(Vector2|Vector3|Vector4)} v2 - Value to interpolate of second vertex.
   * @param {(Vector2|Vector3|Vector4)} v3 - Value to interpolate of third vertex.
   * @param {(Vector2|Vector3|Vector4)} target - The target vector that is used to store the method's result.
   * @return {?(Vector2|Vector3|Vector4)} The interpolated value.
   */
  static getInterpolation(point, p1, p2, p3, v1, v2, v3, target) {
    if (this.getBarycoord(point, p1, p2, p3, _v3$2) === null) {
      target.x = 0;
      target.y = 0;
      if ("z" in target) target.z = 0;
      if ("w" in target) target.w = 0;
      return null;
    }
    target.setScalar(0);
    target.addScaledVector(v1, _v3$2.x);
    target.addScaledVector(v2, _v3$2.y);
    target.addScaledVector(v3, _v3$2.z);
    return target;
  }
  /**
   * Computes the value barycentrically interpolated for the given attribute and indices.
   *
   * @param {BufferAttribute} attr - The attribute to interpolate.
   * @param {number} i1 - Index of first vertex.
   * @param {number} i2 - Index of second vertex.
   * @param {number} i3 - Index of third vertex.
   * @param {Vector3} barycoord - The barycoordinate value to use to interpolate.
   * @param {(Vector2|Vector3|Vector4)} target - The target vector that is used to store the method's result.
   * @return {(Vector2|Vector3|Vector4)} The interpolated attribute value.
   */
  static getInterpolatedAttribute(attr, i1, i2, i3, barycoord, target) {
    _v40.setScalar(0);
    _v41.setScalar(0);
    _v42.setScalar(0);
    _v40.fromBufferAttribute(attr, i1);
    _v41.fromBufferAttribute(attr, i2);
    _v42.fromBufferAttribute(attr, i3);
    target.setScalar(0);
    target.addScaledVector(_v40, barycoord.x);
    target.addScaledVector(_v41, barycoord.y);
    target.addScaledVector(_v42, barycoord.z);
    return target;
  }
  /**
   * Returns `true` if the triangle is front facing when viewed along the given
   * direction, that is, its normal points against `direction`.
   *
   * @param {Vector3} a - The first corner of the triangle.
   * @param {Vector3} b - The second corner of the triangle.
   * @param {Vector3} c - The third corner of the triangle.
   * @param {Vector3} direction - The (normalized) direction vector.
   * @return {boolean} Whether the triangle is front facing when viewed along the given direction or not.
   */
  static isFrontFacing(a, b, c, direction) {
    _v0$2.subVectors(c, b);
    _v1$5.subVectors(a, b);
    return _v0$2.cross(_v1$5).dot(direction) < 0;
  }
  /**
   * Sets the triangle's vertices by copying the given values.
   *
   * @param {Vector3} a - The first corner of the triangle.
   * @param {Vector3} b - The second corner of the triangle.
   * @param {Vector3} c - The third corner of the triangle.
   * @return {Triangle} A reference to this triangle.
   */
  set(a, b, c) {
    this.a.copy(a);
    this.b.copy(b);
    this.c.copy(c);
    return this;
  }
  /**
   * Sets the triangle's vertices by copying the given array values.
   *
   * @param {Array<Vector3>} points - An array with 3D points.
   * @param {number} i0 - The array index representing the first corner of the triangle.
   * @param {number} i1 - The array index representing the second corner of the triangle.
   * @param {number} i2 - The array index representing the third corner of the triangle.
   * @return {Triangle} A reference to this triangle.
   */
  setFromPointsAndIndices(points, i0, i1, i2) {
    this.a.copy(points[i0]);
    this.b.copy(points[i1]);
    this.c.copy(points[i2]);
    return this;
  }
  /**
   * Sets the triangle's vertices by copying the given attribute values.
   *
   * @param {BufferAttribute} attribute - A buffer attribute with 3D points data.
   * @param {number} i0 - The attribute index representing the first corner of the triangle.
   * @param {number} i1 - The attribute index representing the second corner of the triangle.
   * @param {number} i2 - The attribute index representing the third corner of the triangle.
   * @return {Triangle} A reference to this triangle.
   */
  setFromAttributeAndIndices(attribute, i0, i1, i2) {
    this.a.fromBufferAttribute(attribute, i0);
    this.b.fromBufferAttribute(attribute, i1);
    this.c.fromBufferAttribute(attribute, i2);
    return this;
  }
  /**
   * Returns a new triangle with copied values from this instance.
   *
   * @return {Triangle} A clone of this instance.
   */
  clone() {
    return new this.constructor().copy(this);
  }
  /**
   * Copies the values of the given triangle to this instance.
   *
   * @param {Triangle} triangle - The triangle to copy.
   * @return {Triangle} A reference to this triangle.
   */
  copy(triangle) {
    this.a.copy(triangle.a);
    this.b.copy(triangle.b);
    this.c.copy(triangle.c);
    return this;
  }
  /**
   * Computes the area of the triangle.
   *
   * @return {number} The triangle's area.
   */
  getArea() {
    _v0$2.subVectors(this.c, this.b);
    _v1$5.subVectors(this.a, this.b);
    return _v0$2.cross(_v1$5).length() * 0.5;
  }
  /**
   * Computes the midpoint of the triangle.
   *
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} The triangle's midpoint.
   */
  getMidpoint(target) {
    return target.addVectors(this.a, this.b).add(this.c).multiplyScalar(1 / 3);
  }
  /**
   * Computes the normal of the triangle.
   *
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} The triangle's normal.
   */
  getNormal(target) {
    return _Triangle.getNormal(this.a, this.b, this.c, target);
  }
  /**
   * Computes a plane the triangle lies within.
   *
   * @param {Plane} target - The target vector that is used to store the method's result.
   * @return {Plane} The plane the triangle lies within.
   */
  getPlane(target) {
    return target.setFromCoplanarPoints(this.a, this.b, this.c);
  }
  /**
   * Computes a barycentric coordinates from the given vector.
   * Returns `null` if the triangle is degenerate.
   *
   * @param {Vector3} point - A point in 3D space.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {?Vector3} The barycentric coordinates for the given point
   */
  getBarycoord(point, target) {
    return _Triangle.getBarycoord(point, this.a, this.b, this.c, target);
  }
  /**
   * Computes the value barycentrically interpolated for the given point on the
   * triangle. Returns `null` if the triangle is degenerate.
   *
   * @param {Vector3} point - Position of interpolated point.
   * @param {(Vector2|Vector3|Vector4)} v1 - Value to interpolate of first vertex.
   * @param {(Vector2|Vector3|Vector4)} v2 - Value to interpolate of second vertex.
   * @param {(Vector2|Vector3|Vector4)} v3 - Value to interpolate of third vertex.
   * @param {(Vector2|Vector3|Vector4)} target - The target vector that is used to store the method's result.
   * @return {?(Vector2|Vector3|Vector4)} The interpolated value.
   */
  getInterpolation(point, v1, v2, v3, target) {
    return _Triangle.getInterpolation(point, this.a, this.b, this.c, v1, v2, v3, target);
  }
  /**
   * Returns `true` if the given point, when projected onto the plane of the
   * triangle, lies within the triangle.
   *
   * @param {Vector3} point - The point in 3D space to test.
   * @return {boolean} Whether the given point, when projected onto the plane of the
   * triangle, lies within the triangle or not.
   */
  containsPoint(point) {
    return _Triangle.containsPoint(point, this.a, this.b, this.c);
  }
  /**
   * Returns `true` if the triangle is front facing when viewed along the given
   * direction, that is, its normal points against `direction`.
   *
   * @param {Vector3} direction - The (normalized) direction vector.
   * @return {boolean} Whether the triangle is front facing when viewed along the given direction or not.
   */
  isFrontFacing(direction) {
    return _Triangle.isFrontFacing(this.a, this.b, this.c, direction);
  }
  /**
   * Returns `true` if this triangle intersects with the given box.
   *
   * @param {Box3} box - The box to intersect.
   * @return {boolean} Whether this triangle intersects with the given box or not.
   */
  intersectsBox(box2) {
    return box2.intersectsTriangle(this);
  }
  /**
   * Returns the closest point on the triangle to the given point.
   *
   * @param {Vector3} p - The point to compute the closest point for.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} The closest point on the triangle.
   */
  closestPointToPoint(p, target) {
    const a = this.a, b = this.b, c = this.c;
    let v, w;
    _vab.subVectors(b, a);
    _vac.subVectors(c, a);
    _vap.subVectors(p, a);
    const d1 = _vab.dot(_vap);
    const d2 = _vac.dot(_vap);
    if (d1 <= 0 && d2 <= 0) {
      return target.copy(a);
    }
    _vbp.subVectors(p, b);
    const d3 = _vab.dot(_vbp);
    const d4 = _vac.dot(_vbp);
    if (d3 >= 0 && d4 <= d3) {
      return target.copy(b);
    }
    const vc = d1 * d4 - d3 * d2;
    if (vc <= 0 && d1 >= 0 && d3 <= 0 && d1 - d3 > 0) {
      v = d1 / (d1 - d3);
      return target.copy(a).addScaledVector(_vab, v);
    }
    _vcp.subVectors(p, c);
    const d5 = _vab.dot(_vcp);
    const d6 = _vac.dot(_vcp);
    if (d6 >= 0 && d5 <= d6) {
      return target.copy(c);
    }
    const vb = d5 * d2 - d1 * d6;
    if (vb <= 0 && d2 >= 0 && d6 <= 0) {
      w = d2 / (d2 - d6);
      return target.copy(a).addScaledVector(_vac, w);
    }
    const va = d3 * d6 - d5 * d4;
    if (va <= 0 && d4 - d3 >= 0 && d5 - d6 >= 0) {
      _vbc.subVectors(c, b);
      w = (d4 - d3) / (d4 - d3 + (d5 - d6));
      return target.copy(b).addScaledVector(_vbc, w);
    }
    const denom = 1 / (va + vb + vc);
    v = vb * denom;
    w = vc * denom;
    return target.copy(a).addScaledVector(_vab, v).addScaledVector(_vac, w);
  }
  /**
   * Returns `true` if this triangle is equal with the given one.
   *
   * @param {Triangle} triangle - The triangle to test for equality.
   * @return {boolean} Whether this triangle is equal with the given one.
   */
  equals(triangle) {
    return triangle.a.equals(this.a) && triangle.b.equals(this.b) && triangle.c.equals(this.c);
  }
};
var Box3 = class {
  /**
   * Constructs a new bounding box.
   *
   * @param {Vector3} [min=(Infinity,Infinity,Infinity)] - A vector representing the lower boundary of the box.
   * @param {Vector3} [max=(-Infinity,-Infinity,-Infinity)] - A vector representing the upper boundary of the box.
   */
  constructor(min = new Vector3(Infinity, Infinity, Infinity), max = new Vector3(-Infinity, -Infinity, -Infinity)) {
    this.isBox3 = true;
    this.min = min;
    this.max = max;
  }
  /**
   * Sets the lower and upper boundaries of this box.
   * Please note that this method only copies the values from the given objects.
   *
   * @param {Vector3} min - The lower boundary of the box.
   * @param {Vector3} max - The upper boundary of the box.
   * @return {Box3} A reference to this bounding box.
   */
  set(min, max) {
    this.min.copy(min);
    this.max.copy(max);
    return this;
  }
  /**
   * Sets the upper and lower bounds of this box so it encloses the position data
   * in the given array.
   *
   * @param {Array<number>} array - An array holding 3D position data.
   * @return {Box3} A reference to this bounding box.
   */
  setFromArray(array) {
    this.makeEmpty();
    for (let i = 0, il = array.length; i < il; i += 3) {
      this.expandByPoint(_vector$b.fromArray(array, i));
    }
    return this;
  }
  /**
   * Sets the upper and lower bounds of this box so it encloses the position data
   * in the given buffer attribute.
   *
   * @param {BufferAttribute} attribute - A buffer attribute holding 3D position data.
   * @return {Box3} A reference to this bounding box.
   */
  setFromBufferAttribute(attribute) {
    this.makeEmpty();
    for (let i = 0, il = attribute.count; i < il; i++) {
      this.expandByPoint(_vector$b.fromBufferAttribute(attribute, i));
    }
    return this;
  }
  /**
   * Sets the upper and lower bounds of this box so it encloses the position data
   * in the given array.
   *
   * @param {Array<Vector3>} points - An array holding 3D position data as instances of {@link Vector3}.
   * @return {Box3} A reference to this bounding box.
   */
  setFromPoints(points) {
    this.makeEmpty();
    for (let i = 0, il = points.length; i < il; i++) {
      this.expandByPoint(points[i]);
    }
    return this;
  }
  /**
   * Centers this box on the given center vector and sets this box's width, height and
   * depth to the given size values.
   *
   * @param {Vector3} center - The center of the box.
   * @param {Vector3} size - The x, y and z dimensions of the box.
   * @return {Box3} A reference to this bounding box.
   */
  setFromCenterAndSize(center, size) {
    const halfSize = _vector$b.copy(size).multiplyScalar(0.5);
    this.min.copy(center).sub(halfSize);
    this.max.copy(center).add(halfSize);
    return this;
  }
  /**
   * Computes the world-axis-aligned bounding box for the given 3D object
   * (including its children), accounting for the object's, and children's,
   * world transforms. The function may result in a larger box than strictly necessary.
   *
   * Note: To compute the correct bounding box, make sure the given 3D object
   * has an up-to-date world matrix that reflects the current transformation of its
   * ancestor nodes. Call `object.updateWorldMatrix( true, false )` beforehand if
   * you're unsure.
   *
   * @param {Object3D} object - The 3D object to compute the bounding box for.
   * @param {boolean} [precise=false] - If set to `true`, the method computes the smallest
   * world-axis-aligned bounding box at the expense of more computation.
   * @return {Box3} A reference to this bounding box.
   */
  setFromObject(object, precise = false) {
    this.makeEmpty();
    return this.expandByObject(object, precise);
  }
  /**
   * Returns a new box with copied values from this instance.
   *
   * @return {Box3} A clone of this instance.
   */
  clone() {
    return new this.constructor().copy(this);
  }
  /**
   * Copies the values of the given box to this instance.
   *
   * @param {Box3} box - The box to copy.
   * @return {Box3} A reference to this bounding box.
   */
  copy(box2) {
    this.min.copy(box2.min);
    this.max.copy(box2.max);
    return this;
  }
  /**
   * Makes this box empty which means in encloses a zero space in 3D.
   *
   * @return {Box3} A reference to this bounding box.
   */
  makeEmpty() {
    this.min.x = this.min.y = this.min.z = Infinity;
    this.max.x = this.max.y = this.max.z = -Infinity;
    return this;
  }
  /**
   * Returns true if this box includes zero points within its bounds.
   * Note that a box with equal lower and upper bounds still includes one
   * point, the one both bounds share.
   *
   * @return {boolean} Whether this box is empty or not.
   */
  isEmpty() {
    return this.max.x < this.min.x || this.max.y < this.min.y || this.max.z < this.min.z;
  }
  /**
   * Returns the center point of this box.
   *
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} The center point.
   */
  getCenter(target) {
    return this.isEmpty() ? target.set(0, 0, 0) : target.addVectors(this.min, this.max).multiplyScalar(0.5);
  }
  /**
   * Returns the dimensions of this box.
   *
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} The size.
   */
  getSize(target) {
    return this.isEmpty() ? target.set(0, 0, 0) : target.subVectors(this.max, this.min);
  }
  /**
   * Expands the boundaries of this box to include the given point.
   *
   * @param {Vector3} point - The point that should be included by the bounding box.
   * @return {Box3} A reference to this bounding box.
   */
  expandByPoint(point) {
    this.min.min(point);
    this.max.max(point);
    return this;
  }
  /**
   * Expands this box equilaterally by the given vector. The width of this
   * box will be expanded by the x component of the vector in both
   * directions. The height of this box will be expanded by the y component of
   * the vector in both directions. The depth of this box will be
   * expanded by the z component of the vector in both directions.
   *
   * @param {Vector3} vector - The vector that should expand the bounding box.
   * @return {Box3} A reference to this bounding box.
   */
  expandByVector(vector) {
    this.min.sub(vector);
    this.max.add(vector);
    return this;
  }
  /**
   * Expands each dimension of the box by the given scalar. If negative, the
   * dimensions of the box will be contracted.
   *
   * @param {number} scalar - The scalar value that should expand the bounding box.
   * @return {Box3} A reference to this bounding box.
   */
  expandByScalar(scalar) {
    this.min.addScalar(-scalar);
    this.max.addScalar(scalar);
    return this;
  }
  /**
   * Expands the boundaries of this box to include the given 3D object and
   * its children, accounting for the object's, and children's, world
   * transforms. The function may result in a larger box than strictly
   * necessary (unless the precise parameter is set to true).
   *
   * @param {Object3D} object - The 3D object that should expand the bounding box.
   * @param {boolean} [precise=false] - If set to `true`, the method expands the bounding box
   * as little as necessary at the expense of more computation.
   * @return {Box3} A reference to this bounding box.
   */
  expandByObject(object, precise = false) {
    object.updateWorldMatrix(false, false);
    const geometry = object.geometry;
    if (geometry !== void 0) {
      const positionAttribute = geometry.getAttribute("position");
      if (precise === true && positionAttribute !== void 0 && object.isInstancedMesh !== true && object.isBatchedMesh !== true) {
        for (let i = 0, l = positionAttribute.count; i < l; i++) {
          if (object.isMesh === true) {
            object.getVertexPosition(i, _vector$b);
          } else {
            _vector$b.fromBufferAttribute(positionAttribute, i);
          }
          _vector$b.applyMatrix4(object.matrixWorld);
          this.expandByPoint(_vector$b);
        }
      } else {
        if (object.boundingBox !== void 0) {
          if (object.boundingBox === null) {
            object.computeBoundingBox();
          }
          _box$4.copy(object.boundingBox);
        } else {
          if (geometry.boundingBox === null) {
            geometry.computeBoundingBox();
          }
          _box$4.copy(geometry.boundingBox);
        }
        _box$4.applyMatrix4(object.matrixWorld);
        this.union(_box$4);
      }
    }
    const children = object.children;
    for (let i = 0, l = children.length; i < l; i++) {
      this.expandByObject(children[i], precise);
    }
    return this;
  }
  /**
   * Returns `true` if the given point lies within or on the boundaries of this box.
   *
   * @param {Vector3} point - The point to test.
   * @return {boolean} Whether the bounding box contains the given point or not.
   */
  containsPoint(point) {
    return point.x >= this.min.x && point.x <= this.max.x && point.y >= this.min.y && point.y <= this.max.y && point.z >= this.min.z && point.z <= this.max.z;
  }
  /**
   * Returns `true` if this bounding box includes the entirety of the given bounding box.
   * If this box and the given one are identical, this function also returns `true`.
   *
   * @param {Box3} box - The bounding box to test.
   * @return {boolean} Whether the bounding box contains the given bounding box or not.
   */
  containsBox(box2) {
    return this.min.x <= box2.min.x && box2.max.x <= this.max.x && this.min.y <= box2.min.y && box2.max.y <= this.max.y && this.min.z <= box2.min.z && box2.max.z <= this.max.z;
  }
  /**
   * Returns a point as a proportion of this box's width, height and depth.
   *
   * @param {Vector3} point - A point in 3D space.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} A point as a proportion of this box's width, height and depth.
   */
  getParameter(point, target) {
    return target.set(
      (point.x - this.min.x) / (this.max.x - this.min.x),
      (point.y - this.min.y) / (this.max.y - this.min.y),
      (point.z - this.min.z) / (this.max.z - this.min.z)
    );
  }
  /**
   * Returns `true` if the given bounding box intersects with this bounding box.
   *
   * @param {Box3} box - The bounding box to test.
   * @return {boolean} Whether the given bounding box intersects with this bounding box.
   */
  intersectsBox(box2) {
    return box2.max.x >= this.min.x && box2.min.x <= this.max.x && box2.max.y >= this.min.y && box2.min.y <= this.max.y && box2.max.z >= this.min.z && box2.min.z <= this.max.z;
  }
  /**
   * Returns `true` if the given bounding sphere intersects with this bounding box.
   *
   * @param {Sphere} sphere - The bounding sphere to test.
   * @return {boolean} Whether the given bounding sphere intersects with this bounding box.
   */
  intersectsSphere(sphere) {
    if (sphere.isEmpty()) return false;
    this.clampPoint(sphere.center, _vector$b);
    return _vector$b.distanceToSquared(sphere.center) <= sphere.radius * sphere.radius;
  }
  /**
   * Returns `true` if the given plane intersects with this bounding box.
   *
   * @param {Plane} plane - The plane to test.
   * @return {boolean} Whether the given plane intersects with this bounding box.
   */
  intersectsPlane(plane) {
    let min, max;
    if (plane.normal.x > 0) {
      min = plane.normal.x * this.min.x;
      max = plane.normal.x * this.max.x;
    } else {
      min = plane.normal.x * this.max.x;
      max = plane.normal.x * this.min.x;
    }
    if (plane.normal.y > 0) {
      min += plane.normal.y * this.min.y;
      max += plane.normal.y * this.max.y;
    } else {
      min += plane.normal.y * this.max.y;
      max += plane.normal.y * this.min.y;
    }
    if (plane.normal.z > 0) {
      min += plane.normal.z * this.min.z;
      max += plane.normal.z * this.max.z;
    } else {
      min += plane.normal.z * this.max.z;
      max += plane.normal.z * this.min.z;
    }
    return min <= -plane.constant && max >= -plane.constant;
  }
  /**
   * Returns `true` if the given triangle intersects with this bounding box.
   *
   * @param {Triangle} triangle - The triangle to test.
   * @return {boolean} Whether the given triangle intersects with this bounding box.
   */
  intersectsTriangle(triangle) {
    if (this.isEmpty()) {
      return false;
    }
    this.getCenter(_center);
    _extents.subVectors(this.max, _center);
    _v0$1.subVectors(triangle.a, _center);
    _v1$4.subVectors(triangle.b, _center);
    _v2$3.subVectors(triangle.c, _center);
    if (!satForAxes(_aabbAxes, _v0$1, _v1$4, _v2$3, _extents)) {
      return false;
    }
    _f0.subVectors(_v1$4, _v0$1);
    _f1.subVectors(_v2$3, _v1$4);
    _f2.subVectors(_v0$1, _v2$3);
    let axes = [
      0,
      -_f0.z,
      _f0.y,
      0,
      -_f1.z,
      _f1.y,
      0,
      -_f2.z,
      _f2.y,
      _f0.z,
      0,
      -_f0.x,
      _f1.z,
      0,
      -_f1.x,
      _f2.z,
      0,
      -_f2.x,
      -_f0.y,
      _f0.x,
      0,
      -_f1.y,
      _f1.x,
      0,
      -_f2.y,
      _f2.x,
      0
    ];
    if (!satForAxes(axes, _v0$1, _v1$4, _v2$3, _extents)) {
      return false;
    }
    _triangleNormal.crossVectors(_f0, _f1);
    axes = [_triangleNormal.x, _triangleNormal.y, _triangleNormal.z];
    return satForAxes(axes, _v0$1, _v1$4, _v2$3, _extents);
  }
  /**
   * Clamps the given point within the bounds of this box.
   *
   * @param {Vector3} point - The point to clamp.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} The clamped point.
   */
  clampPoint(point, target) {
    return target.copy(point).clamp(this.min, this.max);
  }
  /**
   * Returns the euclidean distance from any edge of this box to the specified point. If
   * the given point lies inside of this box, the distance will be `0`.
   *
   * @param {Vector3} point - The point to compute the distance to.
   * @return {number} The euclidean distance.
   */
  distanceToPoint(point) {
    return this.clampPoint(point, _vector$b).distanceTo(point);
  }
  /**
   * Returns a bounding sphere that encloses this bounding box.
   *
   * @param {Sphere} target - The target sphere that is used to store the method's result.
   * @return {Sphere} The bounding sphere that encloses this bounding box.
   */
  getBoundingSphere(target) {
    if (this.isEmpty()) {
      target.makeEmpty();
    } else {
      this.getCenter(target.center);
      target.radius = this.getSize(_vector$b).length() * 0.5;
    }
    return target;
  }
  /**
   * Computes the intersection of this bounding box and the given one, setting the upper
   * bound of this box to the lesser of the two boxes' upper bounds and the
   * lower bound of this box to the greater of the two boxes' lower bounds. If
   * there's no overlap, makes this box empty.
   *
   * @param {Box3} box - The bounding box to intersect with.
   * @return {Box3} A reference to this bounding box.
   */
  intersect(box2) {
    this.min.max(box2.min);
    this.max.min(box2.max);
    if (this.isEmpty()) this.makeEmpty();
    return this;
  }
  /**
   * Computes the union of this box and another and the given one, setting the upper
   * bound of this box to the greater of the two boxes' upper bounds and the
   * lower bound of this box to the lesser of the two boxes' lower bounds.
   *
   * @param {Box3} box - The bounding box that will be unioned with this instance.
   * @return {Box3} A reference to this bounding box.
   */
  union(box2) {
    this.min.min(box2.min);
    this.max.max(box2.max);
    return this;
  }
  /**
   * Transforms this bounding box by the given 4x4 transformation matrix.
   *
   * @param {Matrix4} matrix - The transformation matrix.
   * @return {Box3} A reference to this bounding box.
   */
  applyMatrix4(matrix) {
    if (this.isEmpty()) return this;
    _points[0].set(this.min.x, this.min.y, this.min.z).applyMatrix4(matrix);
    _points[1].set(this.min.x, this.min.y, this.max.z).applyMatrix4(matrix);
    _points[2].set(this.min.x, this.max.y, this.min.z).applyMatrix4(matrix);
    _points[3].set(this.min.x, this.max.y, this.max.z).applyMatrix4(matrix);
    _points[4].set(this.max.x, this.min.y, this.min.z).applyMatrix4(matrix);
    _points[5].set(this.max.x, this.min.y, this.max.z).applyMatrix4(matrix);
    _points[6].set(this.max.x, this.max.y, this.min.z).applyMatrix4(matrix);
    _points[7].set(this.max.x, this.max.y, this.max.z).applyMatrix4(matrix);
    this.setFromPoints(_points);
    return this;
  }
  /**
   * Adds the given offset to both the upper and lower bounds of this bounding box,
   * effectively moving it in 3D space.
   *
   * @param {Vector3} offset - The offset that should be used to translate the bounding box.
   * @return {Box3} A reference to this bounding box.
   */
  translate(offset) {
    this.min.add(offset);
    this.max.add(offset);
    return this;
  }
  /**
   * Returns `true` if this bounding box is equal with the given one.
   *
   * @param {Box3} box - The box to test for equality.
   * @return {boolean} Whether this bounding box is equal with the given one.
   */
  equals(box2) {
    return box2.min.equals(this.min) && box2.max.equals(this.max);
  }
  /**
   * Returns a serialized structure of the bounding box.
   *
   * @return {Object} Serialized structure with fields representing the object state.
   */
  toJSON() {
    return {
      min: this.min.toArray(),
      max: this.max.toArray()
    };
  }
  /**
   * Sets this bounding box from the given serialized structure.
   *
   * @param {Object} json - The serialized json to set the box from.
   * @return {Box3} A reference to this bounding box.
   */
  fromJSON(json) {
    this.min.fromArray(json.min);
    this.max.fromArray(json.max);
    return this;
  }
};
var _points = [
  /* @__PURE__ */ new Vector3(),
  /* @__PURE__ */ new Vector3(),
  /* @__PURE__ */ new Vector3(),
  /* @__PURE__ */ new Vector3(),
  /* @__PURE__ */ new Vector3(),
  /* @__PURE__ */ new Vector3(),
  /* @__PURE__ */ new Vector3(),
  /* @__PURE__ */ new Vector3()
];
var _vector$b = /* @__PURE__ */ new Vector3();
var _box$4 = /* @__PURE__ */ new Box3();
var _v0$1 = /* @__PURE__ */ new Vector3();
var _v1$4 = /* @__PURE__ */ new Vector3();
var _v2$3 = /* @__PURE__ */ new Vector3();
var _f0 = /* @__PURE__ */ new Vector3();
var _f1 = /* @__PURE__ */ new Vector3();
var _f2 = /* @__PURE__ */ new Vector3();
var _center = /* @__PURE__ */ new Vector3();
var _extents = /* @__PURE__ */ new Vector3();
var _triangleNormal = /* @__PURE__ */ new Vector3();
var _testAxis = /* @__PURE__ */ new Vector3();
var _aabbAxes = [1, 0, 0, 0, 1, 0, 0, 0, 1];
function satForAxes(axes, v0, v1, v2, extents) {
  for (let i = 0, j = axes.length - 3; i <= j; i += 3) {
    _testAxis.fromArray(axes, i);
    const r = extents.x * Math.abs(_testAxis.x) + extents.y * Math.abs(_testAxis.y) + extents.z * Math.abs(_testAxis.z);
    const p0 = v0.dot(_testAxis);
    const p1 = v1.dot(_testAxis);
    const p2 = v2.dot(_testAxis);
    if (Math.max(-Math.max(p0, p1, p2), Math.min(p0, p1, p2)) > r) {
      return false;
    }
  }
  return true;
}
var _vector$a = /* @__PURE__ */ new Vector3();
var _vector2$1 = /* @__PURE__ */ new Vector2();
var _id$2 = 0;
var BufferAttribute = class extends EventDispatcher {
  /**
   * Constructs a new buffer attribute.
   *
   * @param {TypedArray} array - The array holding the attribute data.
   * @param {number} itemSize - The item size.
   * @param {boolean} [normalized=false] - Whether the data are normalized or not.
   */
  constructor(array, itemSize, normalized = false) {
    super();
    if (Array.isArray(array)) {
      throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");
    }
    this.isBufferAttribute = true;
    Object.defineProperty(this, "id", { value: _id$2++ });
    this.name = "";
    this.array = array;
    this.itemSize = itemSize;
    this.count = array !== void 0 ? array.length / itemSize : 0;
    this.normalized = normalized;
    this.usage = StaticDrawUsage;
    this.updateRanges = [];
    this.gpuType = FloatType;
    this.version = 0;
    this._normalizationScale = array !== void 0 ? getNormalizationScale(array) : void 0;
  }
  /**
   * A callback function that is executed after the renderer has transferred the attribute
   * array data to the GPU.
   */
  onUploadCallback() {
  }
  /**
   * Flag to indicate that this attribute has changed and should be re-sent to
   * the GPU. Set this to `true` when you modify the value of the array.
   *
   * @type {boolean}
   * @default false
   * @param {boolean} value
   */
  set needsUpdate(value) {
    if (value === true) this.version++;
  }
  /**
   * Sets the usage of this buffer attribute.
   *
   * @param {(StaticDrawUsage|DynamicDrawUsage|StreamDrawUsage|StaticReadUsage|DynamicReadUsage|StreamReadUsage|StaticCopyUsage|DynamicCopyUsage|StreamCopyUsage)} value - The usage to set.
   * @return {BufferAttribute} A reference to this buffer attribute.
   */
  setUsage(value) {
    this.usage = value;
    return this;
  }
  /**
   * Adds a range of data in the data array to be updated on the GPU. The ranges are
   * applied with the next upload triggered via `needsUpdate` and cleared afterwards.
   *
   * @param {number} start - The index into the array (in elements, not items) at which to start the update.
   * @param {number} count - The number of components to update.
   */
  addUpdateRange(start, count) {
    this.updateRanges.push({ start, count });
  }
  /**
   * Clears the update ranges.
   */
  clearUpdateRanges() {
    this.updateRanges.length = 0;
  }
  /**
   * Copies the values of the given buffer attribute to this instance.
   *
   * @param {BufferAttribute} source - The buffer attribute to copy.
   * @return {BufferAttribute} A reference to this instance.
   */
  copy(source) {
    this.name = source.name;
    this.array = new source.array.constructor(source.array);
    this.itemSize = source.itemSize;
    this.count = source.count;
    this.normalized = source.normalized;
    this.usage = source.usage;
    this.gpuType = source.gpuType;
    this._normalizationScale = source._normalizationScale;
    return this;
  }
  /**
   * Copies a vector from the given buffer attribute to this one. The start
   * and destination position in the attribute buffers are represented by the
   * given indices.
   *
   * @param {number} index1 - The destination index into this buffer attribute.
   * @param {BufferAttribute} attribute - The buffer attribute to copy from.
   * @param {number} index2 - The source index into the given buffer attribute.
   * @return {BufferAttribute} A reference to this instance.
   */
  copyAt(index1, attribute, index2) {
    index1 *= this.itemSize;
    index2 *= attribute.itemSize;
    for (let i = 0, l = this.itemSize; i < l; i++) {
      this.array[index1 + i] = attribute.array[index2 + i];
    }
    return this;
  }
  /**
   * Copies the given array data into this buffer attribute.
   *
   * @param {(TypedArray|Array)} array - The array to copy.
   * @return {BufferAttribute} A reference to this instance.
   */
  copyArray(array) {
    this.array.set(array);
    return this;
  }
  /**
   * Applies the given 3x3 matrix to the given attribute. Works with
   * item size `2` and `3`.
   *
   * @param {Matrix3} m - The matrix to apply.
   * @return {BufferAttribute} A reference to this instance.
   */
  applyMatrix3(m) {
    if (this.itemSize === 2) {
      for (let i = 0, l = this.count; i < l; i++) {
        _vector2$1.fromBufferAttribute(this, i);
        _vector2$1.applyMatrix3(m);
        this.setXY(i, _vector2$1.x, _vector2$1.y);
      }
    } else if (this.itemSize === 3) {
      for (let i = 0, l = this.count; i < l; i++) {
        _vector$a.fromBufferAttribute(this, i);
        _vector$a.applyMatrix3(m);
        this.setXYZ(i, _vector$a.x, _vector$a.y, _vector$a.z);
      }
    }
    return this;
  }
  /**
   * Applies the given 4x4 matrix to the given attribute. Only works with
   * item size `3`.
   *
   * @param {Matrix4} m - The matrix to apply.
   * @return {BufferAttribute} A reference to this instance.
   */
  applyMatrix4(m) {
    for (let i = 0, l = this.count; i < l; i++) {
      _vector$a.fromBufferAttribute(this, i);
      _vector$a.applyMatrix4(m);
      this.setXYZ(i, _vector$a.x, _vector$a.y, _vector$a.z);
    }
    return this;
  }
  /**
   * Applies the given 3x3 normal matrix to the given attribute. Only works with
   * item size `3`.
   *
   * @param {Matrix3} m - The normal matrix to apply.
   * @return {BufferAttribute} A reference to this instance.
   */
  applyNormalMatrix(m) {
    for (let i = 0, l = this.count; i < l; i++) {
      _vector$a.fromBufferAttribute(this, i);
      _vector$a.applyNormalMatrix(m);
      this.setXYZ(i, _vector$a.x, _vector$a.y, _vector$a.z);
    }
    return this;
  }
  /**
   * Applies the given 4x4 matrix to the given attribute. Only works with
   * item size `3` and with direction vectors.
   *
   * @param {Matrix4} m - The matrix to apply.
   * @return {BufferAttribute} A reference to this instance.
   */
  transformDirection(m) {
    for (let i = 0, l = this.count; i < l; i++) {
      _vector$a.fromBufferAttribute(this, i);
      _vector$a.transformDirection(m);
      this.setXYZ(i, _vector$a.x, _vector$a.y, _vector$a.z);
    }
    return this;
  }
  /**
   * Sets the given array data in the buffer attribute.
   *
   * @param {(TypedArray|Array)} value - The array data to set.
   * @param {number} [offset=0] - The offset in this buffer attribute's array.
   * @return {BufferAttribute} A reference to this instance.
   */
  set(value, offset = 0) {
    this.array.set(value, offset);
    return this;
  }
  /**
   * Returns the given component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @param {number} component - The component index.
   * @return {number} The returned value.
   */
  getComponent(index, component) {
    let value = this.array[index * this.itemSize + component];
    if (this.normalized) value = this._denormalize(value);
    return value;
  }
  /**
   * Sets the given value to the given component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @param {number} component - The component index.
   * @param {number} value - The value to set.
   * @return {BufferAttribute} A reference to this instance.
   */
  setComponent(index, component, value) {
    if (this.normalized) value = this._normalize(value);
    this.array[index * this.itemSize + component] = value;
    return this;
  }
  /**
   * Returns the x component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @return {number} The x component.
   */
  getX(index) {
    let x = this.array[index * this.itemSize];
    if (this.normalized) x = this._denormalize(x);
    return x;
  }
  /**
   * Sets the x component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @param {number} x - The value to set.
   * @return {BufferAttribute} A reference to this instance.
   */
  setX(index, x) {
    if (this.normalized) x = this._normalize(x);
    this.array[index * this.itemSize] = x;
    return this;
  }
  /**
   * Returns the y component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @return {number} The y component.
   */
  getY(index) {
    let y = this.array[index * this.itemSize + 1];
    if (this.normalized) y = this._denormalize(y);
    return y;
  }
  /**
   * Sets the y component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @param {number} y - The value to set.
   * @return {BufferAttribute} A reference to this instance.
   */
  setY(index, y) {
    if (this.normalized) y = this._normalize(y);
    this.array[index * this.itemSize + 1] = y;
    return this;
  }
  /**
   * Returns the z component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @return {number} The z component.
   */
  getZ(index) {
    let z = this.array[index * this.itemSize + 2];
    if (this.normalized) z = this._denormalize(z);
    return z;
  }
  /**
   * Sets the z component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @param {number} z - The value to set.
   * @return {BufferAttribute} A reference to this instance.
   */
  setZ(index, z) {
    if (this.normalized) z = this._normalize(z);
    this.array[index * this.itemSize + 2] = z;
    return this;
  }
  /**
   * Returns the w component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @return {number} The w component.
   */
  getW(index) {
    let w = this.array[index * this.itemSize + 3];
    if (this.normalized) w = this._denormalize(w);
    return w;
  }
  /**
   * Sets the w component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @param {number} w - The value to set.
   * @return {BufferAttribute} A reference to this instance.
   */
  setW(index, w) {
    if (this.normalized) w = this._normalize(w);
    this.array[index * this.itemSize + 3] = w;
    return this;
  }
  /**
   * Sets the x and y component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @param {number} x - The value for the x component to set.
   * @param {number} y - The value for the y component to set.
   * @return {BufferAttribute} A reference to this instance.
   */
  setXY(index, x, y) {
    index *= this.itemSize;
    if (this.normalized) {
      x = this._normalize(x);
      y = this._normalize(y);
    }
    this.array[index + 0] = x;
    this.array[index + 1] = y;
    return this;
  }
  /**
   * Sets the x, y and z component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @param {number} x - The value for the x component to set.
   * @param {number} y - The value for the y component to set.
   * @param {number} z - The value for the z component to set.
   * @return {BufferAttribute} A reference to this instance.
   */
  setXYZ(index, x, y, z) {
    index *= this.itemSize;
    if (this.normalized) {
      x = this._normalize(x);
      y = this._normalize(y);
      z = this._normalize(z);
    }
    this.array[index + 0] = x;
    this.array[index + 1] = y;
    this.array[index + 2] = z;
    return this;
  }
  /**
   * Sets the x, y, z and w component of the vector at the given index.
   *
   * @param {number} index - The index into the buffer attribute.
   * @param {number} x - The value for the x component to set.
   * @param {number} y - The value for the y component to set.
   * @param {number} z - The value for the z component to set.
   * @param {number} w - The value for the w component to set.
   * @return {BufferAttribute} A reference to this instance.
   */
  setXYZW(index, x, y, z, w) {
    index *= this.itemSize;
    if (this.normalized) {
      x = this._normalize(x);
      y = this._normalize(y);
      z = this._normalize(z);
      w = this._normalize(w);
    }
    this.array[index + 0] = x;
    this.array[index + 1] = y;
    this.array[index + 2] = z;
    this.array[index + 3] = w;
    return this;
  }
  /**
   * Sets the given callback function that is executed after the Renderer has transferred
   * the attribute array data to the GPU. Can be used to perform clean-up operations after
   * the upload when attribute data are not needed anymore on the CPU side.
   *
   * @param {Function} callback - The `onUpload()` callback.
   * @return {BufferAttribute} A reference to this instance.
   */
  onUpload(callback) {
    this.onUploadCallback = callback;
    return this;
  }
  /**
   * Returns a new buffer attribute with copied values from this instance.
   *
   * @return {BufferAttribute} A clone of this instance.
   */
  clone() {
    return new this.constructor(this.array, this.itemSize).copy(this);
  }
  /**
   * Serializes the buffer attribute into JSON.
   *
   * @return {Object} A JSON object representing the serialized buffer attribute.
   */
  toJSON() {
    const data = {
      itemSize: this.itemSize,
      type: this.array.constructor.name,
      array: Array.from(this.array),
      normalized: this.normalized
    };
    data.name = this.name;
    data.usage = this.usage;
    data.gpuType = this.gpuType;
    return data;
  }
  /**
   * Frees the GPU-related resources allocated by this instance. Available only in {@link WebGPURenderer}.
   */
  dispose() {
    this.dispatchEvent({ type: "dispose" });
  }
  /**
   * Denormalizes the value using cached normalization factor.
   *
   * @private
   */
  _denormalize(value) {
    const scale = this._normalizationScale;
    return scale !== void 0 ? Math.max(value / scale, -1) : denormalize(value, this.array);
  }
  /**
   * Normalizes the value using cached normalization factor.
   *
   * @private
   */
  _normalize(value) {
    const scale = this._normalizationScale;
    return scale !== void 0 ? Math.round(value * scale) : normalize(value, this.array);
  }
};
var Uint16BufferAttribute = class extends BufferAttribute {
  /**
   * Constructs a new buffer attribute.
   *
   * @param {(Array<number>|Uint16Array)} array - The array holding the attribute data.
   * @param {number} itemSize - The item size.
   * @param {boolean} [normalized=false] - Whether the data are normalized or not.
   */
  constructor(array, itemSize, normalized) {
    super(new Uint16Array(array), itemSize, normalized);
  }
};
var Uint32BufferAttribute = class extends BufferAttribute {
  /**
   * Constructs a new buffer attribute.
   *
   * @param {(Array<number>|Uint32Array)} array - The array holding the attribute data.
   * @param {number} itemSize - The item size.
   * @param {boolean} [normalized=false] - Whether the data are normalized or not.
   */
  constructor(array, itemSize, normalized) {
    super(new Uint32Array(array), itemSize, normalized);
  }
};
var Float32BufferAttribute = class extends BufferAttribute {
  /**
   * Constructs a new buffer attribute.
   *
   * @param {(Array<number>|Float32Array)} array - The array holding the attribute data.
   * @param {number} itemSize - The item size.
   * @param {boolean} [normalized=false] - Whether the data are normalized or not.
   */
  constructor(array, itemSize, normalized) {
    super(new Float32Array(array), itemSize, normalized);
  }
};
var _box$3 = /* @__PURE__ */ new Box3();
var _v1$3 = /* @__PURE__ */ new Vector3();
var _v2$2 = /* @__PURE__ */ new Vector3();
var Sphere = class {
  /**
   * Constructs a new sphere.
   *
   * @param {Vector3} [center=(0,0,0)] - The center of the sphere
   * @param {number} [radius=-1] - The radius of the sphere.
   */
  constructor(center = new Vector3(), radius = -1) {
    this.isSphere = true;
    this.center = center;
    this.radius = radius;
  }
  /**
   * Sets the sphere's components by copying the given values.
   *
   * @param {Vector3} center - The center.
   * @param {number} radius - The radius.
   * @return {Sphere} A reference to this sphere.
   */
  set(center, radius) {
    this.center.copy(center);
    this.radius = radius;
    return this;
  }
  /**
   * Computes a bounding sphere for the given list of points.
   * If the optional center point is given, it is used as the sphere's
   * center. Otherwise, the center of the axis-aligned bounding box
   * encompassing the points is calculated. The radius is the distance
   * to the farthest point, so the result is not necessarily the minimal
   * bounding sphere.
   *
   * @param {Array<Vector3>} points - A list of points in 3D space.
   * @param {Vector3} [optionalCenter] - The center of the sphere.
   * @return {Sphere} A reference to this sphere.
   */
  setFromPoints(points, optionalCenter) {
    const center = this.center;
    if (optionalCenter !== void 0) {
      center.copy(optionalCenter);
    } else {
      _box$3.setFromPoints(points).getCenter(center);
    }
    let maxRadiusSq = 0;
    for (let i = 0, il = points.length; i < il; i++) {
      maxRadiusSq = Math.max(maxRadiusSq, center.distanceToSquared(points[i]));
    }
    this.radius = Math.sqrt(maxRadiusSq);
    return this;
  }
  /**
   * Copies the values of the given sphere to this instance.
   *
   * @param {Sphere} sphere - The sphere to copy.
   * @return {Sphere} A reference to this sphere.
   */
  copy(sphere) {
    this.center.copy(sphere.center);
    this.radius = sphere.radius;
    return this;
  }
  /**
   * Returns `true` if the sphere is empty (the radius set to a negative number).
   *
   * Spheres with a radius of `0` contain only their center point and are not
   * considered to be empty.
   *
   * @return {boolean} Whether this sphere is empty or not.
   */
  isEmpty() {
    return this.radius < 0;
  }
  /**
   * Makes this sphere empty which means in encloses a zero space in 3D.
   *
   * @return {Sphere} A reference to this sphere.
   */
  makeEmpty() {
    this.center.set(0, 0, 0);
    this.radius = -1;
    return this;
  }
  /**
   * Returns `true` if this sphere contains the given point inclusive of
   * the surface of the sphere.
   *
   * @param {Vector3} point - The point to check.
   * @return {boolean} Whether this sphere contains the given point or not.
   */
  containsPoint(point) {
    return this.radius >= 0 && point.distanceToSquared(this.center) <= this.radius * this.radius;
  }
  /**
   * Returns the closest distance from the boundary of the sphere to the
   * given point. If the sphere contains the point, the distance will
   * be negative.
   *
   * @param {Vector3} point - The point to compute the distance to.
   * @return {number} The distance to the point.
   */
  distanceToPoint(point) {
    return point.distanceTo(this.center) - this.radius;
  }
  /**
   * Returns `true` if this sphere intersects with the given one.
   *
   * @param {Sphere} sphere - The sphere to test.
   * @return {boolean} Whether this sphere intersects with the given one or not.
   */
  intersectsSphere(sphere) {
    if (this.isEmpty() || sphere.isEmpty()) return false;
    const radiusSum = this.radius + sphere.radius;
    return sphere.center.distanceToSquared(this.center) <= radiusSum * radiusSum;
  }
  /**
   * Returns `true` if this sphere intersects with the given box.
   *
   * @param {Box3} box - The box to test.
   * @return {boolean} Whether this sphere intersects with the given box or not.
   */
  intersectsBox(box2) {
    return box2.intersectsSphere(this);
  }
  /**
   * Returns `true` if this sphere intersects with the given plane.
   *
   * @param {Plane} plane - The plane to test.
   * @return {boolean} Whether this sphere intersects with the given plane or not.
   */
  intersectsPlane(plane) {
    return Math.abs(plane.distanceToPoint(this.center)) <= this.radius;
  }
  /**
   * Clamps a point within the sphere. If the point is outside the sphere, it
   * will clamp it to the closest point on the edge of the sphere. Points
   * already inside the sphere will not be affected.
   *
   * @param {Vector3} point - The point to clamp.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} The clamped point.
   */
  clampPoint(point, target) {
    const deltaLengthSq = this.center.distanceToSquared(point);
    target.copy(point);
    if (deltaLengthSq > this.radius * this.radius) {
      target.sub(this.center).normalize();
      target.multiplyScalar(this.radius).add(this.center);
    }
    return target;
  }
  /**
   * Returns a bounding box that encloses this sphere.
   *
   * @param {Box3} target - The target box that is used to store the method's result.
   * @return {Box3} The bounding box that encloses this sphere.
   */
  getBoundingBox(target) {
    if (this.isEmpty()) {
      target.makeEmpty();
      return target;
    }
    target.set(this.center, this.center);
    target.expandByScalar(this.radius);
    return target;
  }
  /**
   * Transforms this sphere with the given 4x4 transformation matrix.
   *
   * @param {Matrix4} matrix - The transformation matrix.
   * @return {Sphere} A reference to this sphere.
   */
  applyMatrix4(matrix) {
    this.center.applyMatrix4(matrix);
    this.radius = this.radius * matrix.getMaxScaleOnAxis();
    return this;
  }
  /**
   * Translates the sphere's center by the given offset.
   *
   * @param {Vector3} offset - The offset.
   * @return {Sphere} A reference to this sphere.
   */
  translate(offset) {
    this.center.add(offset);
    return this;
  }
  /**
   * Expands the boundaries of this sphere to include the given point.
   *
   * @param {Vector3} point - The point to include.
   * @return {Sphere} A reference to this sphere.
   */
  expandByPoint(point) {
    if (this.isEmpty()) {
      this.center.copy(point);
      this.radius = 0;
      return this;
    }
    _v1$3.subVectors(point, this.center);
    const lengthSq = _v1$3.lengthSq();
    if (lengthSq > this.radius * this.radius) {
      const length = Math.sqrt(lengthSq);
      const delta = (length - this.radius) * 0.5;
      this.center.addScaledVector(_v1$3, delta / length);
      this.radius += delta;
    }
    return this;
  }
  /**
   * Expands this sphere to enclose both the original sphere and the given sphere.
   *
   * @param {Sphere} sphere - The sphere to include.
   * @return {Sphere} A reference to this sphere.
   */
  union(sphere) {
    if (sphere.isEmpty()) {
      return this;
    }
    if (this.isEmpty()) {
      this.copy(sphere);
      return this;
    }
    if (this.center.equals(sphere.center) === true) {
      this.radius = Math.max(this.radius, sphere.radius);
    } else {
      _v2$2.subVectors(sphere.center, this.center).setLength(sphere.radius);
      this.expandByPoint(_v1$3.copy(sphere.center).add(_v2$2));
      this.expandByPoint(_v1$3.copy(sphere.center).sub(_v2$2));
    }
    return this;
  }
  /**
   * Returns `true` if this sphere is equal with the given one.
   *
   * @param {Sphere} sphere - The sphere to test for equality.
   * @return {boolean} Whether this bounding sphere is equal with the given one.
   */
  equals(sphere) {
    return sphere.center.equals(this.center) && sphere.radius === this.radius;
  }
  /**
   * Returns a new sphere with copied values from this instance.
   *
   * @return {Sphere} A clone of this instance.
   */
  clone() {
    return new this.constructor().copy(this);
  }
  /**
   * Returns a serialized structure of the bounding sphere.
   *
   * @return {Object} Serialized structure with fields representing the object state.
   */
  toJSON() {
    return {
      radius: this.radius,
      center: this.center.toArray()
    };
  }
  /**
   * Sets this bounding sphere from the given serialized structure.
   *
   * @param {Object} json - The serialized json to set the sphere from.
   * @return {Sphere} A reference to this bounding sphere.
   */
  fromJSON(json) {
    this.radius = json.radius;
    this.center.fromArray(json.center);
    return this;
  }
};
var _id$1 = 0;
var _m1 = /* @__PURE__ */ new Matrix4();
var _obj = /* @__PURE__ */ new Object3D();
var _offset = /* @__PURE__ */ new Vector3();
var _box$2 = /* @__PURE__ */ new Box3();
var _boxMorphTargets = /* @__PURE__ */ new Box3();
var _vector$9 = /* @__PURE__ */ new Vector3();
var _min = /* @__PURE__ */ new Vector3();
var _max = /* @__PURE__ */ new Vector3();
var BufferGeometry = class _BufferGeometry extends EventDispatcher {
  /**
   * Constructs a new geometry.
   */
  constructor() {
    super();
    this.isBufferGeometry = true;
    Object.defineProperty(this, "id", { value: _id$1++ });
    this.uuid = generateUUID();
    this.name = "";
    this.type = "BufferGeometry";
    this.index = null;
    this.indirect = null;
    this.indirectOffset = 0;
    this.attributes = {};
    this.morphAttributes = {};
    this.morphTargetsRelative = false;
    this.groups = [];
    this.boundingBox = null;
    this.boundingSphere = null;
    this.drawRange = { start: 0, count: Infinity };
    this.userData = {};
    this._transformed = false;
  }
  /**
   * Returns the index of this geometry.
   *
   * @return {?BufferAttribute} The index. Returns `null` if no index is defined.
   */
  getIndex() {
    return this.index;
  }
  /**
   * Sets the given index to this geometry.
   *
   * @param {Array<number>|BufferAttribute} index - The index to set.
   * @return {BufferGeometry} A reference to this instance.
   */
  setIndex(index) {
    if (Array.isArray(index)) {
      this.index = new (arrayNeedsUint32(index) ? Uint32BufferAttribute : Uint16BufferAttribute)(index, 1);
    } else {
      this.index = index;
    }
    return this;
  }
  /**
   * Sets the given indirect attribute to this geometry.
   *
   * @param {BufferAttribute} indirect - The attribute holding indirect draw calls.
   * @param {number|Array<number>} [indirectOffset=0] - The offset, in bytes, into the indirect drawing buffer where the value data begins. If an array is provided, multiple indirect draw calls will be made for each offset.
   * @return {BufferGeometry} A reference to this instance.
   */
  setIndirect(indirect, indirectOffset = 0) {
    this.indirect = indirect;
    this.indirectOffset = indirectOffset;
    return this;
  }
  /**
   * Returns the indirect attribute of this geometry.
   *
   * @return {?BufferAttribute} The indirect attribute. Returns `null` if no indirect attribute is defined.
   */
  getIndirect() {
    return this.indirect;
  }
  /**
   * Returns the buffer attribute for the given name.
   *
   * @param {string} name - The attribute name.
   * @return {BufferAttribute|InterleavedBufferAttribute|undefined} The buffer attribute.
   * Returns `undefined` if no attribute has been found.
   */
  getAttribute(name) {
    return this.attributes[name];
  }
  /**
   * Sets the given attribute for the given name.
   *
   * @param {string} name - The attribute name.
   * @param {BufferAttribute|InterleavedBufferAttribute} attribute - The attribute to set.
   * @return {BufferGeometry} A reference to this instance.
   */
  setAttribute(name, attribute) {
    this.attributes[name] = attribute;
    return this;
  }
  /**
   * Deletes the attribute for the given name.
   *
   * @param {string} name - The attribute name to delete.
   * @return {BufferGeometry} A reference to this instance.
   */
  deleteAttribute(name) {
    delete this.attributes[name];
    return this;
  }
  /**
   * Returns `true` if this geometry has an attribute for the given name.
   *
   * @param {string} name - The attribute name.
   * @return {boolean} Whether this geometry has an attribute for the given name or not.
   */
  hasAttribute(name) {
    return this.attributes[name] !== void 0;
  }
  /**
   * Adds a group to this geometry.
   *
   * @param {number} start - The first element in this draw call. That is the first
   * vertex for non-indexed geometry, otherwise the offset (in indices) into the index buffer.
   * @param {number} count - Specifies how many vertices (or indices) are part of this group.
   * @param {number} [materialIndex=0] - The material array index to use.
   */
  addGroup(start, count, materialIndex = 0) {
    this.groups.push({
      start,
      count,
      materialIndex
    });
  }
  /**
   * Clears all groups.
   */
  clearGroups() {
    this.groups = [];
  }
  /**
   * Sets the draw range for this geometry.
   *
   * @param {number} start - The first vertex for non-indexed geometry, otherwise the offset (in indices) into the index buffer.
   * @param {number} count - For non-indexed BufferGeometry, `count` is the number of vertices to render.
   * For indexed BufferGeometry, `count` is the number of indices to render.
   */
  setDrawRange(start, count) {
    this.drawRange.start = start;
    this.drawRange.count = count;
  }
  /**
   * Applies the given 4x4 transformation matrix to the geometry.
   *
   * @param {Matrix4} matrix - The matrix to apply.
   * @return {BufferGeometry} A reference to this instance.
   */
  applyMatrix4(matrix) {
    const position = this.attributes.position;
    if (position !== void 0) {
      position.applyMatrix4(matrix);
      position.needsUpdate = true;
    }
    const normal = this.attributes.normal;
    if (normal !== void 0) {
      const normalMatrix = new Matrix3().getNormalMatrix(matrix);
      normal.applyNormalMatrix(normalMatrix);
      normal.needsUpdate = true;
    }
    const tangent = this.attributes.tangent;
    if (tangent !== void 0) {
      tangent.transformDirection(matrix);
      tangent.needsUpdate = true;
    }
    if (this.boundingBox !== null) {
      this.computeBoundingBox();
    }
    if (this.boundingSphere !== null) {
      this.computeBoundingSphere();
    }
    this._transformed = true;
    return this;
  }
  /**
   * Applies the rotation represented by the Quaternion to the geometry.
   *
   * @param {Quaternion} q - The Quaternion to apply.
   * @return {BufferGeometry} A reference to this instance.
   */
  applyQuaternion(q) {
    _m1.makeRotationFromQuaternion(q);
    this.applyMatrix4(_m1);
    return this;
  }
  /**
   * Rotates the geometry about the X axis. This is typically done as a one time
   * operation, and not during a loop. Use {@link Object3D#rotation} for typical
   * real-time mesh rotation.
   *
   * @param {number} angle - The angle in radians.
   * @return {BufferGeometry} A reference to this instance.
   */
  rotateX(angle) {
    _m1.makeRotationX(angle);
    this.applyMatrix4(_m1);
    return this;
  }
  /**
   * Rotates the geometry about the Y axis. This is typically done as a one time
   * operation, and not during a loop. Use {@link Object3D#rotation} for typical
   * real-time mesh rotation.
   *
   * @param {number} angle - The angle in radians.
   * @return {BufferGeometry} A reference to this instance.
   */
  rotateY(angle) {
    _m1.makeRotationY(angle);
    this.applyMatrix4(_m1);
    return this;
  }
  /**
   * Rotates the geometry about the Z axis. This is typically done as a one time
   * operation, and not during a loop. Use {@link Object3D#rotation} for typical
   * real-time mesh rotation.
   *
   * @param {number} angle - The angle in radians.
   * @return {BufferGeometry} A reference to this instance.
   */
  rotateZ(angle) {
    _m1.makeRotationZ(angle);
    this.applyMatrix4(_m1);
    return this;
  }
  /**
   * Translates the geometry. This is typically done as a one time
   * operation, and not during a loop. Use {@link Object3D#position} for typical
   * real-time mesh translation.
   *
   * @param {number} x - The x offset.
   * @param {number} y - The y offset.
   * @param {number} z - The z offset.
   * @return {BufferGeometry} A reference to this instance.
   */
  translate(x, y, z) {
    _m1.makeTranslation(x, y, z);
    this.applyMatrix4(_m1);
    return this;
  }
  /**
   * Scales the geometry. This is typically done as a one time
   * operation, and not during a loop. Use {@link Object3D#scale} for typical
   * real-time mesh scaling.
   *
   * @param {number} x - The x scale.
   * @param {number} y - The y scale.
   * @param {number} z - The z scale.
   * @return {BufferGeometry} A reference to this instance.
   */
  scale(x, y, z) {
    _m1.makeScale(x, y, z);
    this.applyMatrix4(_m1);
    return this;
  }
  /**
   * Rotates the geometry to face a point in 3D space. This is typically done as a one time
   * operation, and not during a loop. Use {@link Object3D#lookAt} for typical
   * real-time mesh rotation.
   *
   * @param {Vector3} vector - The target point.
   * @return {BufferGeometry} A reference to this instance.
   */
  lookAt(vector) {
    _obj.lookAt(vector);
    _obj.updateMatrix();
    this.applyMatrix4(_obj.matrix);
    return this;
  }
  /**
   * Center the geometry based on its bounding box.
   *
   * @return {BufferGeometry} A reference to this instance.
   */
  center() {
    this.computeBoundingBox();
    this.boundingBox.getCenter(_offset).negate();
    this.translate(_offset.x, _offset.y, _offset.z);
    return this;
  }
  /**
   * Defines a geometry by creating a `position` attribute based on the given array of points. The array
   * can hold 2D or 3D vectors. When using two-dimensional data, the `z` coordinate for all vertices is
   * set to `0`.
   *
   * If the method is used with an existing `position` attribute, the vertex data are overwritten with the
   * data from the array. The length of the array must match the vertex count.
   *
   * @param {Array<Vector2>|Array<Vector3>} points - The points.
   * @return {BufferGeometry} A reference to this instance.
   */
  setFromPoints(points) {
    const positionAttribute = this.getAttribute("position");
    if (positionAttribute === void 0) {
      const position = [];
      for (let i = 0, l = points.length; i < l; i++) {
        const point = points[i];
        position.push(point.x, point.y, point.z || 0);
      }
      this.setAttribute("position", new Float32BufferAttribute(position, 3));
    } else {
      const l = Math.min(points.length, positionAttribute.count);
      for (let i = 0; i < l; i++) {
        const point = points[i];
        positionAttribute.setXYZ(i, point.x, point.y, point.z || 0);
      }
      if (points.length > positionAttribute.count) {
        warn("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry.");
      }
      positionAttribute.needsUpdate = true;
    }
    return this;
  }
  /**
   * Computes the bounding box of the geometry, and updates the `boundingBox` member.
   * The bounding box is not computed by the engine; it must be computed by your app.
   * You may need to recompute the bounding box if the geometry vertices are modified.
   */
  computeBoundingBox() {
    if (this.boundingBox === null) {
      this.boundingBox = new Box3();
    }
    const position = this.attributes.position;
    const morphAttributesPosition = this.morphAttributes.position;
    if (position && position.isGLBufferAttribute) {
      error("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.", this);
      this.boundingBox.set(
        new Vector3(-Infinity, -Infinity, -Infinity),
        new Vector3(Infinity, Infinity, Infinity)
      );
      return;
    }
    if (position !== void 0) {
      this.boundingBox.setFromBufferAttribute(position);
      if (morphAttributesPosition) {
        for (let i = 0, il = morphAttributesPosition.length; i < il; i++) {
          const morphAttribute = morphAttributesPosition[i];
          _box$2.setFromBufferAttribute(morphAttribute);
          if (this.morphTargetsRelative) {
            _min.addVectors(this.boundingBox.min, _box$2.min);
            _max.addVectors(this.boundingBox.max, _box$2.max);
            this.boundingBox.expandByPoint(_min);
            this.boundingBox.expandByPoint(_max);
          } else {
            this.boundingBox.expandByPoint(_box$2.min);
            this.boundingBox.expandByPoint(_box$2.max);
          }
        }
      }
    } else {
      this.boundingBox.makeEmpty();
    }
    if (isNaN(this.boundingBox.min.x) || isNaN(this.boundingBox.min.y) || isNaN(this.boundingBox.min.z)) {
      error('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.', this);
    }
  }
  /**
   * Computes the bounding sphere of the geometry, and updates the `boundingSphere` member.
   * The engine automatically computes the bounding sphere when it is needed, e.g., for ray casting or view frustum culling.
   * You may need to recompute the bounding sphere if the geometry vertices are modified.
   */
  computeBoundingSphere() {
    if (this.boundingSphere === null) {
      this.boundingSphere = new Sphere();
    }
    const position = this.attributes.position;
    const morphAttributesPosition = this.morphAttributes.position;
    if (position && position.isGLBufferAttribute) {
      error("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.", this);
      this.boundingSphere.set(new Vector3(), Infinity);
      return;
    }
    if (position) {
      const center = this.boundingSphere.center;
      _box$2.setFromBufferAttribute(position);
      if (morphAttributesPosition) {
        for (let i = 0, il = morphAttributesPosition.length; i < il; i++) {
          const morphAttribute = morphAttributesPosition[i];
          _boxMorphTargets.setFromBufferAttribute(morphAttribute);
          if (this.morphTargetsRelative) {
            _min.addVectors(_box$2.min, _boxMorphTargets.min);
            _max.addVectors(_box$2.max, _boxMorphTargets.max);
            _box$2.expandByPoint(_min);
            _box$2.expandByPoint(_max);
          } else {
            _box$2.expandByPoint(_boxMorphTargets.min);
            _box$2.expandByPoint(_boxMorphTargets.max);
          }
        }
      }
      _box$2.getCenter(center);
      let maxRadiusSq = 0;
      for (let i = 0, il = position.count; i < il; i++) {
        _vector$9.fromBufferAttribute(position, i);
        maxRadiusSq = Math.max(maxRadiusSq, center.distanceToSquared(_vector$9));
      }
      if (morphAttributesPosition) {
        for (let i = 0, il = morphAttributesPosition.length; i < il; i++) {
          const morphAttribute = morphAttributesPosition[i];
          const morphTargetsRelative = this.morphTargetsRelative;
          for (let j = 0, jl = morphAttribute.count; j < jl; j++) {
            _vector$9.fromBufferAttribute(morphAttribute, j);
            if (morphTargetsRelative) {
              _offset.fromBufferAttribute(position, j);
              _vector$9.add(_offset);
            }
            maxRadiusSq = Math.max(maxRadiusSq, center.distanceToSquared(_vector$9));
          }
        }
      }
      this.boundingSphere.radius = Math.sqrt(maxRadiusSq);
      if (isNaN(this.boundingSphere.radius)) {
        error('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.', this);
      }
    }
  }
  /**
   * Calculates and adds a tangent attribute to this geometry.
   *
   * The computation is only supported for indexed geometries and if position, normal, and uv attributes
   * are defined. When using a tangent space normal map, prefer the MikkTSpace algorithm provided by
   * {@link module:BufferGeometryUtils~computeMikkTSpaceTangents | BufferGeometryUtils.computeMikkTSpaceTangents()} instead.
   */
  computeTangents() {
    const index = this.index;
    const attributes = this.attributes;
    if (index === null || attributes.position === void 0 || attributes.normal === void 0 || attributes.uv === void 0) {
      error("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");
      return;
    }
    const positionAttribute = attributes.position;
    const normalAttribute = attributes.normal;
    const uvAttribute = attributes.uv;
    let tangentAttribute = this.getAttribute("tangent");
    if (tangentAttribute === void 0 || tangentAttribute.count !== positionAttribute.count) {
      tangentAttribute = new BufferAttribute(new Float32Array(4 * positionAttribute.count), 4);
      this.setAttribute("tangent", tangentAttribute);
    }
    const tan1 = [], tan2 = [];
    const used = new Uint8Array(positionAttribute.count);
    for (let i = 0; i < positionAttribute.count; i++) {
      tan1[i] = new Vector3();
      tan2[i] = new Vector3();
    }
    const vA = new Vector3(), vB = new Vector3(), vC = new Vector3(), uvA = new Vector2(), uvB = new Vector2(), uvC = new Vector2(), sdir = new Vector3(), tdir = new Vector3();
    function handleTriangle(a, b, c) {
      used[a] = used[b] = used[c] = 1;
      vA.fromBufferAttribute(positionAttribute, a);
      vB.fromBufferAttribute(positionAttribute, b);
      vC.fromBufferAttribute(positionAttribute, c);
      uvA.fromBufferAttribute(uvAttribute, a);
      uvB.fromBufferAttribute(uvAttribute, b);
      uvC.fromBufferAttribute(uvAttribute, c);
      vB.sub(vA);
      vC.sub(vA);
      uvB.sub(uvA);
      uvC.sub(uvA);
      const r = 1 / (uvB.x * uvC.y - uvC.x * uvB.y);
      if (!isFinite(r)) return;
      sdir.copy(vB).multiplyScalar(uvC.y).addScaledVector(vC, -uvB.y).multiplyScalar(r);
      tdir.copy(vC).multiplyScalar(uvB.x).addScaledVector(vB, -uvC.x).multiplyScalar(r);
      tan1[a].add(sdir);
      tan1[b].add(sdir);
      tan1[c].add(sdir);
      tan2[a].add(tdir);
      tan2[b].add(tdir);
      tan2[c].add(tdir);
    }
    let groups = this.groups;
    if (groups.length === 0) {
      groups = [{
        start: 0,
        count: index.count
      }];
    }
    for (let i = 0, il = groups.length; i < il; ++i) {
      const group = groups[i];
      const start = group.start;
      const count = group.count;
      for (let j = start, jl = Math.min(index.count, start + count); j < jl; j += 3) {
        handleTriangle(
          index.getX(j + 0),
          index.getX(j + 1),
          index.getX(j + 2)
        );
      }
    }
    const tmp = new Vector3(), tmp2 = new Vector3();
    const n = new Vector3(), n2 = new Vector3();
    function handleVertex(v) {
      n.fromBufferAttribute(normalAttribute, v);
      n2.copy(n);
      const t = tan1[v];
      tmp.copy(t);
      tmp.sub(n.multiplyScalar(n.dot(t))).normalize();
      if (tmp.lengthSq() === 0) {
        if (Math.abs(n2.x) < 0.9) {
          tmp.set(1, 0, 0);
        } else {
          tmp.set(0, 1, 0);
        }
        tmp.crossVectors(n2, tmp).normalize();
      }
      tmp2.crossVectors(n2, t);
      const test = tmp2.dot(tan2[v]);
      const w = test < 0 ? -1 : 1;
      tangentAttribute.setXYZW(v, tmp.x, tmp.y, tmp.z, w);
    }
    for (let i = 0, il = positionAttribute.count; i < il; ++i) {
      if (used[i]) handleVertex(i);
    }
    this._transformed = true;
  }
  /**
   * Computes vertex normals for the given vertex data. For indexed geometries, the method sets
   * each vertex normal to be the average of the face normals of the faces that share that vertex.
   * For non-indexed geometries, vertices are not shared, and the method sets each vertex normal
   * to be the same as the face normal.
   */
  computeVertexNormals() {
    const index = this.index;
    const positionAttribute = this.getAttribute("position");
    if (positionAttribute !== void 0) {
      let normalAttribute = this.getAttribute("normal");
      if (normalAttribute === void 0 || normalAttribute.count !== positionAttribute.count) {
        normalAttribute = new BufferAttribute(new Float32Array(positionAttribute.count * 3), 3);
        this.setAttribute("normal", normalAttribute);
      } else {
        for (let i = 0, il = normalAttribute.count; i < il; i++) {
          normalAttribute.setXYZ(i, 0, 0, 0);
        }
      }
      const pA = new Vector3(), pB = new Vector3(), pC = new Vector3();
      const nA = new Vector3(), nB = new Vector3(), nC = new Vector3();
      const cb = new Vector3(), ab = new Vector3();
      if (index) {
        for (let i = 0, il = index.count; i < il; i += 3) {
          const vA = index.getX(i + 0);
          const vB = index.getX(i + 1);
          const vC = index.getX(i + 2);
          pA.fromBufferAttribute(positionAttribute, vA);
          pB.fromBufferAttribute(positionAttribute, vB);
          pC.fromBufferAttribute(positionAttribute, vC);
          cb.subVectors(pC, pB);
          ab.subVectors(pA, pB);
          cb.cross(ab);
          nA.fromBufferAttribute(normalAttribute, vA);
          nB.fromBufferAttribute(normalAttribute, vB);
          nC.fromBufferAttribute(normalAttribute, vC);
          nA.add(cb);
          nB.add(cb);
          nC.add(cb);
          normalAttribute.setXYZ(vA, nA.x, nA.y, nA.z);
          normalAttribute.setXYZ(vB, nB.x, nB.y, nB.z);
          normalAttribute.setXYZ(vC, nC.x, nC.y, nC.z);
        }
      } else {
        for (let i = 0, il = positionAttribute.count; i < il; i += 3) {
          pA.fromBufferAttribute(positionAttribute, i + 0);
          pB.fromBufferAttribute(positionAttribute, i + 1);
          pC.fromBufferAttribute(positionAttribute, i + 2);
          cb.subVectors(pC, pB);
          ab.subVectors(pA, pB);
          cb.cross(ab);
          normalAttribute.setXYZ(i + 0, cb.x, cb.y, cb.z);
          normalAttribute.setXYZ(i + 1, cb.x, cb.y, cb.z);
          normalAttribute.setXYZ(i + 2, cb.x, cb.y, cb.z);
        }
      }
      this.normalizeNormals();
      normalAttribute.needsUpdate = true;
    }
  }
  /**
   * Ensures every normal vector in a geometry will have a magnitude of `1`. This will
   * correct lighting on the geometry surfaces.
   */
  normalizeNormals() {
    const normals = this.attributes.normal;
    for (let i = 0, il = normals.count; i < il; i++) {
      _vector$9.fromBufferAttribute(normals, i);
      _vector$9.normalize();
      normals.setXYZ(i, _vector$9.x, _vector$9.y, _vector$9.z);
    }
  }
  /**
   * Return a new non-index version of this indexed geometry. If the geometry
   * is already non-indexed, the method is a NOOP and returns this instance.
   *
   * @return {BufferGeometry} The non-indexed version of this indexed geometry.
   */
  toNonIndexed() {
    function convertBufferAttribute(attribute, indices2) {
      const array = attribute.array;
      const itemSize = attribute.itemSize;
      const normalized = attribute.normalized;
      const array2 = new array.constructor(indices2.length * itemSize);
      let index = 0, index2 = 0;
      for (let i = 0, l = indices2.length; i < l; i++) {
        if (attribute.isInterleavedBufferAttribute) {
          index = indices2[i] * attribute.data.stride + attribute.offset;
        } else {
          index = indices2[i] * itemSize;
        }
        for (let j = 0; j < itemSize; j++) {
          array2[index2++] = array[index++];
        }
      }
      return new BufferAttribute(array2, itemSize, normalized);
    }
    if (this.index === null) {
      warn("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed.");
      return this;
    }
    const geometry2 = new _BufferGeometry();
    const indices = this.index.array;
    const attributes = this.attributes;
    for (const name in attributes) {
      const attribute = attributes[name];
      const newAttribute = convertBufferAttribute(attribute, indices);
      geometry2.setAttribute(name, newAttribute);
    }
    const morphAttributes = this.morphAttributes;
    for (const name in morphAttributes) {
      const morphArray = [];
      const morphAttribute = morphAttributes[name];
      for (let i = 0, il = morphAttribute.length; i < il; i++) {
        const attribute = morphAttribute[i];
        const newAttribute = convertBufferAttribute(attribute, indices);
        morphArray.push(newAttribute);
      }
      geometry2.morphAttributes[name] = morphArray;
    }
    geometry2.morphTargetsRelative = this.morphTargetsRelative;
    const groups = this.groups;
    for (let i = 0, l = groups.length; i < l; i++) {
      const group = groups[i];
      geometry2.addGroup(group.start, group.count, group.materialIndex);
    }
    return geometry2;
  }
  /**
   * Serializes the geometry into JSON.
   *
   * @return {Object} A JSON object representing the serialized geometry.
   */
  toJSON() {
    const data = {
      metadata: {
        version: 4.7,
        type: "BufferGeometry",
        generator: "BufferGeometry.toJSON"
      }
    };
    data.uuid = this.uuid;
    data.type = this.parameters !== void 0 && this._transformed === true ? "BufferGeometry" : this.type;
    data.name = this.name;
    if (Object.keys(this.userData).length > 0) data.userData = this.userData;
    if (this.parameters !== void 0 && this._transformed !== true) {
      const parameters = this.parameters;
      for (const key in parameters) {
        if (parameters[key] !== void 0) data[key] = parameters[key];
      }
      return data;
    }
    data.data = { attributes: {} };
    const index = this.index;
    if (index !== null) {
      data.data.index = {
        type: index.array.constructor.name,
        array: Array.prototype.slice.call(index.array)
      };
    }
    const attributes = this.attributes;
    for (const key in attributes) {
      const attribute = attributes[key];
      data.data.attributes[key] = attribute.toJSON(data.data);
    }
    const morphAttributes = {};
    let hasMorphAttributes = false;
    for (const key in this.morphAttributes) {
      const attributeArray = this.morphAttributes[key];
      const array = [];
      for (let i = 0, il = attributeArray.length; i < il; i++) {
        const attribute = attributeArray[i];
        array.push(attribute.toJSON(data.data));
      }
      if (array.length > 0) {
        morphAttributes[key] = array;
        hasMorphAttributes = true;
      }
    }
    if (hasMorphAttributes) {
      data.data.morphAttributes = morphAttributes;
      data.data.morphTargetsRelative = this.morphTargetsRelative;
    }
    const groups = this.groups;
    if (groups.length > 0) {
      data.data.groups = JSON.parse(JSON.stringify(groups));
    }
    const boundingSphere = this.boundingSphere;
    if (boundingSphere !== null) {
      data.data.boundingSphere = boundingSphere.toJSON();
    }
    return data;
  }
  /**
   * Returns a new geometry with copied values from this instance.
   *
   * @return {BufferGeometry} A clone of this instance.
   */
  clone() {
    return new this.constructor().copy(this);
  }
  /**
   * Copies the values of the given geometry to this instance.
   *
   * @param {BufferGeometry} source - The geometry to copy.
   * @return {BufferGeometry} A reference to this instance.
   */
  copy(source) {
    this.index = null;
    this.attributes = {};
    this.morphAttributes = {};
    this.groups = [];
    this.boundingBox = null;
    this.boundingSphere = null;
    const data = {};
    this.name = source.name;
    const index = source.index;
    if (index !== null) {
      this.setIndex(index.clone());
    }
    const attributes = source.attributes;
    for (const name in attributes) {
      const attribute = attributes[name];
      this.setAttribute(name, attribute.clone(data));
    }
    const morphAttributes = source.morphAttributes;
    for (const name in morphAttributes) {
      const array = [];
      const morphAttribute = morphAttributes[name];
      for (let i = 0, l = morphAttribute.length; i < l; i++) {
        array.push(morphAttribute[i].clone(data));
      }
      this.morphAttributes[name] = array;
    }
    this.morphTargetsRelative = source.morphTargetsRelative;
    const groups = source.groups;
    for (let i = 0, l = groups.length; i < l; i++) {
      const group = groups[i];
      this.addGroup(group.start, group.count, group.materialIndex);
    }
    const boundingBox = source.boundingBox;
    if (boundingBox !== null) {
      this.boundingBox = boundingBox.clone();
    }
    const boundingSphere = source.boundingSphere;
    if (boundingSphere !== null) {
      this.boundingSphere = boundingSphere.clone();
    }
    this.drawRange.start = source.drawRange.start;
    this.drawRange.count = source.drawRange.count;
    this.userData = source.userData;
    this._transformed = source._transformed;
    return this;
  }
  /**
   * Frees the GPU-related resources allocated by this instance. Call this
   * method whenever this instance is no longer used in your app.
   *
   * @fires BufferGeometry#dispose
   */
  dispose() {
    this.dispatchEvent({ type: "dispose" });
  }
};
var _vector1 = /* @__PURE__ */ new Vector3();
var _vector2 = /* @__PURE__ */ new Vector3();
var _normalMatrix = /* @__PURE__ */ new Matrix3();
var Plane = class {
  /**
   * Constructs a new plane.
   *
   * @param {Vector3} [normal=(1,0,0)] - A unit length vector defining the normal of the plane.
   * @param {number} [constant=0] - The signed distance from the plane to the origin.
   */
  constructor(normal = new Vector3(1, 0, 0), constant = 0) {
    this.isPlane = true;
    this.normal = normal;
    this.constant = constant;
  }
  /**
   * Sets the plane components by copying the given values.
   *
   * @param {Vector3} normal - The normal.
   * @param {number} constant - The constant.
   * @return {Plane} A reference to this plane.
   */
  set(normal, constant) {
    this.normal.copy(normal);
    this.constant = constant;
    return this;
  }
  /**
   * Sets the plane components by defining `x`, `y`, `z` as the
   * plane normal and `w` as the constant.
   *
   * @param {number} x - The value for the normal's x component.
   * @param {number} y - The value for the normal's y component.
   * @param {number} z - The value for the normal's z component.
   * @param {number} w - The constant value.
   * @return {Plane} A reference to this plane.
   */
  setComponents(x, y, z, w) {
    this.normal.set(x, y, z);
    this.constant = w;
    return this;
  }
  /**
   * Sets the plane from the given normal and coplanar point (that is a point
   * that lies onto the plane).
   *
   * @param {Vector3} normal - The normal.
   * @param {Vector3} point - A coplanar point.
   * @return {Plane} A reference to this plane.
   */
  setFromNormalAndCoplanarPoint(normal, point) {
    this.normal.copy(normal);
    this.constant = -point.dot(this.normal);
    return this;
  }
  /**
   * Sets the plane from three coplanar points. The winding order is
   * assumed to be counter-clockwise, and determines the direction of
   * the plane normal.
   *
   * @param {Vector3} a - The first coplanar point.
   * @param {Vector3} b - The second coplanar point.
   * @param {Vector3} c - The third coplanar point.
   * @return {Plane} A reference to this plane.
   */
  setFromCoplanarPoints(a, b, c) {
    const normal = _vector1.subVectors(c, b).cross(_vector2.subVectors(a, b)).normalize();
    this.setFromNormalAndCoplanarPoint(normal, a);
    return this;
  }
  /**
   * Copies the values of the given plane to this instance.
   *
   * @param {Plane} plane - The plane to copy.
   * @return {Plane} A reference to this plane.
   */
  copy(plane) {
    this.normal.copy(plane.normal);
    this.constant = plane.constant;
    return this;
  }
  /**
   * Normalizes the plane normal and adjusts the constant accordingly.
   *
   * @return {Plane} A reference to this plane.
   */
  normalize() {
    const inverseNormalLength = 1 / this.normal.length();
    this.normal.multiplyScalar(inverseNormalLength);
    this.constant *= inverseNormalLength;
    return this;
  }
  /**
   * Negates both the plane normal and the constant.
   *
   * @return {Plane} A reference to this plane.
   */
  negate() {
    this.constant *= -1;
    this.normal.negate();
    return this;
  }
  /**
   * Returns the signed distance from the given point to this plane. The distance is
   * positive if the point lies on the side of the plane the normal points to.
   *
   * @param {Vector3} point - The point to compute the distance for.
   * @return {number} The signed distance.
   */
  distanceToPoint(point) {
    return this.normal.dot(point) + this.constant;
  }
  /**
   * Returns the signed distance from the given sphere to this plane.
   *
   * @param {Sphere} sphere - The sphere to compute the distance for.
   * @return {number} The signed distance.
   */
  distanceToSphere(sphere) {
    return this.distanceToPoint(sphere.center) - sphere.radius;
  }
  /**
   * Projects a the given point onto the plane.
   *
   * @param {Vector3} point - The point to project.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} The projected point on the plane.
   */
  projectPoint(point, target) {
    return target.copy(point).addScaledVector(this.normal, -this.distanceToPoint(point));
  }
  /**
   * Returns the intersection point of the passed line and the plane. Returns
   * `null` if the line does not intersect. Returns the line's starting point if
   * the line is coplanar with the plane.
   *
   * @param {Line3} line - The line to compute the intersection for.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @param {boolean} [clampToLine=true] - Whether to clamp the intersection to the line segment.
   * @return {?Vector3} The intersection point. Returns `null` if no intersection is detected.
   */
  intersectLine(line, target, clampToLine = true) {
    const direction = line.delta(_vector1);
    const denominator = this.normal.dot(direction);
    if (denominator === 0) {
      if (this.distanceToPoint(line.start) === 0) {
        return target.copy(line.start);
      }
      return null;
    }
    const t = -(line.start.dot(this.normal) + this.constant) / denominator;
    if (clampToLine === true && (t < 0 || t > 1)) {
      return null;
    }
    return target.copy(line.start).addScaledVector(direction, t);
  }
  /**
   * Returns `true` if the given line segment intersects with (passes through) the plane.
   *
   * @param {Line3} line - The line to test.
   * @return {boolean} Whether the given line segment intersects with the plane or not.
   */
  intersectsLine(line) {
    const startSign = this.distanceToPoint(line.start);
    const endSign = this.distanceToPoint(line.end);
    return startSign < 0 && endSign > 0 || endSign < 0 && startSign > 0;
  }
  /**
   * Returns `true` if the given bounding box intersects with the plane.
   *
   * @param {Box3} box - The bounding box to test.
   * @return {boolean} Whether the given bounding box intersects with the plane or not.
   */
  intersectsBox(box2) {
    return box2.intersectsPlane(this);
  }
  /**
   * Returns `true` if the given bounding sphere intersects with the plane.
   *
   * @param {Sphere} sphere - The bounding sphere to test.
   * @return {boolean} Whether the given bounding sphere intersects with the plane or not.
   */
  intersectsSphere(sphere) {
    return sphere.intersectsPlane(this);
  }
  /**
   * Returns a coplanar vector to the plane, by calculating the
   * projection of the normal at the origin onto the plane.
   *
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} The coplanar point.
   */
  coplanarPoint(target) {
    return target.copy(this.normal).multiplyScalar(-this.constant);
  }
  /**
   * Apply a 4x4 matrix to the plane. The matrix must be an affine, homogeneous transform.
   *
   * The optional normal matrix can be pre-computed like so:
   * ```js
   * const optionalNormalMatrix = new THREE.Matrix3().getNormalMatrix( matrix );
   * ```
   *
   * @param {Matrix4} matrix - The transformation matrix.
   * @param {Matrix3} [optionalNormalMatrix] - A pre-computed normal matrix.
   * @return {Plane} A reference to this plane.
   */
  applyMatrix4(matrix, optionalNormalMatrix) {
    const normalMatrix = optionalNormalMatrix || _normalMatrix.getNormalMatrix(matrix);
    const referencePoint = this.coplanarPoint(_vector1).applyMatrix4(matrix);
    const normal = this.normal.applyMatrix3(normalMatrix).normalize();
    this.constant = -referencePoint.dot(normal);
    return this;
  }
  /**
   * Translates the plane by the distance defined by the given offset vector.
   * Note that this only affects the plane constant and will not affect the normal vector.
   *
   * @param {Vector3} offset - The offset vector.
   * @return {Plane} A reference to this plane.
   */
  translate(offset) {
    this.constant -= offset.dot(this.normal);
    return this;
  }
  /**
   * Returns `true` if this plane is equal with the given one.
   *
   * @param {Plane} plane - The plane to test for equality.
   * @return {boolean} Whether this plane is equal with the given one.
   */
  equals(plane) {
    return plane.normal.equals(this.normal) && plane.constant === this.constant;
  }
  /**
   * Returns a new plane with copied values from this instance.
   *
   * @return {Plane} A clone of this instance.
   */
  clone() {
    return new this.constructor().copy(this);
  }
  /**
   * Returns a serialized structure of the plane.
   *
   * @return {Object} Serialized structure with fields representing the object state.
   */
  toJSON() {
    return {
      normal: this.normal.toArray(),
      constant: this.constant
    };
  }
  /**
   * Sets the plane properties from the given JSON.
   *
   * @param {Object} json - The serialized json to set the plane from.
   * @return {Plane} A reference to this plane.
   */
  fromJSON(json) {
    this.normal.fromArray(json.normal);
    this.constant = json.constant;
    return this;
  }
};
var _materialId = 0;
var Material = class extends EventDispatcher {
  /**
   * Constructs a new material.
   */
  constructor() {
    super();
    this.isMaterial = true;
    Object.defineProperty(this, "id", { value: _materialId++ });
    this.uuid = generateUUID();
    this.name = "";
    this.type = "Material";
    this.blending = NormalBlending;
    this.side = FrontSide;
    this.vertexColors = false;
    this.opacity = 1;
    this.transparent = false;
    this.alphaHash = false;
    this.blendSrc = SrcAlphaFactor;
    this.blendDst = OneMinusSrcAlphaFactor;
    this.blendEquation = AddEquation;
    this.blendSrcAlpha = null;
    this.blendDstAlpha = null;
    this.blendEquationAlpha = null;
    this.blendColor = new Color(0, 0, 0);
    this.blendAlpha = 0;
    this.depthFunc = LessEqualDepth;
    this.depthTest = true;
    this.depthWrite = true;
    this.stencilWriteMask = 255;
    this.stencilFunc = AlwaysStencilFunc;
    this.stencilRef = 0;
    this.stencilFuncMask = 255;
    this.stencilFail = KeepStencilOp;
    this.stencilZFail = KeepStencilOp;
    this.stencilZPass = KeepStencilOp;
    this.stencilWrite = false;
    this.clippingPlanes = null;
    this.clipIntersection = false;
    this.clipShadows = false;
    this.shadowSide = null;
    this.colorWrite = true;
    this.precision = null;
    this.polygonOffset = false;
    this.polygonOffsetFactor = 0;
    this.polygonOffsetUnits = 0;
    this.dithering = false;
    this.alphaToCoverage = false;
    this.premultipliedAlpha = false;
    this.forceSinglePass = false;
    this.allowOverride = true;
    this.visible = true;
    this.toneMapped = true;
    this.userData = {};
    this.version = 0;
    this._alphaTest = 0;
  }
  /**
   * Sets the alpha value to be used when running an alpha test. The material
   * will not be rendered if the opacity is lower than this value.
   *
   * @type {number}
   * @default 0
   */
  get alphaTest() {
    return this._alphaTest;
  }
  set alphaTest(value) {
    if (this._alphaTest > 0 !== value > 0) {
      this.version++;
    }
    this._alphaTest = value;
  }
  /**
   * An optional callback that is executed immediately before the material is used to render a 3D object.
   *
   * This method can only be used when rendering with {@link WebGLRenderer}.
   *
   * @param {WebGLRenderer} renderer - The renderer.
   * @param {Scene} scene - The scene.
   * @param {Camera} camera - The camera that is used to render the scene.
   * @param {BufferGeometry} geometry - The 3D object's geometry.
   * @param {Object3D} object - The 3D object.
   * @param {Object} group - The geometry group data.
   */
  onBeforeRender() {
  }
  /**
   * An optional callback that is executed immediately before the shader
   * program is compiled. This function is called with the shader source code
   * as a parameter. Useful for the modification of built-in materials.
   *
   * This method can only be used when rendering with {@link WebGLRenderer}. The
   * recommended approach when customizing materials is to use `WebGPURenderer` with the new
   * Node Material system and [TSL](https://github.com/mrdoob/three.js/wiki/Three.js-Shading-Language).
   *
   * @param {{vertexShader:string,fragmentShader:string,uniforms:Object}} shaderobject - The object holds the uniforms and the vertex and fragment shader source.
   * @param {WebGLRenderer} renderer - A reference to the renderer.
   */
  onBeforeCompile() {
  }
  /**
   * In case {@link Material#onBeforeCompile} is used, this callback can be used to identify
   * values of settings used in `onBeforeCompile()`, so three.js can reuse a cached
   * shader or recompile the shader for this material as needed.
   *
   * This method can only be used when rendering with {@link WebGLRenderer}.
   *
   * @return {string} The custom program cache key.
   */
  customProgramCacheKey() {
    return this.onBeforeCompile.toString();
  }
  /**
   * This method can be used to set default values from parameter objects.
   * It is a generic implementation so it can be used with different types
   * of materials.
   *
   * @param {Object} [values] - The material values to set.
   */
  setValues(values) {
    if (values === void 0) return;
    for (const key in values) {
      const newValue = values[key];
      if (newValue === void 0) {
        warn(`Material: parameter '${key}' has value of undefined.`);
        continue;
      }
      const currentValue = this[key];
      if (currentValue === void 0) {
        warn(`Material: '${key}' is not a property of THREE.${this.type}.`);
        continue;
      }
      if (currentValue && currentValue.isColor) {
        currentValue.set(newValue);
      } else if (currentValue && currentValue.isVector2 && (newValue && newValue.isVector2) || currentValue && currentValue.isEuler && (newValue && newValue.isEuler) || currentValue && currentValue.isVector3 && (newValue && newValue.isVector3)) {
        currentValue.copy(newValue);
      } else {
        this[key] = newValue;
      }
    }
  }
  /**
   * Serializes the material into JSON.
   *
   * @param {?(Object|string)} meta - An optional value holding meta information about the serialization.
   * @return {Object} A JSON object representing the serialized material.
   * @see {@link ObjectLoader#parse}
   */
  toJSON(meta) {
    const isRootObject = meta === void 0 || typeof meta === "string";
    if (isRootObject) {
      meta = {
        textures: {},
        images: {}
      };
    }
    const data = {
      metadata: {
        version: 4.7,
        type: "Material",
        generator: "Material.toJSON"
      }
    };
    data.uuid = this.uuid;
    data.type = this.type;
    data.blending = this.blending;
    data.side = this.side;
    data.shadowSide = this.shadowSide;
    data.vertexColors = this.vertexColors;
    data.opacity = this.opacity;
    data.transparent = this.transparent;
    data.blendSrc = this.blendSrc;
    data.blendDst = this.blendDst;
    data.blendEquation = this.blendEquation;
    data.blendSrcAlpha = this.blendSrcAlpha;
    data.blendDstAlpha = this.blendDstAlpha;
    data.blendEquationAlpha = this.blendEquationAlpha;
    data.blendColor = this.blendColor.getHex();
    data.blendAlpha = this.blendAlpha;
    data.depthFunc = this.depthFunc;
    data.depthTest = this.depthTest;
    data.depthWrite = this.depthWrite;
    data.colorWrite = this.colorWrite;
    data.clipIntersection = this.clipIntersection;
    data.clipShadows = this.clipShadows;
    data.stencilWriteMask = this.stencilWriteMask;
    data.stencilFunc = this.stencilFunc;
    data.stencilRef = this.stencilRef;
    data.stencilFuncMask = this.stencilFuncMask;
    data.stencilFail = this.stencilFail;
    data.stencilZFail = this.stencilZFail;
    data.stencilZPass = this.stencilZPass;
    data.stencilWrite = this.stencilWrite;
    data.polygonOffset = this.polygonOffset;
    data.polygonOffsetFactor = this.polygonOffsetFactor;
    data.polygonOffsetUnits = this.polygonOffsetUnits;
    data.dithering = this.dithering;
    data.alphaTest = this.alphaTest;
    data.alphaHash = this.alphaHash;
    data.alphaToCoverage = this.alphaToCoverage;
    data.premultipliedAlpha = this.premultipliedAlpha;
    data.forceSinglePass = this.forceSinglePass;
    data.allowOverride = this.allowOverride;
    data.visible = this.visible;
    data.toneMapped = this.toneMapped;
    data.name = this.name;
    if (this.color && this.color.isColor) data.color = this.color.getHex();
    if (this.roughness !== void 0) data.roughness = this.roughness;
    if (this.metalness !== void 0) data.metalness = this.metalness;
    if (this.sheen !== void 0) data.sheen = this.sheen;
    if (this.sheenColor && this.sheenColor.isColor) data.sheenColor = this.sheenColor.getHex();
    if (this.sheenRoughness !== void 0) data.sheenRoughness = this.sheenRoughness;
    if (this.emissive && this.emissive.isColor) data.emissive = this.emissive.getHex();
    if (this.emissiveIntensity !== void 0) data.emissiveIntensity = this.emissiveIntensity;
    if (this.specular && this.specular.isColor) data.specular = this.specular.getHex();
    if (this.specularIntensity !== void 0) data.specularIntensity = this.specularIntensity;
    if (this.specularColor && this.specularColor.isColor) data.specularColor = this.specularColor.getHex();
    if (this.shininess !== void 0) data.shininess = this.shininess;
    if (this.clearcoat !== void 0) data.clearcoat = this.clearcoat;
    if (this.clearcoatRoughness !== void 0) data.clearcoatRoughness = this.clearcoatRoughness;
    if (this.diffuseRoughness !== void 0) data.diffuseRoughness = this.diffuseRoughness;
    if (this.diffuseRoughnessMap && this.diffuseRoughnessMap.isTexture) {
      data.diffuseRoughnessMap = this.diffuseRoughnessMap.toJSON(meta).uuid;
    }
    if (this.clearcoatMap && this.clearcoatMap.isTexture) {
      data.clearcoatMap = this.clearcoatMap.toJSON(meta).uuid;
    }
    if (this.clearcoatRoughnessMap && this.clearcoatRoughnessMap.isTexture) {
      data.clearcoatRoughnessMap = this.clearcoatRoughnessMap.toJSON(meta).uuid;
    }
    if (this.clearcoatNormalMap && this.clearcoatNormalMap.isTexture) {
      data.clearcoatNormalMap = this.clearcoatNormalMap.toJSON(meta).uuid;
      data.clearcoatNormalScale = this.clearcoatNormalScale.toArray();
    }
    if (this.sheenColorMap && this.sheenColorMap.isTexture) {
      data.sheenColorMap = this.sheenColorMap.toJSON(meta).uuid;
    }
    if (this.sheenRoughnessMap && this.sheenRoughnessMap.isTexture) {
      data.sheenRoughnessMap = this.sheenRoughnessMap.toJSON(meta).uuid;
    }
    if (this.dispersion !== void 0) data.dispersion = this.dispersion;
    if (this.retroreflectivity !== void 0) data.retroreflectivity = this.retroreflectivity;
    if (this.iridescence !== void 0) data.iridescence = this.iridescence;
    if (this.iridescenceIOR !== void 0) data.iridescenceIOR = this.iridescenceIOR;
    if (this.iridescenceThicknessMinimum !== void 0) data.iridescenceThicknessMinimum = this.iridescenceThicknessMinimum;
    if (this.iridescenceThicknessMaximum !== void 0) data.iridescenceThicknessMaximum = this.iridescenceThicknessMaximum;
    if (this.iridescenceMap && this.iridescenceMap.isTexture) {
      data.iridescenceMap = this.iridescenceMap.toJSON(meta).uuid;
    }
    if (this.iridescenceThicknessMap && this.iridescenceThicknessMap.isTexture) {
      data.iridescenceThicknessMap = this.iridescenceThicknessMap.toJSON(meta).uuid;
    }
    if (this.anisotropy !== void 0) data.anisotropy = this.anisotropy;
    if (this.anisotropyRotation !== void 0) data.anisotropyRotation = this.anisotropyRotation;
    if (this.anisotropyMap && this.anisotropyMap.isTexture) {
      data.anisotropyMap = this.anisotropyMap.toJSON(meta).uuid;
    }
    if (this.map && this.map.isTexture) data.map = this.map.toJSON(meta).uuid;
    if (this.matcap && this.matcap.isTexture) data.matcap = this.matcap.toJSON(meta).uuid;
    if (this.alphaMap && this.alphaMap.isTexture) data.alphaMap = this.alphaMap.toJSON(meta).uuid;
    if (this.lightMap && this.lightMap.isTexture) {
      data.lightMap = this.lightMap.toJSON(meta).uuid;
      data.lightMapIntensity = this.lightMapIntensity;
    }
    if (this.aoMap && this.aoMap.isTexture) {
      data.aoMap = this.aoMap.toJSON(meta).uuid;
      data.aoMapIntensity = this.aoMapIntensity;
    }
    if (this.bumpMap && this.bumpMap.isTexture) {
      data.bumpMap = this.bumpMap.toJSON(meta).uuid;
      data.bumpScale = this.bumpScale;
    }
    if (this.normalMap && this.normalMap.isTexture) {
      data.normalMap = this.normalMap.toJSON(meta).uuid;
      data.normalMapType = this.normalMapType;
      data.normalScale = this.normalScale.toArray();
    }
    if (this.displacementMap && this.displacementMap.isTexture) {
      data.displacementMap = this.displacementMap.toJSON(meta).uuid;
      data.displacementScale = this.displacementScale;
      data.displacementBias = this.displacementBias;
    }
    if (this.roughnessMap && this.roughnessMap.isTexture) data.roughnessMap = this.roughnessMap.toJSON(meta).uuid;
    if (this.metalnessMap && this.metalnessMap.isTexture) data.metalnessMap = this.metalnessMap.toJSON(meta).uuid;
    if (this.emissiveMap && this.emissiveMap.isTexture) data.emissiveMap = this.emissiveMap.toJSON(meta).uuid;
    if (this.specularMap && this.specularMap.isTexture) data.specularMap = this.specularMap.toJSON(meta).uuid;
    if (this.specularIntensityMap && this.specularIntensityMap.isTexture) data.specularIntensityMap = this.specularIntensityMap.toJSON(meta).uuid;
    if (this.specularColorMap && this.specularColorMap.isTexture) data.specularColorMap = this.specularColorMap.toJSON(meta).uuid;
    if (this.envMap && this.envMap.isTexture) {
      data.envMap = this.envMap.toJSON(meta).uuid;
      if (this.combine !== void 0) data.combine = this.combine;
    }
    if (this.envMapRotation !== void 0) data.envMapRotation = this.envMapRotation.toArray();
    if (this.envMapIntensity !== void 0) data.envMapIntensity = this.envMapIntensity;
    if (this.reflectivity !== void 0) data.reflectivity = this.reflectivity;
    if (this.refractionRatio !== void 0) data.refractionRatio = this.refractionRatio;
    if (this.gradientMap && this.gradientMap.isTexture) {
      data.gradientMap = this.gradientMap.toJSON(meta).uuid;
    }
    if (this.transmission !== void 0) data.transmission = this.transmission;
    if (this.transmissionMap && this.transmissionMap.isTexture) data.transmissionMap = this.transmissionMap.toJSON(meta).uuid;
    if (this.thickness !== void 0) data.thickness = this.thickness;
    if (this.thicknessMap && this.thicknessMap.isTexture) data.thicknessMap = this.thicknessMap.toJSON(meta).uuid;
    if (this.attenuationDistance !== void 0) data.attenuationDistance = this.attenuationDistance;
    if (this.attenuationColor !== void 0) data.attenuationColor = this.attenuationColor.getHex();
    if (this.size !== void 0) data.size = this.size;
    if (this.sizeAttenuation !== void 0) data.sizeAttenuation = this.sizeAttenuation;
    if (Array.isArray(this.clippingPlanes) && this.clippingPlanes.length > 0) {
      data.clippingPlanes = this.clippingPlanes.map((plane) => plane.toJSON());
    }
    if (this.rotation !== void 0) data.rotation = this.rotation;
    if (this.depthPacking !== void 0) data.depthPacking = this.depthPacking;
    if (this.linewidth !== void 0) data.linewidth = this.linewidth;
    if (this.linecap !== void 0) data.linecap = this.linecap;
    if (this.linejoin !== void 0) data.linejoin = this.linejoin;
    if (this.dashSize !== void 0) data.dashSize = this.dashSize;
    if (this.gapSize !== void 0) data.gapSize = this.gapSize;
    if (this.scale !== void 0) data.scale = this.scale;
    if (this.wireframe !== void 0) data.wireframe = this.wireframe;
    if (this.wireframeLinewidth !== void 0) data.wireframeLinewidth = this.wireframeLinewidth;
    if (this.wireframeLinecap !== void 0) data.wireframeLinecap = this.wireframeLinecap;
    if (this.wireframeLinejoin !== void 0) data.wireframeLinejoin = this.wireframeLinejoin;
    if (this.flatShading !== void 0) data.flatShading = this.flatShading;
    if (this.fog !== void 0) data.fog = this.fog;
    if (Object.keys(this.userData).length > 0) data.userData = this.userData;
    function extractFromCache(cache) {
      const values = [];
      for (const key in cache) {
        const data2 = cache[key];
        delete data2.metadata;
        values.push(data2);
      }
      return values;
    }
    if (isRootObject) {
      const textures = extractFromCache(meta.textures);
      const images = extractFromCache(meta.images);
      if (textures.length > 0) data.textures = textures;
      if (images.length > 0) data.images = images;
    }
    return data;
  }
  /**
   * Deserializes the material from the given JSON.
   *
   * @param {Object} json - The JSON holding the serialized material.
   * @param {Object<string,Texture>} textures - A dictionary holding textures referenced by the material.
   * @return {Material} A reference to this material.
   */
  fromJSON(json, textures) {
    if (json.uuid !== void 0) this.uuid = json.uuid;
    if (json.name !== void 0) this.name = json.name;
    if (json.color !== void 0 && this.color !== void 0) this.color.setHex(json.color);
    if (json.roughness !== void 0) this.roughness = json.roughness;
    if (json.metalness !== void 0) this.metalness = json.metalness;
    if (json.sheen !== void 0) this.sheen = json.sheen;
    if (json.sheenColor !== void 0) this.sheenColor = new Color().setHex(json.sheenColor);
    if (json.sheenRoughness !== void 0) this.sheenRoughness = json.sheenRoughness;
    if (json.emissive !== void 0 && this.emissive !== void 0) this.emissive.setHex(json.emissive);
    if (json.specular !== void 0 && this.specular !== void 0) this.specular.setHex(json.specular);
    if (json.specularIntensity !== void 0) this.specularIntensity = json.specularIntensity;
    if (json.specularColor !== void 0 && this.specularColor !== void 0) this.specularColor.setHex(json.specularColor);
    if (json.shininess !== void 0) this.shininess = json.shininess;
    if (json.clearcoat !== void 0) this.clearcoat = json.clearcoat;
    if (json.clearcoatRoughness !== void 0) this.clearcoatRoughness = json.clearcoatRoughness;
    if (json.diffuseRoughness !== void 0) this.diffuseRoughness = json.diffuseRoughness;
    if (json.dispersion !== void 0) this.dispersion = json.dispersion;
    if (json.retroreflectivity !== void 0) this.retroreflectivity = json.retroreflectivity;
    if (json.iridescence !== void 0) this.iridescence = json.iridescence;
    if (json.iridescenceIOR !== void 0) this.iridescenceIOR = json.iridescenceIOR;
    if (json.iridescenceThicknessMinimum !== void 0) this.iridescenceThicknessMinimum = json.iridescenceThicknessMinimum;
    if (json.iridescenceThicknessMaximum !== void 0) this.iridescenceThicknessMaximum = json.iridescenceThicknessMaximum;
    if (json.iridescenceThicknessRange !== void 0) {
      this.iridescenceThicknessMinimum = json.iridescenceThicknessRange[0];
      this.iridescenceThicknessMaximum = json.iridescenceThicknessRange[1];
    }
    if (json.transmission !== void 0) this.transmission = json.transmission;
    if (json.thickness !== void 0) this.thickness = json.thickness;
    if (json.attenuationDistance !== void 0) this.attenuationDistance = json.attenuationDistance === null ? Infinity : json.attenuationDistance;
    if (json.attenuationColor !== void 0 && this.attenuationColor !== void 0) this.attenuationColor.setHex(json.attenuationColor);
    if (json.anisotropy !== void 0) this.anisotropy = json.anisotropy;
    if (json.anisotropyRotation !== void 0) this.anisotropyRotation = json.anisotropyRotation;
    if (json.fog !== void 0) this.fog = json.fog;
    if (json.flatShading !== void 0) this.flatShading = json.flatShading;
    if (json.blending !== void 0) this.blending = json.blending;
    if (json.combine !== void 0) this.combine = json.combine;
    if (json.side !== void 0) this.side = json.side;
    if (json.shadowSide !== void 0) this.shadowSide = json.shadowSide;
    if (json.opacity !== void 0) this.opacity = json.opacity;
    if (json.transparent !== void 0) this.transparent = json.transparent;
    if (json.alphaTest !== void 0) this.alphaTest = json.alphaTest;
    if (json.alphaHash !== void 0) this.alphaHash = json.alphaHash;
    if (json.depthFunc !== void 0) this.depthFunc = json.depthFunc;
    if (json.depthTest !== void 0) this.depthTest = json.depthTest;
    if (json.depthWrite !== void 0) this.depthWrite = json.depthWrite;
    if (json.colorWrite !== void 0) this.colorWrite = json.colorWrite;
    if (json.clippingPlanes !== void 0) this.clippingPlanes = json.clippingPlanes.map((plane) => new Plane().fromJSON(plane));
    if (json.clipIntersection !== void 0) this.clipIntersection = json.clipIntersection;
    if (json.clipShadows !== void 0) this.clipShadows = json.clipShadows;
    if (json.depthPacking !== void 0) this.depthPacking = json.depthPacking;
    if (json.blendSrc !== void 0) this.blendSrc = json.blendSrc;
    if (json.blendDst !== void 0) this.blendDst = json.blendDst;
    if (json.blendEquation !== void 0) this.blendEquation = json.blendEquation;
    if (json.blendSrcAlpha !== void 0) this.blendSrcAlpha = json.blendSrcAlpha;
    if (json.blendDstAlpha !== void 0) this.blendDstAlpha = json.blendDstAlpha;
    if (json.blendEquationAlpha !== void 0) this.blendEquationAlpha = json.blendEquationAlpha;
    if (json.blendColor !== void 0 && this.blendColor !== void 0) this.blendColor.setHex(json.blendColor);
    if (json.blendAlpha !== void 0) this.blendAlpha = json.blendAlpha;
    if (json.stencilWriteMask !== void 0) this.stencilWriteMask = json.stencilWriteMask;
    if (json.stencilFunc !== void 0) this.stencilFunc = json.stencilFunc;
    if (json.stencilRef !== void 0) this.stencilRef = json.stencilRef;
    if (json.stencilFuncMask !== void 0) this.stencilFuncMask = json.stencilFuncMask;
    if (json.stencilFail !== void 0) this.stencilFail = json.stencilFail;
    if (json.stencilZFail !== void 0) this.stencilZFail = json.stencilZFail;
    if (json.stencilZPass !== void 0) this.stencilZPass = json.stencilZPass;
    if (json.stencilWrite !== void 0) this.stencilWrite = json.stencilWrite;
    if (json.wireframe !== void 0) this.wireframe = json.wireframe;
    if (json.wireframeLinewidth !== void 0) this.wireframeLinewidth = json.wireframeLinewidth;
    if (json.wireframeLinecap !== void 0) this.wireframeLinecap = json.wireframeLinecap;
    if (json.wireframeLinejoin !== void 0) this.wireframeLinejoin = json.wireframeLinejoin;
    if (json.rotation !== void 0) this.rotation = json.rotation;
    if (json.linewidth !== void 0) this.linewidth = json.linewidth;
    if (json.linecap !== void 0) this.linecap = json.linecap;
    if (json.linejoin !== void 0) this.linejoin = json.linejoin;
    if (json.dashSize !== void 0) this.dashSize = json.dashSize;
    if (json.gapSize !== void 0) this.gapSize = json.gapSize;
    if (json.scale !== void 0) this.scale = json.scale;
    if (json.polygonOffset !== void 0) this.polygonOffset = json.polygonOffset;
    if (json.polygonOffsetFactor !== void 0) this.polygonOffsetFactor = json.polygonOffsetFactor;
    if (json.polygonOffsetUnits !== void 0) this.polygonOffsetUnits = json.polygonOffsetUnits;
    if (json.dithering !== void 0) this.dithering = json.dithering;
    if (json.alphaToCoverage !== void 0) this.alphaToCoverage = json.alphaToCoverage;
    if (json.premultipliedAlpha !== void 0) this.premultipliedAlpha = json.premultipliedAlpha;
    if (json.forceSinglePass !== void 0) this.forceSinglePass = json.forceSinglePass;
    if (json.allowOverride !== void 0) this.allowOverride = json.allowOverride;
    if (json.visible !== void 0) this.visible = json.visible;
    if (json.toneMapped !== void 0) this.toneMapped = json.toneMapped;
    if (json.userData !== void 0) this.userData = json.userData;
    if (json.vertexColors !== void 0) {
      if (typeof json.vertexColors === "number") {
        this.vertexColors = json.vertexColors > 0;
      } else {
        this.vertexColors = json.vertexColors;
      }
    }
    if (json.size !== void 0) this.size = json.size;
    if (json.sizeAttenuation !== void 0) this.sizeAttenuation = json.sizeAttenuation;
    if (json.map !== void 0) this.map = textures[json.map] || null;
    if (json.matcap !== void 0) this.matcap = textures[json.matcap] || null;
    if (json.alphaMap !== void 0) this.alphaMap = textures[json.alphaMap] || null;
    if (json.bumpMap !== void 0) this.bumpMap = textures[json.bumpMap] || null;
    if (json.bumpScale !== void 0) this.bumpScale = json.bumpScale;
    if (json.normalMap !== void 0) this.normalMap = textures[json.normalMap] || null;
    if (json.normalMapType !== void 0) this.normalMapType = json.normalMapType;
    if (json.normalScale !== void 0) {
      let normalScale = json.normalScale;
      if (Array.isArray(normalScale) === false) {
        normalScale = [normalScale, normalScale];
      }
      this.normalScale = new Vector2().fromArray(normalScale);
    }
    if (json.displacementMap !== void 0) this.displacementMap = textures[json.displacementMap] || null;
    if (json.displacementScale !== void 0) this.displacementScale = json.displacementScale;
    if (json.displacementBias !== void 0) this.displacementBias = json.displacementBias;
    if (json.roughnessMap !== void 0) this.roughnessMap = textures[json.roughnessMap] || null;
    if (json.metalnessMap !== void 0) this.metalnessMap = textures[json.metalnessMap] || null;
    if (json.emissiveMap !== void 0) this.emissiveMap = textures[json.emissiveMap] || null;
    if (json.emissiveIntensity !== void 0) this.emissiveIntensity = json.emissiveIntensity;
    if (json.specularMap !== void 0) this.specularMap = textures[json.specularMap] || null;
    if (json.specularIntensityMap !== void 0) this.specularIntensityMap = textures[json.specularIntensityMap] || null;
    if (json.specularColorMap !== void 0) this.specularColorMap = textures[json.specularColorMap] || null;
    if (json.envMap !== void 0) this.envMap = textures[json.envMap] || null;
    if (json.envMapRotation !== void 0) this.envMapRotation.fromArray(json.envMapRotation);
    if (json.envMapIntensity !== void 0) this.envMapIntensity = json.envMapIntensity;
    if (json.reflectivity !== void 0) this.reflectivity = json.reflectivity;
    if (json.refractionRatio !== void 0) this.refractionRatio = json.refractionRatio;
    if (json.lightMap !== void 0) this.lightMap = textures[json.lightMap] || null;
    if (json.lightMapIntensity !== void 0) this.lightMapIntensity = json.lightMapIntensity;
    if (json.aoMap !== void 0) this.aoMap = textures[json.aoMap] || null;
    if (json.aoMapIntensity !== void 0) this.aoMapIntensity = json.aoMapIntensity;
    if (json.gradientMap !== void 0) this.gradientMap = textures[json.gradientMap] || null;
    if (json.clearcoatMap !== void 0) this.clearcoatMap = textures[json.clearcoatMap] || null;
    if (json.clearcoatRoughnessMap !== void 0) this.clearcoatRoughnessMap = textures[json.clearcoatRoughnessMap] || null;
    if (json.clearcoatNormalMap !== void 0) this.clearcoatNormalMap = textures[json.clearcoatNormalMap] || null;
    if (json.clearcoatNormalScale !== void 0) this.clearcoatNormalScale = new Vector2().fromArray(json.clearcoatNormalScale);
    if (json.diffuseRoughnessMap !== void 0) this.diffuseRoughnessMap = textures[json.diffuseRoughnessMap] || null;
    if (json.iridescenceMap !== void 0) this.iridescenceMap = textures[json.iridescenceMap] || null;
    if (json.iridescenceThicknessMap !== void 0) this.iridescenceThicknessMap = textures[json.iridescenceThicknessMap] || null;
    if (json.transmissionMap !== void 0) this.transmissionMap = textures[json.transmissionMap] || null;
    if (json.thicknessMap !== void 0) this.thicknessMap = textures[json.thicknessMap] || null;
    if (json.anisotropyMap !== void 0) this.anisotropyMap = textures[json.anisotropyMap] || null;
    if (json.sheenColorMap !== void 0) this.sheenColorMap = textures[json.sheenColorMap] || null;
    if (json.sheenRoughnessMap !== void 0) this.sheenRoughnessMap = textures[json.sheenRoughnessMap] || null;
    return this;
  }
  /**
   * Returns a new material with copied values from this instance.
   *
   * @return {Material} A clone of this instance.
   */
  clone() {
    return new this.constructor().copy(this);
  }
  /**
   * Copies the values of the given material to this instance.
   *
   * @param {Material} source - The material to copy.
   * @return {Material} A reference to this instance.
   */
  copy(source) {
    this.name = source.name;
    this.blending = source.blending;
    this.side = source.side;
    this.vertexColors = source.vertexColors;
    this.opacity = source.opacity;
    this.transparent = source.transparent;
    this.blendSrc = source.blendSrc;
    this.blendDst = source.blendDst;
    this.blendEquation = source.blendEquation;
    this.blendSrcAlpha = source.blendSrcAlpha;
    this.blendDstAlpha = source.blendDstAlpha;
    this.blendEquationAlpha = source.blendEquationAlpha;
    this.blendColor.copy(source.blendColor);
    this.blendAlpha = source.blendAlpha;
    this.depthFunc = source.depthFunc;
    this.depthTest = source.depthTest;
    this.depthWrite = source.depthWrite;
    this.stencilWriteMask = source.stencilWriteMask;
    this.stencilFunc = source.stencilFunc;
    this.stencilRef = source.stencilRef;
    this.stencilFuncMask = source.stencilFuncMask;
    this.stencilFail = source.stencilFail;
    this.stencilZFail = source.stencilZFail;
    this.stencilZPass = source.stencilZPass;
    this.stencilWrite = source.stencilWrite;
    const srcPlanes = source.clippingPlanes;
    let dstPlanes = null;
    if (srcPlanes !== null) {
      const n = srcPlanes.length;
      dstPlanes = new Array(n);
      for (let i = 0; i !== n; ++i) {
        dstPlanes[i] = srcPlanes[i].clone();
      }
    }
    this.clippingPlanes = dstPlanes;
    this.clipIntersection = source.clipIntersection;
    this.clipShadows = source.clipShadows;
    this.shadowSide = source.shadowSide;
    this.colorWrite = source.colorWrite;
    this.precision = source.precision;
    this.polygonOffset = source.polygonOffset;
    this.polygonOffsetFactor = source.polygonOffsetFactor;
    this.polygonOffsetUnits = source.polygonOffsetUnits;
    this.dithering = source.dithering;
    this.alphaTest = source.alphaTest;
    this.alphaHash = source.alphaHash;
    this.alphaToCoverage = source.alphaToCoverage;
    this.premultipliedAlpha = source.premultipliedAlpha;
    this.forceSinglePass = source.forceSinglePass;
    this.allowOverride = source.allowOverride;
    this.visible = source.visible;
    this.toneMapped = source.toneMapped;
    this.userData = JSON.parse(JSON.stringify(source.userData));
    return this;
  }
  /**
   * Frees the GPU-related resources allocated by this instance. Call this
   * method whenever this instance is no longer used in your app.
   *
   * @fires Material#dispose
   */
  dispose() {
    this.dispatchEvent({ type: "dispose" });
  }
  /**
   * Setting this property to `true` indicates the engine the material
   * needs to be recompiled.
   *
   * @type {boolean}
   * @default false
   * @param {boolean} value
   */
  set needsUpdate(value) {
    if (value === true) this.version++;
  }
};
var _vector$7 = /* @__PURE__ */ new Vector3();
var _segCenter = /* @__PURE__ */ new Vector3();
var _segDir = /* @__PURE__ */ new Vector3();
var _diff = /* @__PURE__ */ new Vector3();
var Ray = class {
  /**
   * Constructs a new ray.
   *
   * @param {Vector3} [origin=(0,0,0)] - The origin of the ray.
   * @param {Vector3} [direction=(0,0,-1)] - The (normalized) direction of the ray.
   */
  constructor(origin = new Vector3(), direction = new Vector3(0, 0, -1)) {
    this.origin = origin;
    this.direction = direction;
  }
  /**
   * Sets the ray's components by copying the given values.
   *
   * @param {Vector3} origin - The origin.
   * @param {Vector3} direction - The direction.
   * @return {Ray} A reference to this ray.
   */
  set(origin, direction) {
    this.origin.copy(origin);
    this.direction.copy(direction);
    return this;
  }
  /**
   * Copies the values of the given ray to this instance.
   *
   * @param {Ray} ray - The ray to copy.
   * @return {Ray} A reference to this ray.
   */
  copy(ray) {
    this.origin.copy(ray.origin);
    this.direction.copy(ray.direction);
    return this;
  }
  /**
   * Returns a vector that is located at a given distance along this ray.
   *
   * @param {number} t - The distance along the ray to retrieve a position for.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} A position on the ray.
   */
  at(t, target) {
    return target.copy(this.origin).addScaledVector(this.direction, t);
  }
  /**
   * Adjusts the direction of the ray to point at the given vector in world space.
   *
   * @param {Vector3} v - The target position.
   * @return {Ray} A reference to this ray.
   */
  lookAt(v) {
    this.direction.copy(v).sub(this.origin).normalize();
    return this;
  }
  /**
   * Shift the origin of this ray along its direction by the given distance.
   *
   * @param {number} t - The distance along the ray to interpolate.
   * @return {Ray} A reference to this ray.
   */
  recast(t) {
    this.origin.copy(this.at(t, _vector$7));
    return this;
  }
  /**
   * Returns the point along this ray that is closest to the given point.
   *
   * @param {Vector3} point - A point in 3D space to get the closet location on the ray for.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {Vector3} The closest point on this ray.
   */
  closestPointToPoint(point, target) {
    target.subVectors(point, this.origin);
    const directionDistance = target.dot(this.direction);
    if (directionDistance < 0) {
      return target.copy(this.origin);
    }
    return target.copy(this.origin).addScaledVector(this.direction, directionDistance);
  }
  /**
   * Returns the distance of the closest approach between this ray and the given point.
   *
   * @param {Vector3} point - A point in 3D space to compute the distance to.
   * @return {number} The distance.
   */
  distanceToPoint(point) {
    return Math.sqrt(this.distanceSqToPoint(point));
  }
  /**
   * Returns the squared distance of the closest approach between this ray and the given point.
   *
   * @param {Vector3} point - A point in 3D space to compute the distance to.
   * @return {number} The squared distance.
   */
  distanceSqToPoint(point) {
    const directionDistance = _vector$7.subVectors(point, this.origin).dot(this.direction);
    if (directionDistance < 0) {
      return this.origin.distanceToSquared(point);
    }
    _vector$7.copy(this.origin).addScaledVector(this.direction, directionDistance);
    return _vector$7.distanceToSquared(point);
  }
  /**
   * Returns the squared distance between this ray and the given line segment.
   *
   * @param {Vector3} v0 - The start point of the line segment.
   * @param {Vector3} v1 - The end point of the line segment.
   * @param {Vector3} [optionalPointOnRay] - When provided, it receives the point on this ray that is closest to the segment.
   * @param {Vector3} [optionalPointOnSegment] - When provided, it receives the point on the line segment that is closest to this ray.
   * @return {number} The squared distance.
   */
  distanceSqToSegment(v0, v1, optionalPointOnRay, optionalPointOnSegment) {
    _segCenter.copy(v0).add(v1).multiplyScalar(0.5);
    _segDir.copy(v1).sub(v0).normalize();
    _diff.copy(this.origin).sub(_segCenter);
    const segExtent = v0.distanceTo(v1) * 0.5;
    const a01 = -this.direction.dot(_segDir);
    const b0 = _diff.dot(this.direction);
    const b1 = -_diff.dot(_segDir);
    const c = _diff.lengthSq();
    const det = Math.abs(1 - a01 * a01);
    let s0, s1, sqrDist, extDet;
    if (det > 0) {
      s0 = a01 * b1 - b0;
      s1 = a01 * b0 - b1;
      extDet = segExtent * det;
      if (s0 >= 0) {
        if (s1 >= -extDet) {
          if (s1 <= extDet) {
            const invDet = 1 / det;
            s0 *= invDet;
            s1 *= invDet;
            sqrDist = s0 * (s0 + a01 * s1 + 2 * b0) + s1 * (a01 * s0 + s1 + 2 * b1) + c;
          } else {
            s1 = segExtent;
            s0 = Math.max(0, -(a01 * s1 + b0));
            sqrDist = -s0 * s0 + s1 * (s1 + 2 * b1) + c;
          }
        } else {
          s1 = -segExtent;
          s0 = Math.max(0, -(a01 * s1 + b0));
          sqrDist = -s0 * s0 + s1 * (s1 + 2 * b1) + c;
        }
      } else {
        if (s1 <= -extDet) {
          s0 = Math.max(0, -(-a01 * segExtent + b0));
          s1 = s0 > 0 ? -segExtent : Math.min(Math.max(-segExtent, -b1), segExtent);
          sqrDist = -s0 * s0 + s1 * (s1 + 2 * b1) + c;
        } else if (s1 <= extDet) {
          s0 = 0;
          s1 = Math.min(Math.max(-segExtent, -b1), segExtent);
          sqrDist = s1 * (s1 + 2 * b1) + c;
        } else {
          s0 = Math.max(0, -(a01 * segExtent + b0));
          s1 = s0 > 0 ? segExtent : Math.min(Math.max(-segExtent, -b1), segExtent);
          sqrDist = -s0 * s0 + s1 * (s1 + 2 * b1) + c;
        }
      }
    } else {
      s1 = a01 > 0 ? -segExtent : segExtent;
      s0 = Math.max(0, -(a01 * s1 + b0));
      sqrDist = -s0 * s0 + s1 * (s1 + 2 * b1) + c;
    }
    if (optionalPointOnRay) {
      optionalPointOnRay.copy(this.origin).addScaledVector(this.direction, s0);
    }
    if (optionalPointOnSegment) {
      optionalPointOnSegment.copy(_segCenter).addScaledVector(_segDir, s1);
    }
    return sqrDist;
  }
  /**
   * Intersects this ray with the given sphere, returning the intersection
   * point or `null` if there is no intersection.
   *
   * @param {Sphere} sphere - The sphere to intersect.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {?Vector3} The intersection point.
   */
  intersectSphere(sphere, target) {
    if (sphere.radius < 0) return null;
    _vector$7.subVectors(sphere.center, this.origin);
    const tca = _vector$7.dot(this.direction);
    const d2 = _vector$7.dot(_vector$7) - tca * tca;
    const radius2 = sphere.radius * sphere.radius;
    if (d2 > radius2) return null;
    const thc = Math.sqrt(radius2 - d2);
    const t0 = tca - thc;
    const t1 = tca + thc;
    if (t1 < 0) return null;
    if (t0 < 0) return this.at(t1, target);
    return this.at(t0, target);
  }
  /**
   * Returns `true` if this ray intersects with the given sphere.
   *
   * @param {Sphere} sphere - The sphere to intersect.
   * @return {boolean} Whether this ray intersects with the given sphere or not.
   */
  intersectsSphere(sphere) {
    if (sphere.radius < 0) return false;
    return this.distanceSqToPoint(sphere.center) <= sphere.radius * sphere.radius;
  }
  /**
   * Computes the distance from the ray's origin to the given plane. Returns `null` if the ray
   * does not intersect with the plane.
   *
   * @param {Plane} plane - The plane to compute the distance to.
   * @return {?number} The distance from the ray's origin to the plane, or `null` if there is no intersection.
   */
  distanceToPlane(plane) {
    const denominator = plane.normal.dot(this.direction);
    if (denominator === 0) {
      if (plane.distanceToPoint(this.origin) === 0) {
        return 0;
      }
      return null;
    }
    const t = -(this.origin.dot(plane.normal) + plane.constant) / denominator;
    return t >= 0 ? t : null;
  }
  /**
   * Intersects this ray with the given plane, returning the intersection
   * point or `null` if there is no intersection.
   *
   * @param {Plane} plane - The plane to intersect.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {?Vector3} The intersection point.
   */
  intersectPlane(plane, target) {
    const t = this.distanceToPlane(plane);
    if (t === null) {
      return null;
    }
    return this.at(t, target);
  }
  /**
   * Returns `true` if this ray intersects with the given plane.
   *
   * @param {Plane} plane - The plane to intersect.
   * @return {boolean} Whether this ray intersects with the given plane or not.
   */
  intersectsPlane(plane) {
    const distToPoint = plane.distanceToPoint(this.origin);
    if (distToPoint === 0) {
      return true;
    }
    const denominator = plane.normal.dot(this.direction);
    if (denominator * distToPoint < 0) {
      return true;
    }
    return false;
  }
  /**
   * Intersects this ray with the given bounding box, returning the intersection
   * point or `null` if there is no intersection.
   *
   * @param {Box3} box - The box to intersect.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {?Vector3} The intersection point.
   */
  intersectBox(box2, target) {
    let tmin, tmax, tymin, tymax, tzmin, tzmax;
    const invdirx = 1 / this.direction.x, invdiry = 1 / this.direction.y, invdirz = 1 / this.direction.z;
    const origin = this.origin;
    if (invdirx >= 0) {
      tmin = (box2.min.x - origin.x) * invdirx;
      tmax = (box2.max.x - origin.x) * invdirx;
    } else {
      tmin = (box2.max.x - origin.x) * invdirx;
      tmax = (box2.min.x - origin.x) * invdirx;
    }
    if (invdiry >= 0) {
      tymin = (box2.min.y - origin.y) * invdiry;
      tymax = (box2.max.y - origin.y) * invdiry;
    } else {
      tymin = (box2.max.y - origin.y) * invdiry;
      tymax = (box2.min.y - origin.y) * invdiry;
    }
    if (tmin > tymax || tymin > tmax) return null;
    if (tymin > tmin || isNaN(tmin)) tmin = tymin;
    if (tymax < tmax || isNaN(tmax)) tmax = tymax;
    if (invdirz >= 0) {
      tzmin = (box2.min.z - origin.z) * invdirz;
      tzmax = (box2.max.z - origin.z) * invdirz;
    } else {
      tzmin = (box2.max.z - origin.z) * invdirz;
      tzmax = (box2.min.z - origin.z) * invdirz;
    }
    if (tmin > tzmax || tzmin > tmax) return null;
    if (tzmin > tmin || tmin !== tmin) tmin = tzmin;
    if (tzmax < tmax || tmax !== tmax) tmax = tzmax;
    if (tmax < 0) return null;
    return this.at(tmin >= 0 ? tmin : tmax, target);
  }
  /**
   * Returns `true` if this ray intersects with the given box.
   *
   * @param {Box3} box - The box to intersect.
   * @return {boolean} Whether this ray intersects with the given box or not.
   */
  intersectsBox(box2) {
    return this.intersectBox(box2, _vector$7) !== null;
  }
  /**
   * Intersects this ray with the given triangle, returning the intersection
   * point or `null` if there is no intersection.
   *
   * @param {Vector3} a - The first vertex of the triangle.
   * @param {Vector3} b - The second vertex of the triangle.
   * @param {Vector3} c - The third vertex of the triangle.
   * @param {boolean} backfaceCulling - Whether to use backface culling or not.
   * @param {Vector3} target - The target vector that is used to store the method's result.
   * @return {?Vector3} The intersection point.
   */
  intersectTriangle(a, b, c, backfaceCulling, target) {
    const origin = this.origin;
    const direction = this.direction;
    const dx = direction.x;
    const dy = direction.y;
    const dz = direction.z;
    const aox = a.x - origin.x, aoy = a.y - origin.y, aoz = a.z - origin.z;
    const box2 = b.x - origin.x, boy = b.y - origin.y, boz = b.z - origin.z;
    const cox = c.x - origin.x, coy = c.y - origin.y, coz = c.z - origin.z;
    const adx = Math.abs(dx), ady = Math.abs(dy), adz = Math.abs(dz);
    let dkx, dky, dkz;
    let akx, aky, akz, bkx, bky, bkz, ckx, cky, ckz;
    if (adx >= ady && adx >= adz) {
      dkz = dx;
      akz = aox;
      bkz = box2;
      ckz = cox;
      if (dx >= 0) {
        dkx = dy;
        dky = dz;
        akx = aoy;
        aky = aoz;
        bkx = boy;
        bky = boz;
        ckx = coy;
        cky = coz;
      } else {
        dkx = dz;
        dky = dy;
        akx = aoz;
        aky = aoy;
        bkx = boz;
        bky = boy;
        ckx = coz;
        cky = coy;
      }
    } else if (ady >= adz) {
      dkz = dy;
      akz = aoy;
      bkz = boy;
      ckz = coy;
      if (dy >= 0) {
        dkx = dz;
        dky = dx;
        akx = aoz;
        aky = aox;
        bkx = boz;
        bky = box2;
        ckx = coz;
        cky = cox;
      } else {
        dkx = dx;
        dky = dz;
        akx = aox;
        aky = aoz;
        bkx = box2;
        bky = boz;
        ckx = cox;
        cky = coz;
      }
    } else {
      dkz = dz;
      akz = aoz;
      bkz = boz;
      ckz = coz;
      if (dz >= 0) {
        dkx = dx;
        dky = dy;
        akx = aox;
        aky = aoy;
        bkx = box2;
        bky = boy;
        ckx = cox;
        cky = coy;
      } else {
        dkx = dy;
        dky = dx;
        akx = aoy;
        aky = aox;
        bkx = boy;
        bky = box2;
        ckx = coy;
        cky = cox;
      }
    }
    if (dkz === 0) return null;
    const sx = dkx / dkz, sy = dky / dkz, sz = 1 / dkz;
    const ax = akx - sx * akz, ay = aky - sy * akz;
    const bx = bkx - sx * bkz, by = bky - sy * bkz;
    const cx = ckx - sx * ckz, cy = cky - sy * ckz;
    const u = cx * by - cy * bx;
    const v = ax * cy - ay * cx;
    const w = bx * ay - by * ax;
    if (backfaceCulling) {
      if (u < 0 || v < 0 || w < 0) return null;
    } else {
      if ((u < 0 || v < 0 || w < 0) && (u > 0 || v > 0 || w > 0)) return null;
    }
    const det = u + v + w;
    if (det === 0) return null;
    const tScaled = sz * (u * akz + v * bkz + w * ckz);
    if (det > 0 ? tScaled < 0 : tScaled > 0) return null;
    return this.at(tScaled / det, target);
  }
  /**
   * Transforms this ray with the given 4x4 transformation matrix.
   *
   * @param {Matrix4} matrix4 - The transformation matrix.
   * @return {Ray} A reference to this ray.
   */
  applyMatrix4(matrix4) {
    this.origin.applyMatrix4(matrix4);
    this.direction.transformDirection(matrix4);
    return this;
  }
  /**
   * Returns `true` if this ray is equal with the given one.
   *
   * @param {Ray} ray - The ray to test for equality.
   * @return {boolean} Whether this ray is equal with the given one.
   */
  equals(ray) {
    return ray.origin.equals(this.origin) && ray.direction.equals(this.direction);
  }
  /**
   * Returns a new ray with copied values from this instance.
   *
   * @return {Ray} A clone of this instance.
   */
  clone() {
    return new this.constructor().copy(this);
  }
};
var MeshBasicMaterial = class extends Material {
  /**
   * Constructs a new mesh basic material.
   *
   * @param {Object} [parameters] - An object with one or more properties
   * defining the material's appearance. Any property of the material
   * (including any property from inherited materials) can be passed
   * in here. Color values can be passed any type of value accepted
   * by {@link Color#set}.
   */
  constructor(parameters) {
    super();
    this.isMeshBasicMaterial = true;
    this.type = "MeshBasicMaterial";
    this.color = new Color(16777215);
    this.map = null;
    this.lightMap = null;
    this.lightMapIntensity = 1;
    this.aoMap = null;
    this.aoMapIntensity = 1;
    this.specularMap = null;
    this.alphaMap = null;
    this.envMap = null;
    this.envMapRotation = new Euler();
    this.combine = MultiplyOperation;
    this.reflectivity = 1;
    this.refractionRatio = 0.98;
    this.wireframe = false;
    this.wireframeLinewidth = 1;
    this.wireframeLinecap = "round";
    this.wireframeLinejoin = "round";
    this.fog = true;
    this.setValues(parameters);
  }
  copy(source) {
    super.copy(source);
    this.color.copy(source.color);
    this.map = source.map;
    this.lightMap = source.lightMap;
    this.lightMapIntensity = source.lightMapIntensity;
    this.aoMap = source.aoMap;
    this.aoMapIntensity = source.aoMapIntensity;
    this.specularMap = source.specularMap;
    this.alphaMap = source.alphaMap;
    this.envMap = source.envMap;
    this.envMapRotation.copy(source.envMapRotation);
    this.combine = source.combine;
    this.reflectivity = source.reflectivity;
    this.refractionRatio = source.refractionRatio;
    this.wireframe = source.wireframe;
    this.wireframeLinewidth = source.wireframeLinewidth;
    this.wireframeLinecap = source.wireframeLinecap;
    this.wireframeLinejoin = source.wireframeLinejoin;
    this.fog = source.fog;
    return this;
  }
};
var _inverseMatrix$3 = /* @__PURE__ */ new Matrix4();
var _ray$3 = /* @__PURE__ */ new Ray();
var _sphere$6 = /* @__PURE__ */ new Sphere();
var _sphereHitAt = /* @__PURE__ */ new Vector3();
var _vA = /* @__PURE__ */ new Vector3();
var _vB = /* @__PURE__ */ new Vector3();
var _vC = /* @__PURE__ */ new Vector3();
var _nA = /* @__PURE__ */ new Vector3();
var _nB = /* @__PURE__ */ new Vector3();
var _nC = /* @__PURE__ */ new Vector3();
var _uvA = /* @__PURE__ */ new Vector2();
var _uvB = /* @__PURE__ */ new Vector2();
var _uvC = /* @__PURE__ */ new Vector2();
var _tempA = /* @__PURE__ */ new Vector4();
var _morphA = /* @__PURE__ */ new Vector4();
var _intersectionPoint = /* @__PURE__ */ new Vector3();
var _intersectionPointWorld = /* @__PURE__ */ new Vector3();
var Mesh = class extends Object3D {
  /**
   * Constructs a new mesh.
   *
   * @param {BufferGeometry} [geometry] - The mesh geometry.
   * @param {Material|Array<Material>} [material] - The mesh material.
   */
  constructor(geometry = new BufferGeometry(), material = new MeshBasicMaterial()) {
    super();
    this.isMesh = true;
    this.type = "Mesh";
    this.geometry = geometry;
    this.material = material;
    this.morphTargetDictionary = void 0;
    this.morphTargetInfluences = void 0;
    this.count = 1;
    this.updateMorphTargets();
  }
  copy(source, recursive) {
    super.copy(source, recursive);
    if (source.morphTargetInfluences !== void 0) {
      this.morphTargetInfluences = source.morphTargetInfluences.slice();
    } else {
      this.morphTargetInfluences = void 0;
    }
    if (source.morphTargetDictionary !== void 0) {
      this.morphTargetDictionary = Object.assign({}, source.morphTargetDictionary);
    } else {
      this.morphTargetDictionary = void 0;
    }
    this.material = Array.isArray(source.material) ? source.material.slice() : source.material;
    this.geometry = source.geometry;
    this.count = source.count;
    return this;
  }
  /**
   * Sets the values of {@link Mesh#morphTargetDictionary} and {@link Mesh#morphTargetInfluences}
   * to make sure existing morph targets can influence this 3D object.
   */
  updateMorphTargets() {
    const geometry = this.geometry;
    const morphAttributes = geometry.morphAttributes;
    const keys = Object.keys(morphAttributes);
    if (keys.length > 0) {
      const morphAttribute = morphAttributes[keys[0]];
      if (morphAttribute !== void 0) {
        this.morphTargetInfluences = [];
        this.morphTargetDictionary = {};
        for (let m = 0, ml = morphAttribute.length; m < ml; m++) {
          const name = morphAttribute[m].name || String(m);
          this.morphTargetInfluences.push(0);
          this.morphTargetDictionary[name] = m;
        }
      }
    }
  }
  /**
   * Returns the local-space position of the vertex at the given index, taking into
   * account the current animation state of both morph targets and skinning.
   *
   * @param {number} index - The vertex index.
   * @param {Vector3} target - The target object that is used to store the method's result.
   * @return {Vector3} The vertex position in local space.
   */
  getVertexPosition(index, target) {
    return this.getVertexAttribute("position", index, target);
  }
  /**
   * Returns the local-space value of the given vertex attribute at the given index,
   * taking into account the current animation state of both morph targets and skinning.
   *
   * @param {string} name - The attribute name.
   * @param {number} index - The vertex index.
   * @param {Vector2|Vector3|Vector4} target - The target object that is used to store the method's result.
   * @return {Vector2|Vector3|Vector4} The vertex attribute value in local space.
   */
  getVertexAttribute(name, index, target) {
    const geometry = this.geometry;
    const attribute = geometry.attributes[name];
    const morphAttribute = geometry.morphAttributes[name];
    const morphTargetsRelative = geometry.morphTargetsRelative;
    target.fromBufferAttribute(attribute, index);
    const morphInfluences = this.morphTargetInfluences;
    if (morphAttribute && morphInfluences) {
      _morphA.setScalar(0);
      for (let i = 0, il = morphAttribute.length; i < il; i++) {
        const influence = morphInfluences[i];
        if (influence === 0) continue;
        _tempA.fromBufferAttribute(morphAttribute[i], index);
        if (morphTargetsRelative) {
          _morphA.addScaledVector(_tempA, influence);
        } else {
          _morphA.addScaledVector(_tempA.sub(target), influence);
        }
      }
      target.add(_morphA);
    }
    return target;
  }
  /**
   * Returns `true` if this mesh intersects the given frustum.
   *
   * @param {Frustum|FrustumArray} frustum - The frustum to test.
   * @return {boolean} Whether this mesh intersects the given frustum or not.
   */
  intersectsFrustum(frustum) {
    return frustum.intersectsObject(this);
  }
  /**
   * Computes intersection points between a casted ray and this mesh.
   *
   * @param {Raycaster} raycaster - The raycaster.
   * @param {Array<Object>} intersects - The target array that holds the intersection points.
   */
  raycast(raycaster, intersects) {
    const geometry = this.geometry;
    const material = this.material;
    const matrixWorld = this.matrixWorld;
    if (material === void 0) return;
    if (geometry.boundingSphere === null) geometry.computeBoundingSphere();
    _sphere$6.copy(geometry.boundingSphere);
    _sphere$6.applyMatrix4(matrixWorld);
    _ray$3.copy(raycaster.ray).recast(raycaster.near);
    if (_sphere$6.containsPoint(_ray$3.origin) === false) {
      if (_ray$3.intersectSphere(_sphere$6, _sphereHitAt) === null) return;
      if (_ray$3.origin.distanceToSquared(_sphereHitAt) > (raycaster.far - raycaster.near) ** 2) return;
    }
    _inverseMatrix$3.copy(matrixWorld).invert();
    _ray$3.copy(raycaster.ray).applyMatrix4(_inverseMatrix$3);
    if (geometry.boundingBox !== null) {
      if (_ray$3.intersectsBox(geometry.boundingBox) === false) return;
    }
    this._computeIntersections(raycaster, intersects, _ray$3);
  }
  _computeIntersections(raycaster, intersects, rayLocalSpace) {
    let intersection;
    const geometry = this.geometry;
    const material = this.material;
    const index = geometry.index;
    const position = geometry.attributes.position;
    const uv = geometry.attributes.uv;
    const uv1 = geometry.attributes.uv1;
    const normal = geometry.attributes.normal;
    const groups = geometry.groups;
    const drawRange = geometry.drawRange;
    if (index !== null) {
      if (Array.isArray(material)) {
        for (let i = 0, il = groups.length; i < il; i++) {
          const group = groups[i];
          const groupMaterial = material[group.materialIndex];
          const start = Math.max(group.start, drawRange.start);
          const end = Math.min(index.count, Math.min(group.start + group.count, drawRange.start + drawRange.count));
          for (let j = start, jl = end; j < jl; j += 3) {
            const a = index.getX(j);
            const b = index.getX(j + 1);
            const c = index.getX(j + 2);
            intersection = checkGeometryIntersection(this, groupMaterial, raycaster, rayLocalSpace, uv, uv1, normal, a, b, c);
            if (intersection) {
              intersection.faceIndex = Math.floor(j / 3);
              intersection.face.materialIndex = group.materialIndex;
              intersects.push(intersection);
            }
          }
        }
      } else {
        const start = Math.max(0, drawRange.start);
        const end = Math.min(index.count, drawRange.start + drawRange.count);
        for (let i = start, il = end; i < il; i += 3) {
          const a = index.getX(i);
          const b = index.getX(i + 1);
          const c = index.getX(i + 2);
          intersection = checkGeometryIntersection(this, material, raycaster, rayLocalSpace, uv, uv1, normal, a, b, c);
          if (intersection) {
            intersection.faceIndex = Math.floor(i / 3);
            intersects.push(intersection);
          }
        }
      }
    } else if (position !== void 0) {
      if (Array.isArray(material)) {
        for (let i = 0, il = groups.length; i < il; i++) {
          const group = groups[i];
          const groupMaterial = material[group.materialIndex];
          const start = Math.max(group.start, drawRange.start);
          const end = Math.min(position.count, Math.min(group.start + group.count, drawRange.start + drawRange.count));
          for (let j = start, jl = end; j < jl; j += 3) {
            const a = j;
            const b = j + 1;
            const c = j + 2;
            intersection = checkGeometryIntersection(this, groupMaterial, raycaster, rayLocalSpace, uv, uv1, normal, a, b, c);
            if (intersection) {
              intersection.faceIndex = Math.floor(j / 3);
              intersection.face.materialIndex = group.materialIndex;
              intersects.push(intersection);
            }
          }
        }
      } else {
        const start = Math.max(0, drawRange.start);
        const end = Math.min(position.count, drawRange.start + drawRange.count);
        for (let i = start, il = end; i < il; i += 3) {
          const a = i;
          const b = i + 1;
          const c = i + 2;
          intersection = checkGeometryIntersection(this, material, raycaster, rayLocalSpace, uv, uv1, normal, a, b, c);
          if (intersection) {
            intersection.faceIndex = Math.floor(i / 3);
            intersects.push(intersection);
          }
        }
      }
    }
  }
};
function checkIntersection$1(object, material, raycaster, ray, pA, pB, pC, point) {
  let intersect;
  if (material.side === BackSide) {
    intersect = ray.intersectTriangle(pC, pB, pA, true, point);
  } else {
    intersect = ray.intersectTriangle(pA, pB, pC, material.side === FrontSide, point);
  }
  if (intersect === null) return null;
  _intersectionPointWorld.copy(point);
  _intersectionPointWorld.applyMatrix4(object.matrixWorld);
  const distance = raycaster.ray.origin.distanceTo(_intersectionPointWorld);
  if (distance < raycaster.near || distance > raycaster.far) return null;
  return {
    distance,
    point: _intersectionPointWorld.clone(),
    object
  };
}
function checkGeometryIntersection(object, material, raycaster, ray, uv, uv1, normal, a, b, c) {
  object.getVertexAttribute("position", a, _vA);
  object.getVertexAttribute("position", b, _vB);
  object.getVertexAttribute("position", c, _vC);
  const intersection = checkIntersection$1(object, material, raycaster, ray, _vA, _vB, _vC, _intersectionPoint);
  if (intersection) {
    const barycoord = new Vector3();
    Triangle.getBarycoord(_intersectionPoint, _vA, _vB, _vC, barycoord);
    if (uv) {
      object.getVertexAttribute("uv", a, _uvA);
      object.getVertexAttribute("uv", b, _uvB);
      object.getVertexAttribute("uv", c, _uvC);
      intersection.uv = new Vector2().addScaledVector(_uvA, barycoord.x).addScaledVector(_uvB, barycoord.y).addScaledVector(_uvC, barycoord.z);
    }
    if (uv1) {
      object.getVertexAttribute("uv1", a, _uvA);
      object.getVertexAttribute("uv1", b, _uvB);
      object.getVertexAttribute("uv1", c, _uvC);
      intersection.uv1 = new Vector2().addScaledVector(_uvA, barycoord.x).addScaledVector(_uvB, barycoord.y).addScaledVector(_uvC, barycoord.z);
    }
    if (normal) {
      object.getVertexAttribute("normal", a, _nA);
      object.getVertexAttribute("normal", b, _nB);
      object.getVertexAttribute("normal", c, _nC);
      intersection.normal = new Vector3().addScaledVector(_nA, barycoord.x).addScaledVector(_nB, barycoord.y).addScaledVector(_nC, barycoord.z);
      if (intersection.normal.dot(ray.direction) > 0) {
        intersection.normal.multiplyScalar(-1);
      }
    }
    const face = {
      a,
      b,
      c,
      normal: new Vector3(),
      materialIndex: 0
    };
    Triangle.getNormal(_vA, _vB, _vC, face.normal);
    intersection.face = face;
    intersection.barycoord = barycoord;
  }
  return intersection;
}
var _sphere$3 = /* @__PURE__ */ new Sphere();
var _defaultSpriteCenter = /* @__PURE__ */ new Vector2(0.5, 0.5);
var _vector$6 = /* @__PURE__ */ new Vector3();
var Frustum = class {
  /**
   * Constructs a new frustum.
   *
   * @param {Plane} [p0] - The first plane that encloses the frustum.
   * @param {Plane} [p1] - The second plane that encloses the frustum.
   * @param {Plane} [p2] - The third plane that encloses the frustum.
   * @param {Plane} [p3] - The fourth plane that encloses the frustum.
   * @param {Plane} [p4] - The fifth plane that encloses the frustum.
   * @param {Plane} [p5] - The sixth plane that encloses the frustum.
   */
  constructor(p0 = new Plane(), p1 = new Plane(), p2 = new Plane(), p3 = new Plane(), p4 = new Plane(), p5 = new Plane()) {
    this.planes = [p0, p1, p2, p3, p4, p5];
  }
  /**
   * Sets the frustum planes by copying the given planes.
   *
   * @param {Plane} [p0] - The first plane that encloses the frustum.
   * @param {Plane} [p1] - The second plane that encloses the frustum.
   * @param {Plane} [p2] - The third plane that encloses the frustum.
   * @param {Plane} [p3] - The fourth plane that encloses the frustum.
   * @param {Plane} [p4] - The fifth plane that encloses the frustum.
   * @param {Plane} [p5] - The sixth plane that encloses the frustum.
   * @return {Frustum} A reference to this frustum.
   */
  set(p0, p1, p2, p3, p4, p5) {
    const planes = this.planes;
    planes[0].copy(p0);
    planes[1].copy(p1);
    planes[2].copy(p2);
    planes[3].copy(p3);
    planes[4].copy(p4);
    planes[5].copy(p5);
    return this;
  }
  /**
   * Copies the values of the given frustum to this instance.
   *
   * @param {Frustum} frustum - The frustum to copy.
   * @return {Frustum} A reference to this frustum.
   */
  copy(frustum) {
    const planes = this.planes;
    for (let i = 0; i < 6; i++) {
      planes[i].copy(frustum.planes[i]);
    }
    return this;
  }
  /**
   * Sets the frustum planes from the given projection matrix. The planes are expressed
   * in the space the matrix maps from, so pass `camera.projectionMatrix` multiplied by
   * `camera.matrixWorldInverse` to get world space planes.
   *
   * @param {Matrix4} m - The projection matrix.
   * @param {(WebGLCoordinateSystem|WebGPUCoordinateSystem)} [coordinateSystem=WebGLCoordinateSystem] - The coordinate system.
   * @param {boolean} [reversedDepth=false] - Whether to use a reversed depth.
   * @return {Frustum} A reference to this frustum.
   */
  setFromProjectionMatrix(m, coordinateSystem = WebGLCoordinateSystem, reversedDepth = false) {
    const planes = this.planes;
    const me = m.elements;
    const me0 = me[0], me1 = me[1], me2 = me[2], me3 = me[3];
    const me4 = me[4], me5 = me[5], me6 = me[6], me7 = me[7];
    const me8 = me[8], me9 = me[9], me10 = me[10], me11 = me[11];
    const me12 = me[12], me13 = me[13], me14 = me[14], me15 = me[15];
    planes[0].setComponents(me3 - me0, me7 - me4, me11 - me8, me15 - me12).normalize();
    planes[1].setComponents(me3 + me0, me7 + me4, me11 + me8, me15 + me12).normalize();
    planes[2].setComponents(me3 + me1, me7 + me5, me11 + me9, me15 + me13).normalize();
    planes[3].setComponents(me3 - me1, me7 - me5, me11 - me9, me15 - me13).normalize();
    if (reversedDepth) {
      planes[4].setComponents(me2, me6, me10, me14).normalize();
      planes[5].setComponents(me3 - me2, me7 - me6, me11 - me10, me15 - me14).normalize();
    } else {
      planes[4].setComponents(me3 - me2, me7 - me6, me11 - me10, me15 - me14).normalize();
      if (coordinateSystem === WebGLCoordinateSystem) {
        planes[5].setComponents(me3 + me2, me7 + me6, me11 + me10, me15 + me14).normalize();
      } else if (coordinateSystem === WebGPUCoordinateSystem) {
        planes[5].setComponents(me2, me6, me10, me14).normalize();
      } else {
        throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: " + coordinateSystem);
      }
    }
    return this;
  }
  /**
   * Returns `true` if the 3D object's bounding sphere is intersecting this frustum.
   *
   * Note that the 3D object must have a geometry so that the bounding sphere can be calculated.
   *
   * @param {Object3D} object - The 3D object to test.
   * @return {boolean} Whether the 3D object's bounding sphere is intersecting this frustum or not.
   */
  intersectsObject(object) {
    if (object.boundingSphere !== void 0) {
      if (object.boundingSphere === null) object.computeBoundingSphere();
      _sphere$3.copy(object.boundingSphere).applyMatrix4(object.matrixWorld);
    } else {
      const geometry = object.geometry;
      if (geometry.boundingSphere === null) geometry.computeBoundingSphere();
      _sphere$3.copy(geometry.boundingSphere).applyMatrix4(object.matrixWorld);
    }
    return this.intersectsSphere(_sphere$3);
  }
  /**
   * Returns `true` if the given sprite is intersecting this frustum.
   *
   * @param {Sprite} sprite - The sprite to test.
   * @return {boolean} Whether the sprite is intersecting this frustum or not.
   */
  intersectsSprite(sprite) {
    _sphere$3.center.set(0, 0, 0);
    const offset = _defaultSpriteCenter.distanceTo(sprite.center);
    _sphere$3.radius = 0.7071067811865476 + offset;
    _sphere$3.applyMatrix4(sprite.matrixWorld);
    return this.intersectsSphere(_sphere$3);
  }
  /**
   * Returns `true` if the given bounding sphere is intersecting this frustum.
   *
   * This is a fast, conservative test that favors performance over precision. It can
   * report false positives for spheres that lie outside the frustum but are not separated
   * by a single frustum plane. It never reports false negatives, so it is safe for culling.
   *
   * @param {Sphere} sphere - The bounding sphere to test.
   * @return {boolean} Whether the bounding sphere is intersecting this frustum or not.
   */
  intersectsSphere(sphere) {
    const planes = this.planes;
    const center = sphere.center;
    const negRadius = -sphere.radius;
    for (let i = 0; i < 6; i++) {
      const distance = planes[i].distanceToPoint(center);
      if (distance < negRadius) {
        return false;
      }
    }
    return true;
  }
  /**
   * Returns `true` if the given bounding box is intersecting this frustum.
   *
   * This is a fast, conservative test that favors performance over precision. It can
   * report false positives for large boxes that lie outside the frustum but are not
   * separated by a single frustum plane. It never reports false negatives, so it is
   * safe for culling.
   *
   * @param {Box3} box - The bounding box to test.
   * @return {boolean} Whether the bounding box is intersecting this frustum or not.
   */
  intersectsBox(box2) {
    const planes = this.planes;
    for (let i = 0; i < 6; i++) {
      const plane = planes[i];
      _vector$6.x = plane.normal.x > 0 ? box2.max.x : box2.min.x;
      _vector$6.y = plane.normal.y > 0 ? box2.max.y : box2.min.y;
      _vector$6.z = plane.normal.z > 0 ? box2.max.z : box2.min.z;
      if (plane.distanceToPoint(_vector$6) < 0) {
        return false;
      }
    }
    return true;
  }
  /**
   * Returns `true` if the given point lies within the frustum.
   *
   * @param {Vector3} point - The point to test.
   * @return {boolean} Whether the point lies within this frustum or not.
   */
  containsPoint(point) {
    const planes = this.planes;
    for (let i = 0; i < 6; i++) {
      if (planes[i].distanceToPoint(point) < 0) {
        return false;
      }
    }
    return true;
  }
  /**
   * Returns a new frustum with copied values from this instance.
   *
   * @return {Frustum} A clone of this instance.
   */
  clone() {
    return new this.constructor().copy(this);
  }
};
var LineBasicMaterial = class extends Material {
  /**
   * Constructs a new line basic material.
   *
   * @param {Object} [parameters] - An object with one or more properties
   * defining the material's appearance. Any property of the material
   * (including any property from inherited materials) can be passed
   * in here. Color values can be passed any type of value accepted
   * by {@link Color#set}.
   */
  constructor(parameters) {
    super();
    this.isLineBasicMaterial = true;
    this.type = "LineBasicMaterial";
    this.color = new Color(16777215);
    this.map = null;
    this.linewidth = 1;
    this.linecap = "round";
    this.linejoin = "round";
    this.fog = true;
    this.setValues(parameters);
  }
  copy(source) {
    super.copy(source);
    this.color.copy(source.color);
    this.map = source.map;
    this.linewidth = source.linewidth;
    this.linecap = source.linecap;
    this.linejoin = source.linejoin;
    this.fog = source.fog;
    return this;
  }
};
var _vStart = /* @__PURE__ */ new Vector3();
var _vEnd = /* @__PURE__ */ new Vector3();
var _inverseMatrix$1 = /* @__PURE__ */ new Matrix4();
var _ray$1 = /* @__PURE__ */ new Ray();
var _sphere$1 = /* @__PURE__ */ new Sphere();
var _intersectPointOnRay = /* @__PURE__ */ new Vector3();
var _intersectPointOnSegment = /* @__PURE__ */ new Vector3();
var Line = class extends Object3D {
  /**
   * Constructs a new line.
   *
   * @param {BufferGeometry} [geometry] - The line geometry.
   * @param {Material|Array<Material>} [material] - The line material.
   */
  constructor(geometry = new BufferGeometry(), material = new LineBasicMaterial()) {
    super();
    this.isLine = true;
    this.type = "Line";
    this.geometry = geometry;
    this.material = material;
    this.morphTargetDictionary = void 0;
    this.morphTargetInfluences = void 0;
    this.updateMorphTargets();
  }
  copy(source, recursive) {
    super.copy(source, recursive);
    if (source.morphTargetInfluences !== void 0) {
      this.morphTargetInfluences = source.morphTargetInfluences.slice();
    } else {
      this.morphTargetInfluences = void 0;
    }
    if (source.morphTargetDictionary !== void 0) {
      this.morphTargetDictionary = Object.assign({}, source.morphTargetDictionary);
    } else {
      this.morphTargetDictionary = void 0;
    }
    this.material = Array.isArray(source.material) ? source.material.slice() : source.material;
    this.geometry = source.geometry;
    return this;
  }
  /**
   * Computes an array of distance values which are necessary for rendering dashed lines.
   * For each vertex in the geometry, the method calculates the cumulative length from the
   * current point to the very beginning of the line. Only supported for non-indexed geometries.
   *
   * @return {Line} A reference to this line.
   */
  computeLineDistances() {
    const geometry = this.geometry;
    if (geometry.index === null) {
      const positionAttribute = geometry.attributes.position;
      const lineDistances = [0];
      for (let i = 1, l = positionAttribute.count; i < l; i++) {
        _vStart.fromBufferAttribute(positionAttribute, i - 1);
        _vEnd.fromBufferAttribute(positionAttribute, i);
        lineDistances[i] = lineDistances[i - 1];
        lineDistances[i] += _vStart.distanceTo(_vEnd);
      }
      geometry.setAttribute("lineDistance", new Float32BufferAttribute(lineDistances, 1));
    } else {
      warn("Line.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");
    }
    return this;
  }
  /**
   * Returns `true` if this line intersects the given frustum.
   *
   * @param {Frustum|FrustumArray} frustum - The frustum to test.
   * @return {boolean} Whether this line intersects the given frustum or not.
   */
  intersectsFrustum(frustum) {
    return frustum.intersectsObject(this);
  }
  /**
   * Computes intersection points between a casted ray and this line.
   *
   * @param {Raycaster} raycaster - The raycaster.
   * @param {Array<Object>} intersects - The target array that holds the intersection points.
   */
  raycast(raycaster, intersects) {
    const geometry = this.geometry;
    const matrixWorld = this.matrixWorld;
    const threshold = raycaster.params.Line.threshold;
    const drawRange = geometry.drawRange;
    if (geometry.boundingSphere === null) geometry.computeBoundingSphere();
    _sphere$1.copy(geometry.boundingSphere);
    _sphere$1.applyMatrix4(matrixWorld);
    _sphere$1.radius += threshold;
    if (raycaster.ray.intersectsSphere(_sphere$1) === false) return;
    _inverseMatrix$1.copy(matrixWorld).invert();
    _ray$1.copy(raycaster.ray).applyMatrix4(_inverseMatrix$1);
    const localThreshold = threshold / matrixWorld.getMaxScaleOnAxis();
    const localThresholdSq = localThreshold * localThreshold;
    const step = this.isLineSegments ? 2 : 1;
    const index = geometry.index;
    const attributes = geometry.attributes;
    const positionAttribute = attributes.position;
    if (index !== null) {
      const start = Math.max(0, drawRange.start);
      const end = Math.min(index.count, drawRange.start + drawRange.count);
      for (let i = start, l = end - 1; i < l; i += step) {
        const a = index.getX(i);
        const b = index.getX(i + 1);
        const intersect = checkIntersection(this, raycaster, _ray$1, localThresholdSq, a, b, i);
        if (intersect) {
          intersects.push(intersect);
        }
      }
      if (this.isLineLoop) {
        const a = index.getX(end - 1);
        const b = index.getX(start);
        const intersect = checkIntersection(this, raycaster, _ray$1, localThresholdSq, a, b, end - 1);
        if (intersect) {
          intersects.push(intersect);
        }
      }
    } else {
      const start = Math.max(0, drawRange.start);
      const end = Math.min(positionAttribute.count, drawRange.start + drawRange.count);
      for (let i = start, l = end - 1; i < l; i += step) {
        const intersect = checkIntersection(this, raycaster, _ray$1, localThresholdSq, i, i + 1, i);
        if (intersect) {
          intersects.push(intersect);
        }
      }
      if (this.isLineLoop) {
        const intersect = checkIntersection(this, raycaster, _ray$1, localThresholdSq, end - 1, start, end - 1);
        if (intersect) {
          intersects.push(intersect);
        }
      }
    }
  }
  /**
   * Sets the values of {@link Line#morphTargetDictionary} and {@link Line#morphTargetInfluences}
   * to make sure existing morph targets can influence this 3D object.
   */
  updateMorphTargets() {
    const geometry = this.geometry;
    const morphAttributes = geometry.morphAttributes;
    const keys = Object.keys(morphAttributes);
    if (keys.length > 0) {
      const morphAttribute = morphAttributes[keys[0]];
      if (morphAttribute !== void 0) {
        this.morphTargetInfluences = [];
        this.morphTargetDictionary = {};
        for (let m = 0, ml = morphAttribute.length; m < ml; m++) {
          const name = morphAttribute[m].name || String(m);
          this.morphTargetInfluences.push(0);
          this.morphTargetDictionary[name] = m;
        }
      }
    }
  }
};
function checkIntersection(object, raycaster, ray, thresholdSq, a, b, i) {
  const positionAttribute = object.geometry.attributes.position;
  _vStart.fromBufferAttribute(positionAttribute, a);
  _vEnd.fromBufferAttribute(positionAttribute, b);
  const distSq = ray.distanceSqToSegment(_vStart, _vEnd, _intersectPointOnRay, _intersectPointOnSegment);
  if (distSq > thresholdSq) return;
  _intersectPointOnRay.applyMatrix4(object.matrixWorld);
  const distance = raycaster.ray.origin.distanceTo(_intersectPointOnRay);
  if (distance < raycaster.near || distance > raycaster.far) return;
  return {
    distance,
    // What do we want? intersection point on the ray or on the segment??
    // point: raycaster.ray.at( distance ),
    point: _intersectPointOnSegment.clone().applyMatrix4(object.matrixWorld),
    index: i,
    face: null,
    faceIndex: null,
    barycoord: null,
    object
  };
}
var _start = /* @__PURE__ */ new Vector3();
var _end = /* @__PURE__ */ new Vector3();
var LineSegments = class extends Line {
  /**
   * Constructs a new line segments.
   *
   * @param {BufferGeometry} [geometry] - The line geometry.
   * @param {Material|Array<Material>} [material] - The line material.
   */
  constructor(geometry, material) {
    super(geometry, material);
    this.isLineSegments = true;
    this.type = "LineSegments";
  }
  computeLineDistances() {
    const geometry = this.geometry;
    if (geometry.index === null) {
      const positionAttribute = geometry.attributes.position;
      const lineDistances = [];
      for (let i = 0, l = positionAttribute.count; i < l; i += 2) {
        _start.fromBufferAttribute(positionAttribute, i);
        _end.fromBufferAttribute(positionAttribute, i + 1);
        lineDistances[i] = i === 0 ? 0 : lineDistances[i - 1];
        lineDistances[i + 1] = lineDistances[i] + _start.distanceTo(_end);
      }
      geometry.setAttribute("lineDistance", new Float32BufferAttribute(lineDistances, 1));
    } else {
      warn("LineSegments.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");
    }
    return this;
  }
};
var BoxGeometry = class _BoxGeometry extends BufferGeometry {
  /**
   * Constructs a new box geometry.
   *
   * @param {number} [width=1] - The width. That is, the length of the edges parallel to the X axis.
   * @param {number} [height=1] - The height. That is, the length of the edges parallel to the Y axis.
   * @param {number} [depth=1] - The depth. That is, the length of the edges parallel to the Z axis.
   * @param {number} [widthSegments=1] - Number of segmented rectangular faces along the width of the sides.
   * @param {number} [heightSegments=1] - Number of segmented rectangular faces along the height of the sides.
   * @param {number} [depthSegments=1] - Number of segmented rectangular faces along the depth of the sides.
   */
  constructor(width = 1, height = 1, depth = 1, widthSegments = 1, heightSegments = 1, depthSegments = 1) {
    super();
    this.type = "BoxGeometry";
    this.parameters = {
      width,
      height,
      depth,
      widthSegments,
      heightSegments,
      depthSegments
    };
    const scope = this;
    widthSegments = Math.floor(widthSegments);
    heightSegments = Math.floor(heightSegments);
    depthSegments = Math.floor(depthSegments);
    const indices = [];
    const vertices = [];
    const normals = [];
    const uvs = [];
    let numberOfVertices = 0;
    let groupStart = 0;
    buildPlane("z", "y", "x", -1, -1, depth, height, width, depthSegments, heightSegments, 0);
    buildPlane("z", "y", "x", 1, -1, depth, height, -width, depthSegments, heightSegments, 1);
    buildPlane("x", "z", "y", 1, 1, width, depth, height, widthSegments, depthSegments, 2);
    buildPlane("x", "z", "y", 1, -1, width, depth, -height, widthSegments, depthSegments, 3);
    buildPlane("x", "y", "z", 1, -1, width, height, depth, widthSegments, heightSegments, 4);
    buildPlane("x", "y", "z", -1, -1, width, height, -depth, widthSegments, heightSegments, 5);
    this.setIndex(indices);
    this.setAttribute("position", new Float32BufferAttribute(vertices, 3));
    this.setAttribute("normal", new Float32BufferAttribute(normals, 3));
    this.setAttribute("uv", new Float32BufferAttribute(uvs, 2));
    function buildPlane(u, v, w, udir, vdir, width2, height2, depth2, gridX, gridY, materialIndex) {
      const segmentWidth = width2 / gridX;
      const segmentHeight = height2 / gridY;
      const widthHalf = width2 / 2;
      const heightHalf = height2 / 2;
      const depthHalf = depth2 / 2;
      const gridX1 = gridX + 1;
      const gridY1 = gridY + 1;
      let vertexCounter = 0;
      let groupCount = 0;
      const vector = new Vector3();
      for (let iy = 0; iy < gridY1; iy++) {
        const y = iy * segmentHeight - heightHalf;
        for (let ix = 0; ix < gridX1; ix++) {
          const x = ix * segmentWidth - widthHalf;
          vector[u] = x * udir;
          vector[v] = y * vdir;
          vector[w] = depthHalf;
          vertices.push(vector.x, vector.y, vector.z);
          vector[u] = 0;
          vector[v] = 0;
          vector[w] = depth2 > 0 ? 1 : -1;
          normals.push(vector.x, vector.y, vector.z);
          uvs.push(ix / gridX);
          uvs.push(1 - iy / gridY);
          vertexCounter += 1;
        }
      }
      for (let iy = 0; iy < gridY; iy++) {
        for (let ix = 0; ix < gridX; ix++) {
          const a = numberOfVertices + ix + gridX1 * iy;
          const b = numberOfVertices + ix + gridX1 * (iy + 1);
          const c = numberOfVertices + (ix + 1) + gridX1 * (iy + 1);
          const d = numberOfVertices + (ix + 1) + gridX1 * iy;
          indices.push(a, b, d);
          indices.push(b, c, d);
          groupCount += 6;
        }
      }
      scope.addGroup(groupStart, groupCount, materialIndex);
      groupStart += groupCount;
      numberOfVertices += vertexCounter;
    }
  }
  copy(source) {
    super.copy(source);
    this.parameters = Object.assign({}, source.parameters);
    return this;
  }
  /**
   * Factory method for creating an instance of this class from the given
   * JSON object.
   *
   * @param {Object} data - A JSON object representing the serialized geometry.
   * @return {BoxGeometry} A new instance.
   */
  static fromJSON(data) {
    return new _BoxGeometry(data.width, data.height, data.depth, data.widthSegments, data.heightSegments, data.depthSegments);
  }
};
var CylinderGeometry = class _CylinderGeometry extends BufferGeometry {
  /**
   * Constructs a new cylinder geometry.
   *
   * @param {number} [radiusTop=1] - Radius of the cylinder at the top.
   * @param {number} [radiusBottom=1] - Radius of the cylinder at the bottom.
   * @param {number} [height=1] - Height of the cylinder.
   * @param {number} [radialSegments=32] - Number of segmented faces around the circumference of the cylinder.
   * @param {number} [heightSegments=1] - Number of rows of faces along the height of the cylinder.
   * @param {boolean} [openEnded=false] - Whether the base of the cylinder is open or capped.
   * @param {number} [thetaStart=0] - Start angle for first segment, in radians.
   * @param {number} [thetaLength=Math.PI*2] - The central angle, often called theta, of the circular sector, in radians.
   * The default value results in a complete cylinder.
   */
  constructor(radiusTop = 1, radiusBottom = 1, height = 1, radialSegments = 32, heightSegments = 1, openEnded = false, thetaStart = 0, thetaLength = Math.PI * 2) {
    super();
    this.type = "CylinderGeometry";
    this.parameters = {
      radiusTop,
      radiusBottom,
      height,
      radialSegments,
      heightSegments,
      openEnded,
      thetaStart,
      thetaLength
    };
    const scope = this;
    radialSegments = Math.floor(radialSegments);
    heightSegments = Math.floor(heightSegments);
    const indices = [];
    const vertices = [];
    const normals = [];
    const uvs = [];
    let index = 0;
    const indexArray = [];
    const halfHeight = height / 2;
    let groupStart = 0;
    generateTorso();
    if (openEnded === false) {
      if (radiusTop > 0) generateCap(true);
      if (radiusBottom > 0) generateCap(false);
    }
    this.setIndex(indices);
    this.setAttribute("position", new Float32BufferAttribute(vertices, 3));
    this.setAttribute("normal", new Float32BufferAttribute(normals, 3));
    this.setAttribute("uv", new Float32BufferAttribute(uvs, 2));
    function generateTorso() {
      const normal = new Vector3();
      const vertex = new Vector3();
      let groupCount = 0;
      const slope = (radiusBottom - radiusTop) / height;
      for (let y = 0; y <= heightSegments; y++) {
        const indexRow = [];
        const v = y / heightSegments;
        const radius = v * (radiusBottom - radiusTop) + radiusTop;
        for (let x = 0; x <= radialSegments; x++) {
          const u = x / radialSegments;
          const theta = u * thetaLength + thetaStart;
          const sinTheta = Math.sin(theta);
          const cosTheta = Math.cos(theta);
          vertex.x = radius * sinTheta;
          vertex.y = -v * height + halfHeight;
          vertex.z = radius * cosTheta;
          vertices.push(vertex.x, vertex.y, vertex.z);
          normal.set(sinTheta, slope, cosTheta).normalize();
          normals.push(normal.x, normal.y, normal.z);
          uvs.push(u, 1 - v);
          indexRow.push(index++);
        }
        indexArray.push(indexRow);
      }
      for (let x = 0; x < radialSegments; x++) {
        for (let y = 0; y < heightSegments; y++) {
          const a = indexArray[y][x];
          const b = indexArray[y + 1][x];
          const c = indexArray[y + 1][x + 1];
          const d = indexArray[y][x + 1];
          if (radiusTop > 0 || y !== 0) {
            indices.push(a, b, d);
            groupCount += 3;
          }
          if (radiusBottom > 0 || y !== heightSegments - 1) {
            indices.push(b, c, d);
            groupCount += 3;
          }
        }
      }
      scope.addGroup(groupStart, groupCount, 0);
      groupStart += groupCount;
    }
    function generateCap(top) {
      const centerIndexStart = index;
      const uv = new Vector2();
      const vertex = new Vector3();
      let groupCount = 0;
      const radius = top === true ? radiusTop : radiusBottom;
      const sign = top === true ? 1 : -1;
      for (let x = 1; x <= radialSegments; x++) {
        vertices.push(0, halfHeight * sign, 0);
        normals.push(0, sign, 0);
        uvs.push(0.5, 0.5);
        index++;
      }
      const centerIndexEnd = index;
      for (let x = 0; x <= radialSegments; x++) {
        const u = x / radialSegments;
        const theta = u * thetaLength + thetaStart;
        const cosTheta = Math.cos(theta);
        const sinTheta = Math.sin(theta);
        vertex.x = radius * sinTheta;
        vertex.y = halfHeight * sign;
        vertex.z = radius * cosTheta;
        vertices.push(vertex.x, vertex.y, vertex.z);
        normals.push(0, sign, 0);
        uv.x = cosTheta * 0.5 + 0.5;
        uv.y = sinTheta * 0.5 * sign + 0.5;
        uvs.push(uv.x, uv.y);
        index++;
      }
      for (let x = 0; x < radialSegments; x++) {
        const c = centerIndexStart + x;
        const i = centerIndexEnd + x;
        if (top === true) {
          indices.push(i, i + 1, c);
        } else {
          indices.push(i + 1, i, c);
        }
        groupCount += 3;
      }
      scope.addGroup(groupStart, groupCount, top === true ? 1 : 2);
      groupStart += groupCount;
    }
  }
  copy(source) {
    super.copy(source);
    this.parameters = Object.assign({}, source.parameters);
    return this;
  }
  /**
   * Factory method for creating an instance of this class from the given
   * JSON object.
   *
   * @param {Object} data - A JSON object representing the serialized geometry.
   * @return {CylinderGeometry} A new instance.
   */
  static fromJSON(data) {
    return new _CylinderGeometry(data.radiusTop, data.radiusBottom, data.height, data.radialSegments, data.heightSegments, data.openEnded, data.thetaStart, data.thetaLength);
  }
};
var SphereGeometry = class _SphereGeometry extends BufferGeometry {
  /**
   * Constructs a new sphere geometry.
   *
   * @param {number} [radius=1] - The sphere radius.
   * @param {number} [widthSegments=32] - The number of horizontal segments. Minimum value is `3`.
   * @param {number} [heightSegments=16] - The number of vertical segments. Minimum value is `2`.
   * @param {number} [phiStart=0] - The horizontal starting angle in radians.
   * @param {number} [phiLength=Math.PI*2] - The horizontal sweep angle size.
   * @param {number} [thetaStart=0] - The vertical starting angle in radians.
   * @param {number} [thetaLength=Math.PI] - The vertical sweep angle size.
   */
  constructor(radius = 1, widthSegments = 32, heightSegments = 16, phiStart = 0, phiLength = Math.PI * 2, thetaStart = 0, thetaLength = Math.PI) {
    super();
    this.type = "SphereGeometry";
    this.parameters = {
      radius,
      widthSegments,
      heightSegments,
      phiStart,
      phiLength,
      thetaStart,
      thetaLength
    };
    widthSegments = Math.max(3, Math.floor(widthSegments));
    heightSegments = Math.max(2, Math.floor(heightSegments));
    const thetaEnd = Math.min(thetaStart + thetaLength, Math.PI);
    let index = 0;
    const grid = [];
    const vertex = new Vector3();
    const normal = new Vector3();
    const indices = [];
    const vertices = [];
    const normals = [];
    const uvs = [];
    for (let iy = 0; iy <= heightSegments; iy++) {
      const verticesRow = [];
      const v = iy / heightSegments;
      const theta = thetaStart + v * thetaLength;
      const y = radius * Math.cos(theta);
      const ringRadius = Math.sqrt(radius * radius - y * y);
      let uOffset = 0;
      if (iy === 0 && thetaStart === 0) {
        uOffset = 0.5 / widthSegments;
      } else if (iy === heightSegments && thetaEnd === Math.PI) {
        uOffset = -0.5 / widthSegments;
      }
      for (let ix = 0; ix <= widthSegments; ix++) {
        const u = ix / widthSegments;
        const phi = phiStart + u * phiLength;
        vertex.x = -ringRadius * Math.cos(phi);
        vertex.y = y;
        vertex.z = ringRadius * Math.sin(phi);
        vertices.push(vertex.x, vertex.y, vertex.z);
        normal.copy(vertex).normalize();
        normals.push(normal.x, normal.y, normal.z);
        uvs.push(u + uOffset, 1 - v);
        verticesRow.push(index++);
      }
      grid.push(verticesRow);
    }
    for (let iy = 0; iy < heightSegments; iy++) {
      for (let ix = 0; ix < widthSegments; ix++) {
        const a = grid[iy][ix + 1];
        const b = grid[iy][ix];
        const c = grid[iy + 1][ix];
        const d = grid[iy + 1][ix + 1];
        if (iy !== 0 || thetaStart > 0) indices.push(a, b, d);
        if (iy !== heightSegments - 1 || thetaEnd < Math.PI) indices.push(b, c, d);
      }
    }
    this.setIndex(indices);
    this.setAttribute("position", new Float32BufferAttribute(vertices, 3));
    this.setAttribute("normal", new Float32BufferAttribute(normals, 3));
    this.setAttribute("uv", new Float32BufferAttribute(uvs, 2));
  }
  copy(source) {
    super.copy(source);
    this.parameters = Object.assign({}, source.parameters);
    return this;
  }
  /**
   * Factory method for creating an instance of this class from the given
   * JSON object.
   *
   * @param {Object} data - A JSON object representing the serialized geometry.
   * @return {SphereGeometry} A new instance.
   */
  static fromJSON(data) {
    return new _SphereGeometry(data.radius, data.widthSegments, data.heightSegments, data.phiStart, data.phiLength, data.thetaStart, data.thetaLength);
  }
};
var TorusGeometry = class _TorusGeometry extends BufferGeometry {
  /**
   * Constructs a new torus geometry.
   *
   * @param {number} [radius=1] - Radius of the torus, from the center of the torus to the center of the tube.
   * @param {number} [tube=0.4] - Radius of the tube. Must be smaller than `radius`.
   * @param {number} [radialSegments=12] - The number of radial segments.
   * @param {number} [tubularSegments=48] - The number of tubular segments.
   * @param {number} [arc=Math.PI*2] - Central angle in radians.
   * @param {number} [thetaStart=0] - Start angle of the sweep around the tube's cross-section, in radians.
   * @param {number} [thetaLength=Math.PI*2] - Central angle of the sweep around the tube's cross-section, in radians.
   * The default value results in a closed tube.
   */
  constructor(radius = 1, tube2 = 0.4, radialSegments = 12, tubularSegments = 48, arc = Math.PI * 2, thetaStart = 0, thetaLength = Math.PI * 2) {
    super();
    this.type = "TorusGeometry";
    this.parameters = {
      radius,
      tube: tube2,
      radialSegments,
      tubularSegments,
      arc,
      thetaStart,
      thetaLength
    };
    radialSegments = Math.floor(radialSegments);
    tubularSegments = Math.floor(tubularSegments);
    const indices = [];
    const vertices = [];
    const normals = [];
    const uvs = [];
    const center = new Vector3();
    const vertex = new Vector3();
    const normal = new Vector3();
    for (let j = 0; j <= radialSegments; j++) {
      const v = thetaStart + j / radialSegments * thetaLength;
      for (let i = 0; i <= tubularSegments; i++) {
        const u = i / tubularSegments * arc;
        vertex.x = (radius + tube2 * Math.cos(v)) * Math.cos(u);
        vertex.y = (radius + tube2 * Math.cos(v)) * Math.sin(u);
        vertex.z = tube2 * Math.sin(v);
        vertices.push(vertex.x, vertex.y, vertex.z);
        center.x = radius * Math.cos(u);
        center.y = radius * Math.sin(u);
        normal.subVectors(vertex, center).normalize();
        normals.push(normal.x, normal.y, normal.z);
        uvs.push(i / tubularSegments);
        uvs.push(j / radialSegments);
      }
    }
    for (let j = 1; j <= radialSegments; j++) {
      for (let i = 1; i <= tubularSegments; i++) {
        const a = (tubularSegments + 1) * j + i - 1;
        const b = (tubularSegments + 1) * (j - 1) + i - 1;
        const c = (tubularSegments + 1) * (j - 1) + i;
        const d = (tubularSegments + 1) * j + i;
        indices.push(a, b, d);
        indices.push(b, c, d);
      }
    }
    this.setIndex(indices);
    this.setAttribute("position", new Float32BufferAttribute(vertices, 3));
    this.setAttribute("normal", new Float32BufferAttribute(normals, 3));
    this.setAttribute("uv", new Float32BufferAttribute(uvs, 2));
  }
  copy(source) {
    super.copy(source);
    this.parameters = Object.assign({}, source.parameters);
    return this;
  }
  /**
   * Factory method for creating an instance of this class from the given
   * JSON object.
   *
   * @param {Object} data - A JSON object representing the serialized geometry.
   * @return {TorusGeometry} A new instance.
   */
  static fromJSON(data) {
    return new _TorusGeometry(data.radius, data.tube, data.radialSegments, data.tubularSegments, data.arc, data.thetaStart, data.thetaLength);
  }
};
function cloneUniforms(src) {
  const dst = {};
  for (const u in src) {
    dst[u] = {};
    for (const p in src[u]) {
      const property = src[u][p];
      if (isThreeObject(property)) {
        if (property.isRenderTargetTexture) {
          warn("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms().");
          dst[u][p] = null;
        } else {
          dst[u][p] = property.clone();
        }
      } else if (Array.isArray(property)) {
        if (isThreeObject(property[0])) {
          const clonedProperty = [];
          for (let i = 0, l = property.length; i < l; i++) {
            clonedProperty[i] = property[i].clone();
          }
          dst[u][p] = clonedProperty;
        } else {
          dst[u][p] = property.slice();
        }
      } else {
        dst[u][p] = property;
      }
    }
  }
  return dst;
}
function mergeUniforms(uniforms) {
  const merged = {};
  for (let u = 0; u < uniforms.length; u++) {
    const tmp = cloneUniforms(uniforms[u]);
    for (const p in tmp) {
      merged[p] = tmp[p];
    }
  }
  return merged;
}
function isThreeObject(property) {
  return property && (property.isColor || property.isMatrix3 || property.isMatrix4 || property.isVector2 || property.isVector3 || property.isVector4 || property.isTexture || property.isQuaternion);
}
var MeshStandardMaterial = class extends Material {
  /**
   * Constructs a new mesh standard material.
   *
   * @param {Object} [parameters] - An object with one or more properties
   * defining the material's appearance. Any property of the material
   * (including any property from inherited materials) can be passed
   * in here. Color values can be passed any type of value accepted
   * by {@link Color#set}.
   */
  constructor(parameters) {
    super();
    this.isMeshStandardMaterial = true;
    this.type = "MeshStandardMaterial";
    this.defines = { "STANDARD": "" };
    this.color = new Color(16777215);
    this.roughness = 1;
    this.metalness = 0;
    this.map = null;
    this.lightMap = null;
    this.lightMapIntensity = 1;
    this.aoMap = null;
    this.aoMapIntensity = 1;
    this.emissive = new Color(0);
    this.emissiveIntensity = 1;
    this.emissiveMap = null;
    this.bumpMap = null;
    this.bumpScale = 1;
    this.normalMap = null;
    this.normalMapType = TangentSpaceNormalMap;
    this.normalScale = new Vector2(1, 1);
    this.displacementMap = null;
    this.displacementScale = 1;
    this.displacementBias = 0;
    this.roughnessMap = null;
    this.metalnessMap = null;
    this.alphaMap = null;
    this.envMap = null;
    this.envMapRotation = new Euler();
    this.envMapIntensity = 1;
    this.wireframe = false;
    this.wireframeLinewidth = 1;
    this.wireframeLinecap = "round";
    this.wireframeLinejoin = "round";
    this.flatShading = false;
    this.fog = true;
    this.setValues(parameters);
  }
  copy(source) {
    super.copy(source);
    this.defines = { "STANDARD": "" };
    this.color.copy(source.color);
    this.roughness = source.roughness;
    this.metalness = source.metalness;
    this.map = source.map;
    this.lightMap = source.lightMap;
    this.lightMapIntensity = source.lightMapIntensity;
    this.aoMap = source.aoMap;
    this.aoMapIntensity = source.aoMapIntensity;
    this.emissive.copy(source.emissive);
    this.emissiveMap = source.emissiveMap;
    this.emissiveIntensity = source.emissiveIntensity;
    this.bumpMap = source.bumpMap;
    this.bumpScale = source.bumpScale;
    this.normalMap = source.normalMap;
    this.normalMapType = source.normalMapType;
    this.normalScale.copy(source.normalScale);
    this.displacementMap = source.displacementMap;
    this.displacementScale = source.displacementScale;
    this.displacementBias = source.displacementBias;
    this.roughnessMap = source.roughnessMap;
    this.metalnessMap = source.metalnessMap;
    this.alphaMap = source.alphaMap;
    this.envMap = source.envMap;
    this.envMapRotation.copy(source.envMapRotation);
    this.envMapIntensity = source.envMapIntensity;
    this.wireframe = source.wireframe;
    this.wireframeLinewidth = source.wireframeLinewidth;
    this.wireframeLinecap = source.wireframeLinecap;
    this.wireframeLinejoin = source.wireframeLinejoin;
    this.flatShading = source.flatShading;
    this.fog = source.fog;
    return this;
  }
};
function convertArray(array, type2) {
  if (!array || array.constructor === type2) return array;
  if (typeof type2.BYTES_PER_ELEMENT === "number") {
    return new type2(array);
  }
  return Array.prototype.slice.call(array);
}
function hasTangents(settings) {
  return settings !== void 0 && settings.inTangents !== void 0 && settings.outTangents !== void 0;
}
var Interpolant = class {
  /**
   * Constructs a new interpolant.
   *
   * @param {TypedArray} parameterPositions - The ascending parameter positions of the samples, e.g. keyframe times.
   * @param {TypedArray} sampleValues - The sample values.
   * @param {number} sampleSize - The sample size
   * @param {TypedArray} [resultBuffer] - The result buffer.
   */
  constructor(parameterPositions, sampleValues, sampleSize, resultBuffer) {
    this.parameterPositions = parameterPositions;
    this._cachedIndex = 0;
    this.resultBuffer = resultBuffer !== void 0 ? resultBuffer : new sampleValues.constructor(sampleSize);
    this.sampleValues = sampleValues;
    this.valueSize = sampleSize;
    this.settings = null;
    this.DefaultSettings_ = {};
  }
  /**
   * Evaluate the interpolant at position `t`.
   *
   * @param {number} t - The parameter position (e.g. time) at which to evaluate.
   * @return {TypedArray} The result buffer.
   */
  evaluate(t) {
    const pp = this.parameterPositions;
    let i1 = this._cachedIndex, t1 = pp[i1], t0 = pp[i1 - 1];
    validate_interval: {
      seek: {
        let right;
        linear_scan: {
          forward_scan: if (!(t < t1)) {
            for (let giveUpAt = i1 + 2; ; ) {
              if (t1 === void 0) {
                if (t < t0) break forward_scan;
                i1 = pp.length;
                this._cachedIndex = i1;
                return this.copySampleValue_(i1 - 1);
              }
              if (i1 === giveUpAt) break;
              t0 = t1;
              t1 = pp[++i1];
              if (t < t1) {
                break seek;
              }
            }
            right = pp.length;
            break linear_scan;
          }
          if (!(t >= t0)) {
            const t1global = pp[1];
            if (t < t1global) {
              i1 = 2;
              t0 = t1global;
            }
            for (let giveUpAt = i1 - 2; ; ) {
              if (t0 === void 0) {
                this._cachedIndex = 0;
                return this.copySampleValue_(0);
              }
              if (i1 === giveUpAt) break;
              t1 = t0;
              t0 = pp[--i1 - 1];
              if (t >= t0) {
                break seek;
              }
            }
            right = i1;
            i1 = 0;
            break linear_scan;
          }
          break validate_interval;
        }
        while (i1 < right) {
          const mid = i1 + right >>> 1;
          if (t < pp[mid]) {
            right = mid;
          } else {
            i1 = mid + 1;
          }
        }
        t1 = pp[i1];
        t0 = pp[i1 - 1];
        if (t0 === void 0) {
          this._cachedIndex = 0;
          return this.copySampleValue_(0);
        }
        if (t1 === void 0) {
          i1 = pp.length;
          this._cachedIndex = i1;
          return this.copySampleValue_(i1 - 1);
        }
      }
      this._cachedIndex = i1;
      this.intervalChanged_(i1, t0, t1);
    }
    return this.interpolate_(i1, t0, t, t1);
  }
  /**
   * Returns the interpolation settings.
   *
   * @return {Object} The interpolation settings.
   */
  getSettings_() {
    return this.settings || this.DefaultSettings_;
  }
  /**
   * Copies a sample value to the result buffer.
   *
   * @param {number} index - An index into the sample value buffer.
   * @return {TypedArray} The result buffer.
   */
  copySampleValue_(index) {
    const result = this.resultBuffer, values = this.sampleValues, stride = this.valueSize, offset = index * stride;
    for (let i = 0; i !== stride; ++i) {
      result[i] = values[offset + i];
    }
    return result;
  }
  /**
   * Interpolates between the samples at `i1 - 1` and `i1` and writes the result
   * to the result buffer.
   *
   * @abstract
   * @param {number} i1 - An index into the sample value buffer.
   * @param {number} t0 - The previous parameter position.
   * @param {number} t - The current parameter position.
   * @param {number} t1 - The next parameter position.
   * @return {TypedArray} The result buffer.
   */
  interpolate_() {
    throw new Error("THREE.Interpolant: Call to abstract method.");
  }
  /**
   * Optional method that is executed when the interval has changed.
   *
   * @param {number} i1 - An index into the sample value buffer.
   * @param {number} t0 - The previous parameter position.
   * @param {number} t1 - The next parameter position.
   */
  intervalChanged_() {
  }
};
var CubicInterpolant = class extends Interpolant {
  /**
   * Constructs a new cubic interpolant.
   *
   * @param {TypedArray} parameterPositions - The ascending parameter positions of the samples, e.g. keyframe times.
   * @param {TypedArray} sampleValues - The sample values.
   * @param {number} sampleSize - The sample size
   * @param {TypedArray} [resultBuffer] - The result buffer.
   */
  constructor(parameterPositions, sampleValues, sampleSize, resultBuffer) {
    super(parameterPositions, sampleValues, sampleSize, resultBuffer);
    this._weightPrev = -0;
    this._offsetPrev = -0;
    this._weightNext = -0;
    this._offsetNext = -0;
    this.DefaultSettings_ = {
      endingStart: ZeroCurvatureEnding,
      endingEnd: ZeroCurvatureEnding
    };
  }
  intervalChanged_(i1, t0, t1) {
    const pp = this.parameterPositions;
    let iPrev = i1 - 2, iNext = i1 + 1, tPrev = pp[iPrev], tNext = pp[iNext];
    if (tPrev === void 0) {
      switch (this.getSettings_().endingStart) {
        case ZeroSlopeEnding:
          iPrev = i1;
          tPrev = 2 * t0 - t1;
          break;
        case WrapAroundEnding:
          iPrev = pp.length - 2;
          tPrev = t0 + pp[iPrev] - pp[iPrev + 1];
          break;
        default:
          iPrev = i1;
          tPrev = t1;
      }
    }
    if (tNext === void 0) {
      switch (this.getSettings_().endingEnd) {
        case ZeroSlopeEnding:
          iNext = i1;
          tNext = 2 * t1 - t0;
          break;
        case WrapAroundEnding:
          iNext = 1;
          tNext = t1 + pp[1] - pp[0];
          break;
        default:
          iNext = i1 - 1;
          tNext = t0;
      }
    }
    const halfDt = (t1 - t0) * 0.5, stride = this.valueSize;
    this._weightPrev = halfDt / (t0 - tPrev);
    this._weightNext = halfDt / (tNext - t1);
    this._offsetPrev = iPrev * stride;
    this._offsetNext = iNext * stride;
  }
  interpolate_(i1, t0, t, t1) {
    const result = this.resultBuffer, values = this.sampleValues, stride = this.valueSize, o1 = i1 * stride, o0 = o1 - stride, oP = this._offsetPrev, oN = this._offsetNext, wP = this._weightPrev, wN = this._weightNext, p = (t - t0) / (t1 - t0), pp = p * p, ppp = pp * p;
    const sP = -wP * ppp + 2 * wP * pp - wP * p;
    const s0 = (1 + wP) * ppp + (-1.5 - 2 * wP) * pp + (-0.5 + wP) * p + 1;
    const s1 = (-1 - wN) * ppp + (1.5 + wN) * pp + 0.5 * p;
    const sN = wN * ppp - wN * pp;
    for (let i = 0; i !== stride; ++i) {
      result[i] = sP * values[oP + i] + s0 * values[o0 + i] + s1 * values[o1 + i] + sN * values[oN + i];
    }
    return result;
  }
};
var LinearInterpolant = class extends Interpolant {
  /**
   * Constructs a new linear interpolant.
   *
   * @param {TypedArray} parameterPositions - The ascending parameter positions of the samples, e.g. keyframe times.
   * @param {TypedArray} sampleValues - The sample values.
   * @param {number} sampleSize - The sample size
   * @param {TypedArray} [resultBuffer] - The result buffer.
   */
  constructor(parameterPositions, sampleValues, sampleSize, resultBuffer) {
    super(parameterPositions, sampleValues, sampleSize, resultBuffer);
  }
  interpolate_(i1, t0, t, t1) {
    const result = this.resultBuffer, values = this.sampleValues, stride = this.valueSize, offset1 = i1 * stride, offset0 = offset1 - stride, weight1 = (t - t0) / (t1 - t0), weight0 = 1 - weight1;
    for (let i = 0; i !== stride; ++i) {
      result[i] = values[offset0 + i] * weight0 + values[offset1 + i] * weight1;
    }
    return result;
  }
};
var DiscreteInterpolant = class extends Interpolant {
  /**
   * Constructs a new discrete interpolant.
   *
   * @param {TypedArray} parameterPositions - The ascending parameter positions of the samples, e.g. keyframe times.
   * @param {TypedArray} sampleValues - The sample values.
   * @param {number} sampleSize - The sample size
   * @param {TypedArray} [resultBuffer] - The result buffer.
   */
  constructor(parameterPositions, sampleValues, sampleSize, resultBuffer) {
    super(parameterPositions, sampleValues, sampleSize, resultBuffer);
  }
  interpolate_(i1) {
    return this.copySampleValue_(i1 - 1);
  }
};
var BezierInterpolant = class extends Interpolant {
  interpolate_(i1, t0, t, t1) {
    const result = this.resultBuffer;
    const values = this.sampleValues;
    const stride = this.valueSize;
    const offset1 = i1 * stride;
    const offset0 = offset1 - stride;
    const inTangents = this.inTangents;
    const outTangents = this.outTangents;
    if (!inTangents || !outTangents) {
      const weight1 = (t - t0) / (t1 - t0);
      const weight0 = 1 - weight1;
      for (let i = 0; i !== stride; ++i) {
        result[i] = values[offset0 + i] * weight0 + values[offset1 + i] * weight1;
      }
      return result;
    }
    const tangentStride = stride * 2;
    const i0 = i1 - 1;
    for (let i = 0; i !== stride; ++i) {
      const v0 = values[offset0 + i];
      const v1 = values[offset1 + i];
      const outTangentOffset = i0 * tangentStride + i * 2;
      const c0x = outTangents[outTangentOffset];
      const c0y = outTangents[outTangentOffset + 1];
      const inTangentOffset = i1 * tangentStride + i * 2;
      const c1x = inTangents[inTangentOffset];
      const c1y = inTangents[inTangentOffset + 1];
      const s = solveBezierParameter(t, t0, c0x, c1x, t1);
      result[i] = cubicBezier(s, v0, c0y, c1y, v1);
    }
    return result;
  }
};
function cubicBezier(s, p0, p1, p2, p3) {
  const k = 1 - s;
  return k * k * k * p0 + 3 * k * k * s * p1 + 3 * k * s * s * p2 + s * s * s * p3;
}
function cubicBezierSlope(s, p0, p1, p2, p3) {
  const k = 1 - s;
  return 3 * k * k * (p1 - p0) + 6 * k * s * (p2 - p1) + 3 * s * s * (p3 - p2);
}
function solveBezierParameter(x, x0, x1, x2, x3) {
  let s = (x - x0) / (x3 - x0);
  for (let i = 0; i < 8; i++) {
    const error2 = cubicBezier(s, x0, x1, x2, x3) - x;
    if (Math.abs(error2) < 1e-10) break;
    const slope = cubicBezierSlope(s, x0, x1, x2, x3);
    if (Math.abs(slope) < 1e-10) break;
    s = Math.max(0, Math.min(1, s - error2 / slope));
  }
  return s;
}
var KeyframeTrack = class {
  /**
   * Constructs a new keyframe track.
   *
   * @param {string} name - The keyframe track's name.
   * @param {Array<number>} times - A list of keyframe times.
   * @param {Array<number|string|boolean>} values - A list of keyframe values.
   * @param {(InterpolateLinear|InterpolateDiscrete|InterpolateSmooth|InterpolateBezier)} [interpolation] - The interpolation type.
   */
  constructor(name, times, values, interpolation) {
    if (name === void 0) throw new Error("THREE.KeyframeTrack: track name is undefined");
    if (times === void 0 || times.length === 0) throw new Error("THREE.KeyframeTrack: no keyframes in track named " + name);
    this.name = name;
    this.times = convertArray(times, this.TimeBufferType);
    this.values = convertArray(values, this.ValueBufferType);
    this.setInterpolation(interpolation || this.DefaultInterpolation);
  }
  /**
   * Converts the keyframe track to JSON.
   *
   * @static
   * @param {KeyframeTrack} track - The keyframe track to serialize.
   * @return {Object} The serialized keyframe track as JSON.
   */
  static toJSON(track) {
    const trackType = track.constructor;
    let json;
    if (trackType.toJSON !== this.toJSON) {
      json = trackType.toJSON(track);
    } else {
      json = {
        "name": track.name,
        "times": convertArray(track.times, Array),
        "values": convertArray(track.values, Array)
      };
      const interpolation = track.getInterpolation();
      if (interpolation !== track.DefaultInterpolation) {
        json.interpolation = interpolation;
      }
      if (hasTangents(track.settings)) {
        json.settings = {
          inTangents: convertArray(track.settings.inTangents, Array),
          outTangents: convertArray(track.settings.outTangents, Array)
        };
      }
    }
    json.type = track.ValueTypeName;
    return json;
  }
  /**
   * Factory method for creating a new discrete interpolant.
   *
   * @static
   * @param {TypedArray} [result] - The result buffer.
   * @return {DiscreteInterpolant} The new interpolant.
   */
  InterpolantFactoryMethodDiscrete(result) {
    return new DiscreteInterpolant(this.times, this.values, this.getValueSize(), result);
  }
  /**
   * Factory method for creating a new linear interpolant.
   *
   * @static
   * @param {TypedArray} [result] - The result buffer.
   * @return {LinearInterpolant} The new interpolant.
   */
  InterpolantFactoryMethodLinear(result) {
    return new LinearInterpolant(this.times, this.values, this.getValueSize(), result);
  }
  /**
   * Factory method for creating a new smooth interpolant.
   *
   * @static
   * @param {TypedArray} [result] - The result buffer.
   * @return {CubicInterpolant} The new interpolant.
   */
  InterpolantFactoryMethodSmooth(result) {
    return new CubicInterpolant(this.times, this.values, this.getValueSize(), result);
  }
  /**
   * Factory method for creating a new Bezier interpolant.
   *
   * The Bezier interpolant requires tangent data to be set via the `settings` property
   * on the track before creating the interpolant. The settings should contain:
   * - `inTangents`: Float32Array with [time, value] pairs per keyframe per component
   * - `outTangents`: Float32Array with [time, value] pairs per keyframe per component
   *
   * @static
   * @param {TypedArray} [result] - The result buffer.
   * @return {BezierInterpolant} The new interpolant.
   */
  InterpolantFactoryMethodBezier(result) {
    const interpolant = new BezierInterpolant(this.times, this.values, this.getValueSize(), result);
    if (this.settings) {
      interpolant.inTangents = this.settings.inTangents;
      interpolant.outTangents = this.settings.outTangents;
    }
    return interpolant;
  }
  /**
   * Defines the interpolation factor method for this keyframe track.
   *
   * @param {(InterpolateLinear|InterpolateDiscrete|InterpolateSmooth|InterpolateBezier)} interpolation - The interpolation type.
   * @return {KeyframeTrack} A reference to this keyframe track.
   */
  setInterpolation(interpolation) {
    let factoryMethod;
    switch (interpolation) {
      case InterpolateDiscrete:
        factoryMethod = this.InterpolantFactoryMethodDiscrete;
        break;
      case InterpolateLinear:
        factoryMethod = this.InterpolantFactoryMethodLinear;
        break;
      case InterpolateSmooth:
        factoryMethod = this.InterpolantFactoryMethodSmooth;
        break;
      case InterpolateBezier:
        factoryMethod = this.InterpolantFactoryMethodBezier;
        break;
    }
    if (factoryMethod === void 0) {
      const message = "unsupported interpolation for " + this.ValueTypeName + " keyframe track named " + this.name;
      if (this.createInterpolant === void 0) {
        if (interpolation !== this.DefaultInterpolation) {
          this.setInterpolation(this.DefaultInterpolation);
        } else {
          throw new Error(message);
        }
      }
      warn("KeyframeTrack:", message);
      return this;
    }
    this.createInterpolant = factoryMethod;
    return this;
  }
  /**
   * Returns the current interpolation type.
   *
   * @return {(InterpolateLinear|InterpolateDiscrete|InterpolateSmooth|InterpolateBezier)} The interpolation type.
   */
  getInterpolation() {
    switch (this.createInterpolant) {
      case this.InterpolantFactoryMethodDiscrete:
        return InterpolateDiscrete;
      case this.InterpolantFactoryMethodLinear:
        return InterpolateLinear;
      case this.InterpolantFactoryMethodSmooth:
        return InterpolateSmooth;
      case this.InterpolantFactoryMethodBezier:
        return InterpolateBezier;
    }
  }
  /**
   * Returns the value size.
   *
   * @return {number} The value size.
   */
  getValueSize() {
    return this.values.length / this.times.length;
  }
  /**
   * Moves all keyframes either forward or backward in time.
   *
   * @param {number} timeOffset - The offset to move the time values.
   * @return {KeyframeTrack} A reference to this keyframe track.
   */
  shift(timeOffset) {
    if (timeOffset !== 0) {
      const times = this.times;
      for (let i = 0, n = times.length; i !== n; ++i) {
        times[i] += timeOffset;
      }
      if (hasTangents(this.settings)) {
        shiftTangentTimes(this.settings.inTangents, timeOffset);
        shiftTangentTimes(this.settings.outTangents, timeOffset);
      }
    }
    return this;
  }
  /**
   * Scale all keyframe times by a factor (useful for frame - seconds conversions).
   *
   * @param {number} timeScale - The time scale.
   * @return {KeyframeTrack} A reference to this keyframe track.
   */
  scale(timeScale) {
    if (timeScale !== 1) {
      const times = this.times;
      for (let i = 0, n = times.length; i !== n; ++i) {
        times[i] *= timeScale;
      }
      if (hasTangents(this.settings)) {
        scaleTangentTimes(this.settings.inTangents, timeScale);
        scaleTangentTimes(this.settings.outTangents, timeScale);
      }
    }
    return this;
  }
  /**
   * Removes keyframes before and after animation without changing any values within the defined time range.
   *
   * Note: The method does not shift around keys to the start of the track time, because for interpolated
   * keys this will change their values
   *
   * @param {number} startTime - The start time.
   * @param {number} endTime - The end time.
   * @return {KeyframeTrack} A reference to this keyframe track.
   */
  trim(startTime, endTime) {
    const times = this.times, nKeys = times.length;
    let from = 0, to = nKeys - 1;
    while (from !== nKeys && times[from] < startTime) {
      ++from;
    }
    while (to !== -1 && times[to] > endTime) {
      --to;
    }
    ++to;
    if (from !== 0 || to !== nKeys) {
      if (from >= to) {
        to = Math.max(to, 1);
        from = to - 1;
      }
      const stride = this.getValueSize();
      this.times = times.slice(from, to);
      this.values = this.values.slice(from * stride, to * stride);
    }
    return this;
  }
  /**
   * Performs minimal validation on the keyframe track. Returns `true` if the values
   * are valid.
   *
   * @return {boolean} Whether the keyframes are valid or not.
   */
  validate() {
    let valid = true;
    const valueSize = this.getValueSize();
    if (valueSize - Math.floor(valueSize) !== 0) {
      error("KeyframeTrack: Invalid value size in track.", this);
      valid = false;
    }
    const times = this.times, values = this.values, nKeys = times.length;
    if (nKeys === 0) {
      error("KeyframeTrack: Track is empty.", this);
      valid = false;
    }
    let prevTime = null;
    for (let i = 0; i !== nKeys; i++) {
      const currTime = times[i];
      if (typeof currTime === "number" && isNaN(currTime)) {
        error("KeyframeTrack: Time is not a valid number.", this, i, currTime);
        valid = false;
        break;
      }
      if (prevTime !== null && prevTime > currTime) {
        error("KeyframeTrack: Out of order keys.", this, i, currTime, prevTime);
        valid = false;
        break;
      }
      prevTime = currTime;
    }
    if (values !== void 0) {
      if (isTypedArray(values)) {
        for (let i = 0, n = values.length; i !== n; ++i) {
          const value = values[i];
          if (isNaN(value)) {
            error("KeyframeTrack: Value is not a valid number.", this, i, value);
            valid = false;
            break;
          }
        }
      }
    }
    return valid;
  }
  /**
   * Optimizes this keyframe track by removing equivalent sequential keys (which are
   * common in morph target sequences).
   *
   * @return {KeyframeTrack} A reference to this keyframe track.
   */
  optimize() {
    const times = this.times.slice(), values = this.values.slice(), stride = this.getValueSize(), smoothInterpolation = this.getInterpolation() === InterpolateSmooth, lastIndex = times.length - 1;
    let writeIndex = 1;
    for (let i = 1; i < lastIndex; ++i) {
      let keep = false;
      const time = times[i];
      const timeNext = times[i + 1];
      if (time !== timeNext && (i !== 1 || time !== times[0])) {
        if (!smoothInterpolation) {
          const offset = i * stride, offsetP = offset - stride, offsetN = offset + stride;
          for (let j = 0; j !== stride; ++j) {
            const value = values[offset + j];
            if (value !== values[offsetP + j] || value !== values[offsetN + j]) {
              keep = true;
              break;
            }
          }
        } else {
          keep = true;
        }
      }
      if (keep) {
        if (i !== writeIndex) {
          times[writeIndex] = times[i];
          const readOffset = i * stride, writeOffset = writeIndex * stride;
          for (let j = 0; j !== stride; ++j) {
            values[writeOffset + j] = values[readOffset + j];
          }
        }
        ++writeIndex;
      }
    }
    if (lastIndex > 0) {
      times[writeIndex] = times[lastIndex];
      for (let readOffset = lastIndex * stride, writeOffset = writeIndex * stride, j = 0; j !== stride; ++j) {
        values[writeOffset + j] = values[readOffset + j];
      }
      ++writeIndex;
    }
    if (writeIndex !== times.length) {
      this.times = times.slice(0, writeIndex);
      this.values = values.slice(0, writeIndex * stride);
    } else {
      this.times = times;
      this.values = values;
    }
    return this;
  }
  /**
   * Returns a new keyframe track with copied values from this instance.
   *
   * @return {KeyframeTrack} A clone of this instance.
   */
  clone() {
    const times = this.times.slice();
    const values = this.values.slice();
    const TypedKeyframeTrack = this.constructor;
    const track = new TypedKeyframeTrack(this.name, times, values);
    track.createInterpolant = this.createInterpolant;
    if (hasTangents(this.settings)) {
      track.settings = {
        inTangents: this.settings.inTangents.slice(),
        outTangents: this.settings.outTangents.slice()
      };
    }
    return track;
  }
};
function shiftTangentTimes(tangents, timeOffset) {
  for (let i = 0, n = tangents.length; i !== n; i += 2) {
    tangents[i] += timeOffset;
  }
}
function scaleTangentTimes(tangents, timeScale) {
  for (let i = 0, n = tangents.length; i !== n; i += 2) {
    tangents[i] *= timeScale;
  }
}
KeyframeTrack.prototype.ValueTypeName = "";
KeyframeTrack.prototype.TimeBufferType = Float32Array;
KeyframeTrack.prototype.ValueBufferType = Float32Array;
KeyframeTrack.prototype.DefaultInterpolation = InterpolateLinear;
var BooleanKeyframeTrack = class extends KeyframeTrack {
  /**
   * Constructs a new boolean keyframe track.
   *
   * This keyframe track type has no `interpolation` parameter because the
   * interpolation is always discrete.
   *
   * @param {string} name - The keyframe track's name.
   * @param {Array<number>} times - A list of keyframe times.
   * @param {Array<boolean>} values - A list of keyframe values.
   */
  constructor(name, times, values) {
    super(name, times, values);
  }
};
BooleanKeyframeTrack.prototype.ValueTypeName = "bool";
BooleanKeyframeTrack.prototype.ValueBufferType = Array;
BooleanKeyframeTrack.prototype.DefaultInterpolation = InterpolateDiscrete;
BooleanKeyframeTrack.prototype.InterpolantFactoryMethodLinear = void 0;
BooleanKeyframeTrack.prototype.InterpolantFactoryMethodSmooth = void 0;
var ColorKeyframeTrack = class extends KeyframeTrack {
  /**
   * Constructs a new color keyframe track.
   *
   * @param {string} name - The keyframe track's name.
   * @param {Array<number>} times - A list of keyframe times.
   * @param {Array<number>} values - A list of keyframe values.
   * @param {(InterpolateLinear|InterpolateDiscrete|InterpolateSmooth|InterpolateBezier)} [interpolation] - The interpolation type.
   */
  constructor(name, times, values, interpolation) {
    super(name, times, values, interpolation);
  }
};
ColorKeyframeTrack.prototype.ValueTypeName = "color";
var NumberKeyframeTrack = class extends KeyframeTrack {
  /**
   * Constructs a new number keyframe track.
   *
   * @param {string} name - The keyframe track's name.
   * @param {Array<number>} times - A list of keyframe times.
   * @param {Array<number>} values - A list of keyframe values.
   * @param {(InterpolateLinear|InterpolateDiscrete|InterpolateSmooth|InterpolateBezier)} [interpolation] - The interpolation type.
   */
  constructor(name, times, values, interpolation) {
    super(name, times, values, interpolation);
  }
};
NumberKeyframeTrack.prototype.ValueTypeName = "number";
var QuaternionLinearInterpolant = class extends Interpolant {
  /**
   * Constructs a new SLERP interpolant.
   *
   * @param {TypedArray} parameterPositions - The ascending parameter positions of the samples, e.g. keyframe times.
   * @param {TypedArray} sampleValues - The sample values.
   * @param {number} sampleSize - The sample size
   * @param {TypedArray} [resultBuffer] - The result buffer.
   */
  constructor(parameterPositions, sampleValues, sampleSize, resultBuffer) {
    super(parameterPositions, sampleValues, sampleSize, resultBuffer);
  }
  interpolate_(i1, t0, t, t1) {
    const result = this.resultBuffer, values = this.sampleValues, stride = this.valueSize, alpha = (t - t0) / (t1 - t0);
    let offset = i1 * stride;
    for (let end = offset + stride; offset !== end; offset += 4) {
      Quaternion.slerpFlat(result, 0, values, offset - stride, values, offset, alpha);
    }
    return result;
  }
};
var QuaternionKeyframeTrack = class extends KeyframeTrack {
  /**
   * Constructs a new Quaternion keyframe track.
   *
   * @param {string} name - The keyframe track's name.
   * @param {Array<number>} times - A list of keyframe times.
   * @param {Array<number>} values - A list of keyframe values.
   * @param {(InterpolateLinear|InterpolateDiscrete)} [interpolation] - The interpolation type. `InterpolateSmooth` is not supported for quaternions.
   */
  constructor(name, times, values, interpolation) {
    super(name, times, values, interpolation);
  }
  /**
   * Overwritten so the method returns Quaternion based interpolant.
   *
   * @static
   * @param {TypedArray} [result] - The result buffer.
   * @return {QuaternionLinearInterpolant} The new interpolant.
   */
  InterpolantFactoryMethodLinear(result) {
    return new QuaternionLinearInterpolant(this.times, this.values, this.getValueSize(), result);
  }
};
QuaternionKeyframeTrack.prototype.ValueTypeName = "quaternion";
QuaternionKeyframeTrack.prototype.InterpolantFactoryMethodSmooth = void 0;
var StringKeyframeTrack = class extends KeyframeTrack {
  /**
   * Constructs a new string keyframe track.
   *
   * This keyframe track type has no `interpolation` parameter because the
   * interpolation is always discrete.
   *
   * @param {string} name - The keyframe track's name.
   * @param {Array<number>} times - A list of keyframe times.
   * @param {Array<string>} values - A list of keyframe values.
   */
  constructor(name, times, values) {
    super(name, times, values);
  }
};
StringKeyframeTrack.prototype.ValueTypeName = "string";
StringKeyframeTrack.prototype.ValueBufferType = Array;
StringKeyframeTrack.prototype.DefaultInterpolation = InterpolateDiscrete;
StringKeyframeTrack.prototype.InterpolantFactoryMethodLinear = void 0;
StringKeyframeTrack.prototype.InterpolantFactoryMethodSmooth = void 0;
var VectorKeyframeTrack = class extends KeyframeTrack {
  /**
   * Constructs a new vector keyframe track.
   *
   * @param {string} name - The keyframe track's name.
   * @param {Array<number>} times - A list of keyframe times.
   * @param {Array<number>} values - A list of keyframe values.
   * @param {(InterpolateLinear|InterpolateDiscrete|InterpolateSmooth|InterpolateBezier)} [interpolation] - The interpolation type.
   */
  constructor(name, times, values, interpolation) {
    super(name, times, values, interpolation);
  }
};
VectorKeyframeTrack.prototype.ValueTypeName = "vector";
var LoadingManager = class {
  /**
   * Constructs a new loading manager.
   *
   * @param {Function} [onLoad] - Executes when all items have been loaded.
   * @param {Function} [onProgress] - Executes when single items have been loaded. Receives `( url, itemsLoaded, itemsTotal )`.
   * @param {Function} [onError] - Executes when an error occurs. Receives the `url` of the item that failed.
   */
  constructor(onLoad, onProgress, onError) {
    const scope = this;
    let isLoading = false;
    let itemsLoaded = 0;
    let itemsTotal = 0;
    let urlModifier = void 0;
    const handlers = [];
    this.onStart = void 0;
    this.onLoad = onLoad;
    this.onProgress = onProgress;
    this.onError = onError;
    this._abortController = null;
    this.itemStart = function(url) {
      itemsTotal++;
      if (isLoading === false) {
        if (scope.onStart !== void 0) {
          scope.onStart(url, itemsLoaded, itemsTotal);
        }
      }
      isLoading = true;
    };
    this.itemEnd = function(url) {
      itemsLoaded++;
      if (scope.onProgress !== void 0) {
        scope.onProgress(url, itemsLoaded, itemsTotal);
      }
      if (itemsLoaded === itemsTotal) {
        isLoading = false;
        if (scope.onLoad !== void 0) {
          scope.onLoad();
        }
      }
    };
    this.itemError = function(url) {
      if (scope.onError !== void 0) {
        scope.onError(url);
      }
    };
    this.resolveURL = function(url) {
      url = url.normalize("NFC");
      if (urlModifier) {
        return urlModifier(url);
      }
      return url;
    };
    this.setURLModifier = function(transform) {
      urlModifier = transform;
      return this;
    };
    this.addHandler = function(regex, loader) {
      handlers.push(regex, loader);
      return this;
    };
    this.removeHandler = function(regex) {
      const index = handlers.indexOf(regex);
      if (index !== -1) {
        handlers.splice(index, 2);
      }
      return this;
    };
    this.getHandler = function(file) {
      for (let i = 0, l = handlers.length; i < l; i += 2) {
        const regex = handlers[i];
        const loader = handlers[i + 1];
        if (regex.global) regex.lastIndex = 0;
        if (regex.test(file)) {
          return loader;
        }
      }
      return null;
    };
    this.abort = function() {
      this.abortController.abort();
      this._abortController = null;
      return this;
    };
  }
  // TODO: Revert this back to a single member variable once this issue has been fixed
  // https://github.com/cloudflare/workerd/issues/3657
  /**
   * Used for aborting ongoing requests in loaders using this manager.
   *
   * @type {AbortController}
   */
  get abortController() {
    if (!this._abortController) {
      this._abortController = new AbortController();
    }
    return this._abortController;
  }
};
var DefaultLoadingManager = /* @__PURE__ */ new LoadingManager();
var Loader = class {
  /**
   * Constructs a new loader.
   *
   * @param {LoadingManager} [manager] - The loading manager.
   */
  constructor(manager) {
    this.manager = manager !== void 0 ? manager : DefaultLoadingManager;
    this.crossOrigin = "anonymous";
    this.withCredentials = false;
    this.path = "";
    this.resourcePath = "";
    this.requestHeader = {};
    this.priority = "auto";
    this.cache = "default";
    if (typeof __THREE_DEVTOOLS__ !== "undefined") {
      __THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe", { detail: this }));
    }
  }
  /**
   * This method needs to be implemented by all concrete loaders. It holds the
   * logic for loading assets from the backend.
   *
   * @abstract
   * @param {string} url - The path/URL of the file to be loaded.
   * @param {Function} onLoad - Executed when the loading process has been finished.
   * @param {onProgressCallback} [onProgress] - Executed while the loading is in progress.
   * @param {onErrorCallback} [onError] - Executed when errors occur.
   */
  load() {
  }
  /**
   * A async version of {@link Loader#load}.
   *
   * @param {string} url - The path/URL of the file to be loaded.
   * @param {onProgressCallback} [onProgress] - Executed while the loading is in progress.
   * @return {Promise} A Promise that resolves when the asset has been loaded.
   */
  loadAsync(url, onProgress) {
    const scope = this;
    return new Promise(function(resolve, reject) {
      scope.load(url, resolve, onProgress, reject);
    });
  }
  /**
   * This method needs to be implemented by all concrete loaders. It holds the
   * logic for parsing the asset into three.js entities.
   *
   * @abstract
   * @param {any} data - The data to parse.
   */
  parse() {
  }
  /**
   * Sets the `crossOrigin` String to implement CORS for loading the URL
   * from a different domain that allows CORS.
   *
   * @param {string} crossOrigin - The `crossOrigin` value.
   * @return {Loader} A reference to this instance.
   */
  setCrossOrigin(crossOrigin) {
    this.crossOrigin = crossOrigin;
    return this;
  }
  /**
   * Whether `fetch()` requests include credentials such as cookies, authorization
   * headers or TLS client certificates on cross-origin requests, see [Request.credentials](https://developer.mozilla.org/en-US/docs/Web/API/Request/credentials).
   *
   * Note: This setting has no effect if you are loading files locally or from the same domain.
   * Loaders using `HTMLImageElement` (e.g. {@link ImageLoader} or {@link TextureLoader}) ignore it,
   * use {@link Loader#setCrossOrigin} with `'use-credentials'` instead.
   *
   * @param {boolean} value - The `withCredentials` value.
   * @return {Loader} A reference to this instance.
   */
  setWithCredentials(value) {
    this.withCredentials = value;
    return this;
  }
  /**
   * Sets the base path for the asset.
   *
   * @param {string} path - The base path.
   * @return {Loader} A reference to this instance.
   */
  setPath(path) {
    this.path = path;
    return this;
  }
  /**
   * Sets the base path for dependent resources like textures.
   *
   * @param {string} resourcePath - The resource path.
   * @return {Loader} A reference to this instance.
   */
  setResourcePath(resourcePath) {
    this.resourcePath = resourcePath;
    return this;
  }
  /**
   * Sets the given request header.
   *
   * @param {Object} requestHeader - A [request header](https://developer.mozilla.org/en-US/docs/Glossary/Request_header)
   * for configuring the HTTP request.
   * @return {Loader} A reference to this instance.
   */
  setRequestHeader(requestHeader) {
    this.requestHeader = requestHeader;
    return this;
  }
  /**
   * Sets a browser scheduling hint. Browsers may ignore this hint.
   * Internally created loaders inherit it. Loaders supplied by the application
   * (for example decoder loaders or loading manager handlers) retain their own settings.
   *
   * @param {('high'|'low'|'auto')} value - The request priority hint.
   * @return {Loader} A reference to this instance.
   */
  setPriority(value) {
    this.priority = value;
    return this;
  }
  /**
   * Sets the HTTP cache mode for fetch requests. `no-cache` revalidates cached
   * responses; `no-store` bypasses the HTTP cache. This does not affect
   * {@link Cache} or image element requests.
   *
   * @param {('default'|'no-store'|'reload'|'no-cache'|'force-cache')} value - The HTTP cache mode.
   * @return {Loader} A reference to this instance.
   */
  setCache(value) {
    this.cache = value;
    return this;
  }
  /**
   * This method can be implemented in loaders for aborting ongoing requests.
   *
   * @abstract
   * @return {Loader} A reference to this instance.
   */
  abort() {
    return this;
  }
};
Loader.DEFAULT_MATERIAL_NAME = "__DEFAULT";
var Light = class extends Object3D {
  /**
   * Registers the node class that `WebGPURenderer` uses to shade lights of this type.
   *
   * @param {AnalyticLightNode.constructor} lightNodeClass - The light node class.
   */
  static registerNode(lightNodeClass) {
    this.prototype._lightNode = lightNodeClass;
  }
  /**
   * Constructs a new light.
   *
   * @param {(number|Color|string)} [color=0xffffff] - The light's color.
   * @param {number} [intensity=1] - The light's strength/intensity.
   */
  constructor(color, intensity = 1) {
    super();
    this.isLight = true;
    this.type = "Light";
    this.color = new Color(color);
    this.intensity = intensity;
  }
  copy(source, recursive) {
    super.copy(source, recursive);
    this.color.copy(source.color);
    this.intensity = source.intensity;
    return this;
  }
  toJSON(meta) {
    const data = super.toJSON(meta);
    data.object.color = this.color.getHex();
    data.object.intensity = this.intensity;
    return data;
  }
};
var _projScreenMatrix = /* @__PURE__ */ new Matrix4();
var _lightPositionWorld = /* @__PURE__ */ new Vector3();
var _lookTarget = /* @__PURE__ */ new Vector3();
var LightShadow = class {
  /**
   * Constructs a new light shadow.
   *
   * @param {Camera} camera - The light's view of the world.
   */
  constructor(camera) {
    this.camera = camera;
    this.intensity = 1;
    this.bias = 0;
    this.biasNode = null;
    this.filterNode = null;
    this.shadowNode = null;
    this.normalBias = 0;
    this.radius = 1;
    this.blurSamples = 8;
    this.mapSize = new Vector2(512, 512);
    this.mapType = UnsignedByteType;
    this.map = null;
    this.mapPass = null;
    this.matrix = new Matrix4();
    this.autoUpdate = true;
    this.needsUpdate = false;
    this._frustum = new Frustum();
    this._frameExtents = new Vector2(1, 1);
    this._viewportCount = 1;
    this._viewports = [
      new Vector4(0, 0, 1, 1)
    ];
  }
  /**
   * Used internally by the renderer to get the number of viewports that need
   * to be rendered for this shadow.
   *
   * @return {number} The viewport count.
   */
  getViewportCount() {
    return this._viewportCount;
  }
  /**
   * Used internally by the renderer to get the camera that renders the given viewport.
   *
   * @param {number} [viewportIndex=0] - The viewport index.
   * @return {Camera} The shadow camera.
   */
  getCamera() {
    return this.camera;
  }
  /**
   * Gets the shadow cameras frustum. Used internally by the renderer to cull objects.
   *
   * @return {Frustum} The shadow camera frustum.
   */
  getFrustum() {
    return this._frustum;
  }
  /**
   * Update the matrices for the camera and shadow, used internally by the renderer.
   *
   * @param {Light} light - The light for which the shadow is being rendered.
   */
  updateMatrices(light) {
    const shadowCamera = this.camera;
    _lightPositionWorld.setFromMatrixPosition(light.matrixWorld);
    shadowCamera.position.copy(_lightPositionWorld);
    _lookTarget.setFromMatrixPosition(light.target.matrixWorld);
    shadowCamera.lookAt(_lookTarget);
    shadowCamera.updateMatrixWorld();
    this._updateMatrix(shadowCamera, this.matrix, this._frustum);
  }
  /**
   * Updates a shadow projection matrix and its corresponding frustum.
   *
   * @private
   * @param {Camera} shadowCamera - The shadow camera.
   * @param {Matrix4} shadowMatrix - The target shadow matrix.
   * @param {Frustum} frustum - The target frustum.
   * @param {Vector4} [viewport] - The viewport within the shadow atlas.
   */
  _updateMatrix(shadowCamera, shadowMatrix, frustum, viewport) {
    _projScreenMatrix.multiplyMatrices(shadowCamera.projectionMatrix, shadowCamera.matrixWorldInverse);
    frustum.setFromProjectionMatrix(_projScreenMatrix, shadowCamera.coordinateSystem, shadowCamera.reversedDepth);
    const frameExtents = this._frameExtents;
    const scaleX = viewport ? viewport.z / frameExtents.x : 1;
    const scaleY = viewport ? viewport.w / frameExtents.y : 1;
    const offsetX = viewport ? viewport.x / frameExtents.x : 0;
    const offsetY = viewport ? viewport.y / frameExtents.y : 0;
    if (shadowCamera.coordinateSystem === WebGPUCoordinateSystem || shadowCamera.reversedDepth) {
      shadowMatrix.set(
        0.5 * scaleX,
        0,
        0,
        0.5 * scaleX + offsetX,
        0,
        0.5 * scaleY,
        0,
        0.5 * scaleY + offsetY,
        0,
        0,
        1,
        0,
        // Identity Z (preserving the correct [0, 1] range from the projection matrix)
        0,
        0,
        0,
        1
      );
    } else {
      shadowMatrix.set(
        0.5 * scaleX,
        0,
        0,
        0.5 * scaleX + offsetX,
        0,
        0.5 * scaleY,
        0,
        0.5 * scaleY + offsetY,
        0,
        0,
        0.5,
        0.5,
        0,
        0,
        0,
        1
      );
    }
    shadowMatrix.multiply(_projScreenMatrix);
  }
  /**
   * Returns a viewport definition for the given viewport index.
   *
   * @param {number} viewportIndex - The viewport index.
   * @return {Vector4} The viewport.
   */
  getViewport(viewportIndex) {
    return this._viewports[viewportIndex];
  }
  /**
   * Returns the frame extends.
   *
   * @return {Vector2} The frame extends.
   */
  getFrameExtents() {
    return this._frameExtents;
  }
  /**
   * Frees the GPU-related resources allocated by this instance. Call this
   * method whenever this instance is no longer used in your app.
   */
  dispose() {
    if (this.map) {
      this.map.dispose();
    }
    if (this.mapPass) {
      this.mapPass.dispose();
    }
  }
  /**
   * Copies the values of the given light shadow instance to this instance.
   *
   * @param {LightShadow} source - The light shadow to copy.
   * @return {LightShadow} A reference to this light shadow instance.
   */
  copy(source) {
    this.camera = source.camera.clone();
    this.intensity = source.intensity;
    this.bias = source.bias;
    this.radius = source.radius;
    this.autoUpdate = source.autoUpdate;
    this.needsUpdate = source.needsUpdate;
    this.normalBias = source.normalBias;
    this.blurSamples = source.blurSamples;
    this.mapSize.copy(source.mapSize);
    this.mapType = source.mapType;
    this.biasNode = source.biasNode;
    this.filterNode = source.filterNode;
    return this;
  }
  /**
   * Returns a new light shadow instance with copied values from this instance.
   *
   * @return {LightShadow} A clone of this instance.
   */
  clone() {
    return new this.constructor().copy(this);
  }
  /**
   * Serializes the light shadow into JSON.
   *
   * @return {Object} A JSON object representing the serialized light shadow.
   * @see {@link ObjectLoader#parse}
   */
  toJSON() {
    const object = {};
    object.intensity = this.intensity;
    object.bias = this.bias;
    object.normalBias = this.normalBias;
    object.radius = this.radius;
    object.autoUpdate = this.autoUpdate;
    object.blurSamples = this.blurSamples;
    object.mapSize = this.mapSize.toArray();
    object.mapType = this.mapType;
    object.camera = this.camera.toJSON(false).object;
    delete object.camera.matrix;
    return object;
  }
};
var _position$2 = /* @__PURE__ */ new Vector3();
var _quaternion$2 = /* @__PURE__ */ new Quaternion();
var _scale$2 = /* @__PURE__ */ new Vector3();
var Camera = class extends Object3D {
  /**
   * Constructs a new camera.
   */
  constructor() {
    super();
    this.isCamera = true;
    this.type = "Camera";
    this.matrixWorldInverse = new Matrix4();
    this.projectionMatrix = new Matrix4();
    this.projectionMatrixInverse = new Matrix4();
    this.coordinateSystem = WebGLCoordinateSystem;
    this._reversedDepth = false;
  }
  /**
   * The flag that indicates whether the camera uses a reversed depth buffer.
   *
   * @type {boolean}
   * @default false
   */
  get reversedDepth() {
    return this._reversedDepth;
  }
  copy(source, recursive) {
    super.copy(source, recursive);
    this.matrixWorldInverse.copy(source.matrixWorldInverse);
    this.projectionMatrix.copy(source.projectionMatrix);
    this.projectionMatrixInverse.copy(source.projectionMatrixInverse);
    this.coordinateSystem = source.coordinateSystem;
    return this;
  }
  /**
   * Returns a vector representing the ("look") direction of the 3D object in world space.
   *
   * This method is overwritten since cameras have a different forward vector compared to other
   * 3D objects. A camera looks down its local, negative z-axis by default.
   *
   * @param {Vector3} target - The target vector the result is stored to.
   * @return {Vector3} The 3D object's direction in world space.
   */
  getWorldDirection(target) {
    return super.getWorldDirection(target).negate();
  }
  updateMatrixWorld(force) {
    super.updateMatrixWorld(force);
    this.matrixWorld.decompose(_position$2, _quaternion$2, _scale$2);
    if (_scale$2.x === 1 && _scale$2.y === 1 && _scale$2.z === 1) {
      this.matrixWorldInverse.copy(this.matrixWorld).invert();
    } else {
      this.matrixWorldInverse.compose(_position$2, _quaternion$2, _scale$2.set(1, 1, 1)).invert();
    }
  }
  updateWorldMatrix(updateParents, updateChildren, force = false) {
    const updated = super.updateWorldMatrix(updateParents, updateChildren, force);
    this.matrixWorld.decompose(_position$2, _quaternion$2, _scale$2);
    if (_scale$2.x === 1 && _scale$2.y === 1 && _scale$2.z === 1) {
      this.matrixWorldInverse.copy(this.matrixWorld).invert();
    } else {
      this.matrixWorldInverse.compose(_position$2, _quaternion$2, _scale$2.set(1, 1, 1)).invert();
    }
    return updated;
  }
  clone() {
    return new this.constructor().copy(this);
  }
};
var OrthographicCamera = class extends Camera {
  /**
   * Constructs a new orthographic camera.
   *
   * @param {number} [left=-1] - The left plane of the camera's frustum.
   * @param {number} [right=1] - The right plane of the camera's frustum.
   * @param {number} [top=1] - The top plane of the camera's frustum.
   * @param {number} [bottom=-1] - The bottom plane of the camera's frustum.
   * @param {number} [near=0.1] - The camera's near plane.
   * @param {number} [far=2000] - The camera's far plane.
   */
  constructor(left = -1, right = 1, top = 1, bottom = -1, near = 0.1, far = 2e3) {
    super();
    this.isOrthographicCamera = true;
    this.type = "OrthographicCamera";
    this.zoom = 1;
    this.view = null;
    this.left = left;
    this.right = right;
    this.top = top;
    this.bottom = bottom;
    this.near = near;
    this.far = far;
    this.updateProjectionMatrix();
  }
  copy(source, recursive) {
    super.copy(source, recursive);
    this.left = source.left;
    this.right = source.right;
    this.top = source.top;
    this.bottom = source.bottom;
    this.near = source.near;
    this.far = source.far;
    this.zoom = source.zoom;
    this.view = source.view === null ? null : Object.assign({}, source.view);
    return this;
  }
  /**
   * Sets an offset in a larger frustum. This is useful for multi-window or
   * multi-monitor/multi-machine setups.
   *
   * @param {number} fullWidth - The full width of multiview setup.
   * @param {number} fullHeight - The full height of multiview setup.
   * @param {number} x - The horizontal offset of the subcamera.
   * @param {number} y - The vertical offset of the subcamera.
   * @param {number} width - The width of subcamera.
   * @param {number} height - The height of subcamera.
   * @see {@link PerspectiveCamera#setViewOffset}
   */
  setViewOffset(fullWidth, fullHeight, x, y, width, height) {
    if (this.view === null) {
      this.view = {
        enabled: true,
        fullWidth: 1,
        fullHeight: 1,
        offsetX: 0,
        offsetY: 0,
        width: 1,
        height: 1
      };
    }
    this.view.enabled = true;
    this.view.fullWidth = fullWidth;
    this.view.fullHeight = fullHeight;
    this.view.offsetX = x;
    this.view.offsetY = y;
    this.view.width = width;
    this.view.height = height;
    this.updateProjectionMatrix();
  }
  /**
   * Removes the view offset from the projection matrix.
   */
  clearViewOffset() {
    if (this.view !== null) {
      this.view.enabled = false;
    }
    this.updateProjectionMatrix();
  }
  /**
   * Updates the camera's projection matrix. Must be called after any change of
   * camera properties.
   */
  updateProjectionMatrix() {
    const dx = (this.right - this.left) / (2 * this.zoom);
    const dy = (this.top - this.bottom) / (2 * this.zoom);
    const cx = (this.right + this.left) / 2;
    const cy = (this.top + this.bottom) / 2;
    let left = cx - dx;
    let right = cx + dx;
    let top = cy + dy;
    let bottom = cy - dy;
    if (this.view !== null && this.view.enabled) {
      const scaleW = (this.right - this.left) / this.view.fullWidth / this.zoom;
      const scaleH = (this.top - this.bottom) / this.view.fullHeight / this.zoom;
      left += scaleW * this.view.offsetX;
      right = left + scaleW * this.view.width;
      top -= scaleH * this.view.offsetY;
      bottom = top - scaleH * this.view.height;
    }
    this.projectionMatrix.makeOrthographic(left, right, top, bottom, this.near, this.far, this.coordinateSystem, this.reversedDepth);
    this.projectionMatrixInverse.copy(this.projectionMatrix).invert();
  }
  toJSON(meta) {
    const data = super.toJSON(meta);
    data.object.zoom = this.zoom;
    data.object.left = this.left;
    data.object.right = this.right;
    data.object.top = this.top;
    data.object.bottom = this.bottom;
    data.object.near = this.near;
    data.object.far = this.far;
    if (this.view !== null) data.object.view = Object.assign({}, this.view);
    return data;
  }
};
var DirectionalLightShadow = class extends LightShadow {
  /**
   * Constructs a new directional light shadow.
   */
  constructor() {
    super(new OrthographicCamera(-5, 5, 5, -5, 0.5, 500));
    this.isDirectionalLightShadow = true;
  }
};
var DirectionalLight = class extends Light {
  /**
   * Constructs a new directional light.
   *
   * @param {(number|Color|string)} [color=0xffffff] - The light's color.
   * @param {number} [intensity=1] - The light's strength/intensity.
   */
  constructor(color, intensity) {
    super(color, intensity);
    this.isDirectionalLight = true;
    this.type = "DirectionalLight";
    this.position.copy(Object3D.DEFAULT_UP);
    this.updateMatrix();
    this.target = new Object3D();
    this.shadow = new DirectionalLightShadow();
  }
  dispose() {
    super.dispose();
    this.shadow.dispose();
  }
  copy(source, recursive) {
    super.copy(source, recursive);
    this.target = source.target.clone();
    this.shadow = source.shadow.clone();
    return this;
  }
  toJSON(meta) {
    const data = super.toJSON(meta);
    data.object.shadow = this.shadow.toJSON();
    data.object.target = this.target.uuid;
    return data;
  }
};
var _RESERVED_CHARS_RE = "\\[\\]\\.:\\/";
var _reservedRe = new RegExp("[" + _RESERVED_CHARS_RE + "]", "g");
var _wordChar = "[^" + _RESERVED_CHARS_RE + "]";
var _wordCharOrDot = "[^" + _RESERVED_CHARS_RE.replace("\\.", "") + "]";
var _directoryRe = /* @__PURE__ */ /((?:WC+[\/:])*)/.source.replace("WC", _wordChar);
var _nodeRe = /* @__PURE__ */ /(WCOD+)?/.source.replace("WCOD", _wordCharOrDot);
var _objectRe = /* @__PURE__ */ /(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC", _wordChar);
var _propertyRe = /* @__PURE__ */ /\.(WC+)(?:\[(.+)\])?/.source.replace("WC", _wordChar);
var _trackRe = new RegExp(
  "^" + _directoryRe + _nodeRe + _objectRe + _propertyRe + "$"
);
var _supportedObjectNames = ["material", "materials", "bones", "map"];
var _unsafeKeys = ["__proto__", "constructor", "prototype"];
var Composite = class {
  constructor(targetGroup, path, optionalParsedPath) {
    const parsedPath = optionalParsedPath || PropertyBinding.parseTrackName(path);
    this._targetGroup = targetGroup;
    this._bindings = targetGroup.subscribe_(path, parsedPath);
  }
  getValue(array, offset) {
    this.bind();
    const firstValidIndex = this._targetGroup.nCachedObjects_, binding = this._bindings[firstValidIndex];
    if (binding !== void 0) binding.getValue(array, offset);
  }
  setValue(array, offset) {
    const bindings = this._bindings;
    for (let i = this._targetGroup.nCachedObjects_, n = bindings.length; i !== n; ++i) {
      bindings[i].setValue(array, offset);
    }
  }
  bind() {
    const bindings = this._bindings;
    for (let i = this._targetGroup.nCachedObjects_, n = bindings.length; i !== n; ++i) {
      bindings[i].bind();
    }
  }
  unbind() {
    const bindings = this._bindings;
    for (let i = this._targetGroup.nCachedObjects_, n = bindings.length; i !== n; ++i) {
      bindings[i].unbind();
    }
  }
};
var PropertyBinding = class _PropertyBinding {
  /**
   * Constructs a new property binding.
   *
   * @param {Object} rootNode - The root node.
   * @param {string} path - The path.
   * @param {?Object} [parsedPath] - The parsed path.
   */
  constructor(rootNode, path, parsedPath) {
    this.path = path;
    this.parsedPath = parsedPath || _PropertyBinding.parseTrackName(path);
    this.node = _PropertyBinding.findNode(rootNode, this.parsedPath.nodeName);
    this.rootNode = rootNode;
    this.getValue = this._getValue_unbound;
    this.setValue = this._setValue_unbound;
  }
  /**
   * Factory method for creating a property binding from the given parameters.
   *
   * @static
   * @param {Object} root - The root node.
   * @param {string} path - The path.
   * @param {?Object} [parsedPath] - The parsed path.
   * @return {PropertyBinding|Composite} The created property binding or composite.
   */
  static create(root, path, parsedPath) {
    if (!(root && root.isAnimationObjectGroup)) {
      return new _PropertyBinding(root, path, parsedPath);
    } else {
      return new _PropertyBinding.Composite(root, path, parsedPath);
    }
  }
  /**
   * Replaces spaces with underscores and removes unsupported characters from
   * node names, to ensure compatibility with parseTrackName().
   *
   * @param {string} name - Node name to be sanitized.
   * @return {string} The sanitized node name.
   */
  static sanitizeNodeName(name) {
    return name.replace(/\s/g, "_").replace(_reservedRe, "");
  }
  /**
   * Parses the given track name (an object path to an animated property) and
   * returns an object with information about the path. Matches strings in the following forms:
   *
   * - nodeName.property
   * - nodeName.property[accessor]
   * - nodeName.material.property[accessor]
   * - uuid.property[accessor]
   * - uuid.objectName[objectIndex].propertyName[propertyIndex]
   * - parentName/nodeName.property
   * - parentName/parentName/nodeName.property[index]
   * - .bones[Armature.DEF_cog].position
   * - scene:helium_balloon_model:helium_balloon_model.position
   *
   * @static
   * @param {string} trackName - The track name to parse.
   * @return {Object} The parsed track name as an object.
   */
  static parseTrackName(trackName) {
    const matches = _trackRe.exec(trackName);
    if (matches === null) {
      throw new Error("THREE.PropertyBinding: Cannot parse trackName: " + trackName);
    }
    const results = {
      // directoryName: matches[ 1 ], // (tschw) currently unused
      nodeName: matches[2],
      objectName: matches[3],
      objectIndex: matches[4],
      propertyName: matches[5],
      // required
      propertyIndex: matches[6]
    };
    const lastDot = results.nodeName && results.nodeName.lastIndexOf(".");
    if (lastDot !== void 0 && lastDot !== -1) {
      const objectName = results.nodeName.substring(lastDot + 1);
      if (_supportedObjectNames.indexOf(objectName) !== -1) {
        results.nodeName = results.nodeName.substring(0, lastDot);
        results.objectName = objectName;
      }
    }
    if (results.propertyName === null || results.propertyName.length === 0) {
      throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: " + trackName);
    }
    return results;
  }
  /**
   * Searches for a node in the hierarchy of the given root object by the given
   * node name.
   *
   * @static
   * @param {Object} root - The root object.
   * @param {string|number} nodeName - The name of the node.
   * @return {?Object} The found node. Returns `null` if no object was found.
   */
  static findNode(root, nodeName) {
    if (nodeName === void 0 || nodeName === "" || nodeName === "." || nodeName === -1 || nodeName === root.name || nodeName === root.uuid) {
      return root;
    }
    if (root.skeleton) {
      const bone = root.skeleton.getBoneByName(nodeName);
      if (bone !== void 0) {
        return bone;
      }
    }
    if (root.children) {
      const searchNodeSubtree = function(children) {
        for (let i = 0; i < children.length; i++) {
          const childNode = children[i];
          if (childNode.name === nodeName || childNode.uuid === nodeName) {
            return childNode;
          }
          const result = searchNodeSubtree(childNode.children);
          if (result) return result;
        }
        return null;
      };
      const subTreeNode = searchNodeSubtree(root.children);
      if (subTreeNode) {
        return subTreeNode;
      }
    }
    return null;
  }
  // these are used to "bind" a nonexistent property
  _getValue_unavailable() {
  }
  _setValue_unavailable() {
  }
  // Getters
  _getValue_direct(buffer, offset) {
    buffer[offset] = this.targetObject[this.propertyName];
  }
  _getValue_array(buffer, offset) {
    const source = this.resolvedProperty;
    for (let i = 0, n = source.length; i !== n; ++i) {
      buffer[offset++] = source[i];
    }
  }
  _getValue_arrayElement(buffer, offset) {
    buffer[offset] = this.resolvedProperty[this.propertyIndex];
  }
  _getValue_toArray(buffer, offset) {
    this.resolvedProperty.toArray(buffer, offset);
  }
  // Direct
  _setValue_direct(buffer, offset) {
    this.targetObject[this.propertyName] = buffer[offset];
  }
  _setValue_direct_setNeedsUpdate(buffer, offset) {
    this.targetObject[this.propertyName] = buffer[offset];
    this.targetObject.needsUpdate = true;
  }
  _setValue_direct_setMatrixWorldNeedsUpdate(buffer, offset) {
    this.targetObject[this.propertyName] = buffer[offset];
    this.targetObject.matrixWorldNeedsUpdate = true;
  }
  // EntireArray
  _setValue_array(buffer, offset) {
    const dest = this.resolvedProperty;
    for (let i = 0, n = dest.length; i !== n; ++i) {
      dest[i] = buffer[offset++];
    }
  }
  _setValue_array_setNeedsUpdate(buffer, offset) {
    const dest = this.resolvedProperty;
    for (let i = 0, n = dest.length; i !== n; ++i) {
      dest[i] = buffer[offset++];
    }
    this.targetObject.needsUpdate = true;
  }
  _setValue_array_setMatrixWorldNeedsUpdate(buffer, offset) {
    const dest = this.resolvedProperty;
    for (let i = 0, n = dest.length; i !== n; ++i) {
      dest[i] = buffer[offset++];
    }
    this.targetObject.matrixWorldNeedsUpdate = true;
  }
  // ArrayElement
  _setValue_arrayElement(buffer, offset) {
    this.resolvedProperty[this.propertyIndex] = buffer[offset];
  }
  _setValue_arrayElement_setNeedsUpdate(buffer, offset) {
    this.resolvedProperty[this.propertyIndex] = buffer[offset];
    this.targetObject.needsUpdate = true;
  }
  _setValue_arrayElement_setMatrixWorldNeedsUpdate(buffer, offset) {
    this.resolvedProperty[this.propertyIndex] = buffer[offset];
    this.targetObject.matrixWorldNeedsUpdate = true;
  }
  // HasToFromArray
  _setValue_fromArray(buffer, offset) {
    this.resolvedProperty.fromArray(buffer, offset);
  }
  _setValue_fromArray_setNeedsUpdate(buffer, offset) {
    this.resolvedProperty.fromArray(buffer, offset);
    this.targetObject.needsUpdate = true;
  }
  _setValue_fromArray_setMatrixWorldNeedsUpdate(buffer, offset) {
    this.resolvedProperty.fromArray(buffer, offset);
    this.targetObject.matrixWorldNeedsUpdate = true;
  }
  _getValue_unbound(targetArray, offset) {
    this.bind();
    this.getValue(targetArray, offset);
  }
  _setValue_unbound(sourceArray, offset) {
    this.bind();
    this.setValue(sourceArray, offset);
  }
  /**
   * Creates a getter / setter pair for the property tracked by this binding.
   */
  bind() {
    let targetObject = this.node;
    const parsedPath = this.parsedPath;
    const objectName = parsedPath.objectName;
    const propertyName = parsedPath.propertyName;
    let propertyIndex = parsedPath.propertyIndex;
    if (!targetObject) {
      targetObject = _PropertyBinding.findNode(this.rootNode, parsedPath.nodeName);
      this.node = targetObject;
    }
    this.getValue = this._getValue_unavailable;
    this.setValue = this._setValue_unavailable;
    if (!targetObject) {
      warn("PropertyBinding: No target node found for track: " + this.path + ".");
      return;
    }
    if (_unsafeKeys.includes(objectName) || _unsafeKeys.includes(parsedPath.objectIndex) || _unsafeKeys.includes(propertyName) || _unsafeKeys.includes(propertyIndex)) {
      error("PropertyBinding: Can not bind to unsafe property for track: " + this.path + ".");
      return;
    }
    if (objectName) {
      let objectIndex = parsedPath.objectIndex;
      switch (objectName) {
        case "materials":
          if (!targetObject.material) {
            error("PropertyBinding: Can not bind to material as node does not have a material.", this);
            return;
          }
          if (!targetObject.material.materials) {
            error("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.", this);
            return;
          }
          targetObject = targetObject.material.materials;
          break;
        case "bones":
          if (!targetObject.skeleton) {
            error("PropertyBinding: Can not bind to bones as node does not have a skeleton.", this);
            return;
          }
          targetObject = targetObject.skeleton.bones;
          for (let i = 0; i < targetObject.length; i++) {
            if (targetObject[i].name === objectIndex) {
              objectIndex = i;
              break;
            }
          }
          break;
        case "map":
          if ("map" in targetObject) {
            targetObject = targetObject.map;
            break;
          }
          if (!targetObject.material) {
            error("PropertyBinding: Can not bind to material as node does not have a material.", this);
            return;
          }
          if (!targetObject.material.map) {
            error("PropertyBinding: Can not bind to material.map as node.material does not have a map.", this);
            return;
          }
          targetObject = targetObject.material.map;
          break;
        default:
          if (targetObject[objectName] === void 0) {
            error("PropertyBinding: Can not bind to objectName of node undefined.", this);
            return;
          }
          targetObject = targetObject[objectName];
      }
      if (objectIndex !== void 0) {
        if (targetObject[objectIndex] === void 0) {
          error("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.", this, targetObject);
          return;
        }
        targetObject = targetObject[objectIndex];
      }
    }
    const nodeProperty = targetObject[propertyName];
    if (nodeProperty === void 0) {
      const nodeName = parsedPath.nodeName;
      error("PropertyBinding: Trying to update property for track: " + nodeName + "." + propertyName + " but it wasn't found.", targetObject);
      return;
    }
    let versioning = this.Versioning.None;
    this.targetObject = targetObject;
    if (targetObject.isMaterial === true) {
      versioning = this.Versioning.NeedsUpdate;
    } else if (targetObject.isObject3D === true) {
      versioning = this.Versioning.MatrixWorldNeedsUpdate;
    }
    let bindingType = this.BindingType.Direct;
    if (propertyIndex !== void 0) {
      if (propertyName === "morphTargetInfluences") {
        if (!targetObject.geometry) {
          error("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.", this);
          return;
        }
        if (!targetObject.geometry.morphAttributes) {
          error("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.", this);
          return;
        }
        if (targetObject.morphTargetDictionary[propertyIndex] !== void 0) {
          propertyIndex = targetObject.morphTargetDictionary[propertyIndex];
        }
      }
      if (nodeProperty[propertyIndex] === void 0) {
        error("PropertyBinding: Trying to update property index for track: " + this.path + " but it wasn't found.", targetObject);
        return;
      }
      bindingType = this.BindingType.ArrayElement;
      this.resolvedProperty = nodeProperty;
      this.propertyIndex = propertyIndex;
    } else if (nodeProperty.fromArray !== void 0 && nodeProperty.toArray !== void 0) {
      bindingType = this.BindingType.HasFromToArray;
      this.resolvedProperty = nodeProperty;
    } else if (Array.isArray(nodeProperty)) {
      bindingType = this.BindingType.EntireArray;
      this.resolvedProperty = nodeProperty;
    } else {
      this.propertyName = propertyName;
    }
    this.getValue = this.GetterByBindingType[bindingType];
    this.setValue = this.SetterByBindingTypeAndVersioning[bindingType][versioning];
  }
  /**
   * Unbinds the property.
   */
  unbind() {
    this.node = null;
    this.getValue = this._getValue_unbound;
    this.setValue = this._setValue_unbound;
  }
};
PropertyBinding.Composite = Composite;
PropertyBinding.prototype.BindingType = {
  Direct: 0,
  EntireArray: 1,
  ArrayElement: 2,
  HasFromToArray: 3
};
PropertyBinding.prototype.Versioning = {
  None: 0,
  NeedsUpdate: 1,
  MatrixWorldNeedsUpdate: 2
};
PropertyBinding.prototype.GetterByBindingType = [
  PropertyBinding.prototype._getValue_direct,
  PropertyBinding.prototype._getValue_array,
  PropertyBinding.prototype._getValue_arrayElement,
  PropertyBinding.prototype._getValue_toArray
];
PropertyBinding.prototype.SetterByBindingTypeAndVersioning = [
  [
    // Direct
    PropertyBinding.prototype._setValue_direct,
    PropertyBinding.prototype._setValue_direct_setNeedsUpdate,
    PropertyBinding.prototype._setValue_direct_setMatrixWorldNeedsUpdate
  ],
  [
    // EntireArray
    PropertyBinding.prototype._setValue_array,
    PropertyBinding.prototype._setValue_array_setNeedsUpdate,
    PropertyBinding.prototype._setValue_array_setMatrixWorldNeedsUpdate
  ],
  [
    // ArrayElement
    PropertyBinding.prototype._setValue_arrayElement,
    PropertyBinding.prototype._setValue_arrayElement_setNeedsUpdate,
    PropertyBinding.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate
  ],
  [
    // HasToFromArray
    PropertyBinding.prototype._setValue_fromArray,
    PropertyBinding.prototype._setValue_fromArray_setNeedsUpdate,
    PropertyBinding.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate
  ]
];
var _controlInterpolantsResultBuffer = new Float32Array(1);
var Matrix2 = class {
  static {
    this.prototype.isMatrix2 = true;
  }
  /**
   * Constructs a new 2x2 matrix. The arguments are supposed to be
   * in row-major order. If no arguments are provided, the constructor
   * initializes the matrix as an identity matrix.
   *
   * @param {number} [n11] - 1-1 matrix element.
   * @param {number} [n12] - 1-2 matrix element.
   * @param {number} [n21] - 2-1 matrix element.
   * @param {number} [n22] - 2-2 matrix element.
   */
  constructor(n11, n12, n21, n22) {
    this.elements = [
      1,
      0,
      0,
      1
    ];
    if (n11 !== void 0) {
      this.set(n11, n12, n21, n22);
    }
  }
  /**
   * Sets this matrix to the 2x2 identity matrix.
   *
   * @return {Matrix2} A reference to this matrix.
   */
  identity() {
    this.set(
      1,
      0,
      0,
      1
    );
    return this;
  }
  /**
   * Sets the elements of the matrix from the given array.
   *
   * @param {Array<number>} array - The matrix elements in column-major order.
   * @param {number} [offset=0] - Index of the first element in the array.
   * @return {Matrix2} A reference to this matrix.
   */
  fromArray(array, offset = 0) {
    for (let i = 0; i < 4; i++) {
      this.elements[i] = array[i + offset];
    }
    return this;
  }
  /**
   * Sets the elements of the matrix.The arguments are supposed to be
   * in row-major order.
   *
   * @param {number} n11 - 1-1 matrix element.
   * @param {number} n12 - 1-2 matrix element.
   * @param {number} n21 - 2-1 matrix element.
   * @param {number} n22 - 2-2 matrix element.
   * @return {Matrix2} A reference to this matrix.
   */
  set(n11, n12, n21, n22) {
    const te = this.elements;
    te[0] = n11;
    te[2] = n12;
    te[1] = n21;
    te[3] = n22;
    return this;
  }
};
if (typeof __THREE_DEVTOOLS__ !== "undefined") {
  __THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register", { detail: {
    revision: REVISION
  } }));
}
if (typeof window !== "undefined") {
  if (window.__THREE__) {
    warn("WARNING: Multiple instances of Three.js being imported.");
  } else {
    window.__THREE__ = REVISION;
  }
}

// ../../../../../home/user/machine_vision-test/game/web/node_modules/three/build/three.module.js
var alphahash_fragment = "#ifdef USE_ALPHAHASH\n	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;\n#endif";
var alphahash_pars_fragment = "#ifdef USE_ALPHAHASH\n	const float ALPHA_HASH_SCALE = 0.05;\n	float hash2D( vec2 value ) {\n		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );\n	}\n	float hash3D( vec3 value ) {\n		return hash2D( vec2( hash2D( value.xy ), value.z ) );\n	}\n	float getAlphaHashThreshold( vec3 position ) {\n		float maxDeriv = max(\n			length( dFdx( position.xyz ) ),\n			length( dFdy( position.xyz ) )\n		);\n		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );\n		vec2 pixScales = vec2(\n			exp2( floor( log2( pixScale ) ) ),\n			exp2( ceil( log2( pixScale ) ) )\n		);\n		vec2 alpha = vec2(\n			hash3D( floor( pixScales.x * position.xyz ) ),\n			hash3D( floor( pixScales.y * position.xyz ) )\n		);\n		float lerpFactor = fract( log2( pixScale ) );\n		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;\n		float a = min( lerpFactor, 1.0 - lerpFactor );\n		vec3 cases = vec3(\n			x * x / ( 2.0 * a * ( 1.0 - a ) ),\n			( x - 0.5 * a ) / ( 1.0 - a ),\n			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )\n		);\n		float threshold = ( x < ( 1.0 - a ) )\n			? ( ( x < a ) ? cases.x : cases.y )\n			: cases.z;\n		return clamp( threshold , 1.0e-6, 1.0 );\n	}\n#endif";
var alphamap_fragment = "#ifdef USE_ALPHAMAP\n	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;\n#endif";
var alphamap_pars_fragment = "#ifdef USE_ALPHAMAP\n	uniform sampler2D alphaMap;\n#endif";
var alphatest_fragment = "#ifdef USE_ALPHATEST\n	#ifdef ALPHA_TO_COVERAGE\n	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );\n	if ( diffuseColor.a == 0.0 ) discard;\n	#else\n	if ( diffuseColor.a < alphaTest ) discard;\n	#endif\n#endif";
var alphatest_pars_fragment = "#ifdef USE_ALPHATEST\n	uniform float alphaTest;\n#endif";
var aomap_fragment = "#ifdef USE_AOMAP\n	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;\n	#if defined( STANDARD )\n		reflectedLight.indirectDiffuse *= computeMultiBounceOcclusion( ambientOcclusion, material.diffuseContribution );\n	#else\n		reflectedLight.indirectDiffuse *= ambientOcclusion;\n	#endif\n	#if defined( USE_CLEARCOAT ) \n		clearcoatSpecularIndirect *= computeSpecularOcclusion( saturate( dot( geometryClearcoatNormal, geometryViewDir ) ), ambientOcclusion, material.clearcoatRoughness );\n	#endif\n	#if defined( USE_SHEEN ) \n		sheenSpecularIndirect *= ambientOcclusion;\n	#endif\n	#if defined( STANDARD )\n		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );\n		float specularOcclusion = computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );\n		reflectedLight.indirectSpecular *= computeMultiBounceOcclusion( specularOcclusion, material.specularColorBlended );\n	#endif\n#endif";
var aomap_pars_fragment = "#ifdef USE_AOMAP\n	uniform sampler2D aoMap;\n	uniform float aoMapIntensity;\n#endif";
var batching_pars_vertex = "#ifdef USE_BATCHING\n	#if ! defined( GL_ANGLE_multi_draw )\n	#define gl_DrawID _gl_DrawID\n	uniform int _gl_DrawID;\n	#endif\n	uniform highp sampler2D batchingTexture;\n	uniform highp usampler2D batchingIdTexture;\n	mat4 getBatchingMatrix( const in float i ) {\n		int size = textureSize( batchingTexture, 0 ).x;\n		int j = int( i ) * 4;\n		int x = j % size;\n		int y = j / size;\n		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );\n		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );\n		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );\n		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );\n		return mat4( v1, v2, v3, v4 );\n	}\n	float getIndirectIndex( const in int i ) {\n		int size = textureSize( batchingIdTexture, 0 ).x;\n		int x = i % size;\n		int y = i / size;\n		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );\n	}\n#endif\n#ifdef USE_BATCHING_COLOR\n	uniform sampler2D batchingColorTexture;\n	vec4 getBatchingColor( const in float i ) {\n		int size = textureSize( batchingColorTexture, 0 ).x;\n		int j = int( i );\n		int x = j % size;\n		int y = j / size;\n		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );\n	}\n#endif";
var batching_vertex = "#ifdef USE_BATCHING\n	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );\n#endif";
var begin_vertex = "vec3 transformed = vec3( position );\n#ifdef USE_ALPHAHASH\n	vPosition = vec3( position );\n#endif";
var beginnormal_vertex = "vec3 objectNormal = vec3( normal );\n#ifdef USE_TANGENT\n	vec3 objectTangent = vec3( tangent.xyz );\n#endif";
var bsdfs = "float G_BlinnPhong_Implicit( ) {\n	return 0.25;\n}\nfloat D_BlinnPhong( const in float shininess, const in float dotNH ) {\n	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );\n}\nvec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {\n	vec3 halfDir = normalize( lightDir + viewDir );\n	float dotNH = saturate( dot( normal, halfDir ) );\n	float dotVH = saturate( dot( viewDir, halfDir ) );\n	vec3 F = F_Schlick( specularColor, 1.0, dotVH );\n	float G = G_BlinnPhong_Implicit( );\n	float D = D_BlinnPhong( shininess, dotNH );\n	return F * ( G * D );\n} // validated";
var iridescence_fragment = "#ifdef USE_IRIDESCENCE\n	const mat3 XYZ_TO_REC709 = mat3(\n		 3.2404542, -0.9692660,  0.0556434,\n		-1.5371385,  1.8760108, -0.2040259,\n		-0.4985314,  0.0415560,  1.0572252\n	);\n	vec3 Fresnel0ToIor( vec3 fresnel0 ) {\n		vec3 sqrtF0 = sqrt( fresnel0 );\n		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );\n	}\n	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {\n		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );\n	}\n	float IorToFresnel0( float transmittedIor, float incidentIor ) {\n		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));\n	}\n	vec3 evalSensitivity( float OPD, vec3 shift ) {\n		float phase = 2.0 * PI * OPD * 1.0e-9;\n		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );\n		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );\n		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );\n		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );\n		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );\n		xyz /= 1.0685e-7;\n		vec3 rgb = XYZ_TO_REC709 * xyz;\n		return rgb;\n	}\n	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {\n		vec3 I;\n		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );\n		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );\n		float cosTheta2Sq = 1.0 - sinTheta2Sq;\n		if ( cosTheta2Sq < 0.0 ) {\n			return vec3( 1.0 );\n		}\n		float cosTheta2 = sqrt( cosTheta2Sq );\n		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );\n		float R12 = F_Schlick( R0, 1.0, cosTheta1 );\n		float T121 = 1.0 - R12;\n		float phi12 = 0.0;\n		if ( iridescenceIOR < outsideIOR ) phi12 = PI;\n		float phi21 = PI - phi12;\n		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );\n		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );\n		vec3 phi23 = vec3( 0.0 );\n		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;\n		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;\n		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;\n		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;\n		vec3 phi = vec3( phi21 ) + phi23;\n		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );\n		vec3 r123 = sqrt( R123 );\n		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );\n		vec3 C0 = R12 + Rs;\n		I = C0;\n		vec3 Cm = Rs - T121;\n		for ( int m = 1; m <= 2; ++ m ) {\n			Cm *= r123;\n			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );\n			I += Cm * Sm;\n		}\n		return max( I, vec3( 0.0 ) );\n	}\n#endif";
var bumpmap_pars_fragment = "#ifdef USE_BUMPMAP\n	uniform sampler2D bumpMap;\n	uniform float bumpScale;\n	vec2 dHdxy_fwd() {\n		vec2 dSTdx = dFdx( vBumpMapUv );\n		vec2 dSTdy = dFdy( vBumpMapUv );\n		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;\n		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;\n		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;\n		return vec2( dBx, dBy );\n	}\n	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {\n		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );\n		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );\n		vec3 vN = surf_norm;\n		vec3 R1 = cross( vSigmaY, vN );\n		vec3 R2 = cross( vN, vSigmaX );\n		float fDet = dot( vSigmaX, R1 ) * faceDirection;\n		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );\n		return normalize( abs( fDet ) * surf_norm - vGrad );\n	}\n#endif";
var clipping_planes_fragment = "#if NUM_CLIPPING_PLANES > 0\n	vec4 plane;\n	#ifdef ALPHA_TO_COVERAGE\n		float distanceToPlane, distanceGradient;\n		float clipOpacity = 1.0;\n		#pragma unroll_loop_start\n		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {\n			plane = clippingPlanes[ i ];\n			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;\n			distanceGradient = fwidth( distanceToPlane ) / 2.0;\n			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );\n			if ( clipOpacity == 0.0 ) discard;\n		}\n		#pragma unroll_loop_end\n		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES\n			float unionClipOpacity = 1.0;\n			#pragma unroll_loop_start\n			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {\n				plane = clippingPlanes[ i ];\n				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;\n				distanceGradient = fwidth( distanceToPlane ) / 2.0;\n				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );\n			}\n			#pragma unroll_loop_end\n			clipOpacity *= 1.0 - unionClipOpacity;\n		#endif\n		diffuseColor.a *= clipOpacity;\n		if ( diffuseColor.a == 0.0 ) discard;\n	#else\n		#pragma unroll_loop_start\n		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {\n			plane = clippingPlanes[ i ];\n			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;\n		}\n		#pragma unroll_loop_end\n		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES\n			bool clipped = true;\n			#pragma unroll_loop_start\n			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {\n				plane = clippingPlanes[ i ];\n				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;\n			}\n			#pragma unroll_loop_end\n			if ( clipped ) discard;\n		#endif\n	#endif\n#endif";
var clipping_planes_pars_fragment = "#if NUM_CLIPPING_PLANES > 0\n	varying vec3 vClipPosition;\n	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];\n#endif";
var clipping_planes_pars_vertex = "#if NUM_CLIPPING_PLANES > 0\n	varying vec3 vClipPosition;\n#endif";
var clipping_planes_vertex = "#if NUM_CLIPPING_PLANES > 0\n	vClipPosition = - mvPosition.xyz;\n#endif";
var color_fragment = "#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )\n	diffuseColor *= vColor;\n#endif";
var color_pars_fragment = "#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )\n	varying vec4 vColor;\n#endif";
var color_pars_vertex = "#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )\n	varying vec4 vColor;\n#endif";
var color_vertex = "#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )\n	vColor = vec4( 1.0 );\n#endif\n#ifdef USE_COLOR_ALPHA\n	vColor *= color;\n#elif defined( USE_COLOR )\n	vColor.rgb *= color;\n#endif\n#ifdef USE_INSTANCING_COLOR\n	vColor.rgb *= instanceColor.rgb;\n#endif\n#ifdef USE_BATCHING_COLOR\n	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );\n#endif";
var common = "#define PI 3.141592653589793\n#define PI2 6.283185307179586\n#define PI_HALF 1.5707963267948966\n#define RECIPROCAL_PI 0.3183098861837907\n#define RECIPROCAL_PI2 0.15915494309189535\n#define EPSILON 1e-6\n#ifndef saturate\n#define saturate( a ) clamp( a, 0.0, 1.0 )\n#endif\n#define whiteComplement( a ) ( 1.0 - saturate( a ) )\nfloat pow2( const in float x ) { return x*x; }\nvec3 pow2( const in vec3 x ) { return x*x; }\nfloat pow3( const in float x ) { return x*x*x; }\nfloat pow4( const in float x ) { float x2 = x*x; return x2*x2; }\nfloat max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }\nfloat average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }\nhighp float rand( const in vec2 uv ) {\n	const highp float a = 12.9898, b = 78.233, c = 43758.5453;\n	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );\n	return fract( sin( sn ) * c );\n}\n#ifdef HIGH_PRECISION\n	float precisionSafeLength( vec3 v ) { return length( v ); }\n#else\n	float precisionSafeLength( vec3 v ) {\n		float maxComponent = max3( abs( v ) );\n		return length( v / maxComponent ) * maxComponent;\n	}\n#endif\nstruct IncidentLight {\n	vec3 color;\n	vec3 direction;\n	bool visible;\n};\nstruct ReflectedLight {\n	vec3 directDiffuse;\n	vec3 directSpecular;\n	vec3 indirectDiffuse;\n	vec3 indirectSpecular;\n};\n#ifdef USE_ALPHAHASH\n	varying vec3 vPosition;\n#endif\nvec3 transformDirection( in vec3 dir, in mat4 matrix ) {\n	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );\n}\n#define inverseTransformDirection transformDirectionByInverseViewMatrix\nvec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {\n	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );\n}\nvec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {\n	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );\n}\nbool isPerspectiveMatrix( mat4 m ) {\n	return m[ 2 ][ 3 ] == - 1.0;\n}\nvec2 equirectUv( in vec3 dir ) {\n	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;\n	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;\n	return vec2( u, v );\n}\nvec3 BRDF_Lambert( const in vec3 diffuseColor ) {\n	return RECIPROCAL_PI * diffuseColor;\n}\nvec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {\n	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );\n	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );\n}\nfloat F_Schlick( const in float f0, const in float f90, const in float dotVH ) {\n	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );\n	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );\n} // validated";
var defaultnormal_vertex = "vec3 transformedNormal = objectNormal;\n#ifdef USE_TANGENT\n	vec3 transformedTangent = objectTangent;\n#endif\n#ifdef USE_BATCHING\n	mat3 bm = mat3( batchingMatrix );\n	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );\n	transformedNormal = bm * transformedNormal;\n	#ifdef USE_TANGENT\n		transformedTangent = bm * transformedTangent;\n	#endif\n#endif\n#ifdef USE_INSTANCING\n	mat3 im = mat3( instanceMatrix );\n	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );\n	transformedNormal = im * transformedNormal;\n	#ifdef USE_TANGENT\n		transformedTangent = im * transformedTangent;\n	#endif\n#endif\ntransformedNormal = normalMatrix * transformedNormal;\n#ifdef FLIP_SIDED\n	transformedNormal = - transformedNormal;\n#endif\n#ifdef USE_TANGENT\n	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;\n#endif";
var displacementmap_pars_vertex = "#ifdef USE_DISPLACEMENTMAP\n	uniform sampler2D displacementMap;\n	uniform float displacementScale;\n	uniform float displacementBias;\n#endif";
var displacementmap_vertex = "#ifdef USE_DISPLACEMENTMAP\n	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );\n#endif";
var emissivemap_fragment = "#ifdef USE_EMISSIVEMAP\n	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );\n	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE\n		emissiveColor = sRGBTransferEOTF( emissiveColor );\n	#endif\n	totalEmissiveRadiance *= emissiveColor.rgb;\n#endif";
var emissivemap_pars_fragment = "#ifdef USE_EMISSIVEMAP\n	uniform sampler2D emissiveMap;\n#endif";
var colorspace_fragment = "gl_FragColor = linearToOutputTexel( gl_FragColor );";
var colorspace_pars_fragment = "vec4 LinearTransferOETF( in vec4 value ) {\n	return value;\n}\nvec4 sRGBTransferEOTF( in vec4 value ) {\n	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );\n}\nvec4 sRGBTransferOETF( in vec4 value ) {\n	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );\n}";
var envmap_fragment = "#ifdef USE_ENVMAP\n	#ifdef ENV_WORLDPOS\n		vec3 cameraToFrag;\n		if ( isOrthographic ) {\n			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );\n		} else {\n			cameraToFrag = normalize( vWorldPosition - cameraPosition );\n		}\n		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );\n		#ifdef ENVMAP_MODE_REFLECTION\n			vec3 reflectVec = reflect( cameraToFrag, worldNormal );\n		#else\n			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );\n		#endif\n	#else\n		vec3 reflectVec = vReflect;\n	#endif\n	#ifdef ENVMAP_TYPE_CUBE\n		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );\n		#ifdef ENVMAP_BLENDING_MULTIPLY\n			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );\n		#elif defined( ENVMAP_BLENDING_MIX )\n			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );\n		#elif defined( ENVMAP_BLENDING_ADD )\n			outgoingLight += envColor.xyz * specularStrength * reflectivity;\n		#endif\n	#endif\n#endif";
var envmap_common_pars_fragment = "#ifdef USE_ENVMAP\n	uniform float envMapIntensity;\n	uniform mat3 envMapRotation;\n	uniform samplerCube envMap;\n	#ifdef ENVMAP_TYPE_PMREM\n		float roughnessToMip( const in float roughness ) {\n			float r = clamp( roughness, 0.0, 1.0 );\n			return ENVMAP_MAX_LOD * r * ( 2.0 - r );\n		}\n	#endif\n#endif";
var envmap_pars_fragment = "#ifdef USE_ENVMAP\n	uniform float reflectivity;\n	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )\n		#define ENV_WORLDPOS\n	#endif\n	#ifdef ENV_WORLDPOS\n		varying vec3 vWorldPosition;\n		uniform float refractionRatio;\n	#else\n		varying vec3 vReflect;\n	#endif\n#endif";
var envmap_pars_vertex = "#ifdef USE_ENVMAP\n	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )\n		#define ENV_WORLDPOS\n	#endif\n	#ifdef ENV_WORLDPOS\n		\n		varying vec3 vWorldPosition;\n	#else\n		varying vec3 vReflect;\n		uniform float refractionRatio;\n	#endif\n#endif";
var envmap_vertex = "#ifdef USE_ENVMAP\n	#ifdef ENV_WORLDPOS\n		vWorldPosition = worldPosition.xyz;\n	#else\n		vec3 cameraToVertex;\n		if ( isOrthographic ) {\n			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );\n		} else {\n			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );\n		}\n		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );\n		#ifdef ENVMAP_MODE_REFLECTION\n			vReflect = reflect( cameraToVertex, worldNormal );\n		#else\n			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );\n		#endif\n	#endif\n#endif";
var fog_vertex = "#ifdef USE_FOG\n	vFogDepth = - mvPosition.z;\n#endif";
var fog_pars_vertex = "#ifdef USE_FOG\n	varying float vFogDepth;\n#endif";
var fog_fragment = "#ifdef USE_FOG\n	#ifdef FOG_EXP2\n		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );\n	#else\n		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );\n	#endif\n	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );\n#endif";
var fog_pars_fragment = "#ifdef USE_FOG\n	uniform vec3 fogColor;\n	varying float vFogDepth;\n	#ifdef FOG_EXP2\n		uniform float fogDensity;\n	#else\n		uniform float fogNear;\n		uniform float fogFar;\n	#endif\n#endif";
var gradientmap_pars_fragment = "#ifdef USE_GRADIENTMAP\n	uniform sampler2D gradientMap;\n#endif\nvec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {\n	float dotNL = dot( normal, lightDirection );\n	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );\n	#ifdef USE_GRADIENTMAP\n		return vec3( textureLod( gradientMap, coord, 0.0 ).r );\n	#else\n		vec2 fw = fwidth( coord ) * 0.5;\n		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );\n	#endif\n}";
var lightmap_pars_fragment = "#ifdef USE_LIGHTMAP\n	uniform sampler2D lightMap;\n	uniform float lightMapIntensity;\n#endif";
var lights_lambert_fragment = "LambertMaterial material;\nmaterial.diffuseColor = diffuseColor.rgb;\nmaterial.specularStrength = specularStrength;";
var lights_lambert_pars_fragment = "varying vec3 vViewPosition;\nstruct LambertMaterial {\n	vec3 diffuseColor;\n	float specularStrength;\n};\nvoid RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {\n	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );\n	vec3 irradiance = dotNL * directLight.color;\n	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );\n}\nvoid RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {\n	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );\n}\n#define RE_Direct				RE_Direct_Lambert\n#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert";
var lights_pars_begin = "uniform bool receiveShadow;\nuniform vec3 ambientLightColor;\nvec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {\n	vec3 irradiance = ambientLightColor;\n	return irradiance;\n}\nfloat getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {\n	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );\n	if ( cutoffDistance > 0.0 ) {\n		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );\n	}\n	return distanceFalloff;\n}\nfloat getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {\n	return smoothstep( coneCosine, penumbraCosine, angleCosine );\n}\n#if NUM_SUN_LIGHTS > 0\n	struct SunLight {\n		vec3 direction;\n		vec3 color;\n	};\n	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];\n	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {\n		light.color = sunLight.color;\n		light.direction = sunLight.direction;\n		light.visible = true;\n	}\n#endif\n#if NUM_DIR_LIGHTS > 0\n	struct DirectionalLight {\n		vec3 direction;\n		vec3 color;\n	};\n	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];\n	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {\n		light.color = directionalLight.color;\n		light.direction = directionalLight.direction;\n		light.visible = true;\n	}\n#endif\n#if NUM_POINT_LIGHTS > 0\n	struct PointLight {\n		vec3 position;\n		vec3 color;\n		float distance;\n		float decay;\n	};\n	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];\n	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {\n		vec3 lVector = pointLight.position - geometryPosition;\n		light.direction = normalize( lVector );\n		float lightDistance = length( lVector );\n		light.color = pointLight.color;\n		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );\n		light.visible = ( light.color != vec3( 0.0 ) );\n	}\n#endif\n#if NUM_SPOT_LIGHTS > 0\n	struct SpotLight {\n		vec3 position;\n		vec3 direction;\n		vec3 color;\n		float distance;\n		float decay;\n		float coneCos;\n		float penumbraCos;\n	};\n	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];\n	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {\n		vec3 lVector = spotLight.position - geometryPosition;\n		light.direction = normalize( lVector );\n		float angleCos = dot( light.direction, spotLight.direction );\n		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );\n		if ( spotAttenuation > 0.0 ) {\n			float lightDistance = length( lVector );\n			light.color = spotLight.color * spotAttenuation;\n			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );\n			light.visible = ( light.color != vec3( 0.0 ) );\n		} else {\n			light.color = vec3( 0.0 );\n			light.visible = false;\n		}\n	}\n#endif\n#if NUM_RECT_AREA_LIGHTS > 0\n	struct RectAreaLight {\n		vec3 color;\n		vec3 position;\n		vec3 halfWidth;\n		vec3 halfHeight;\n	};\n	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;\n	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];\n#endif\n#if NUM_HEMI_LIGHTS > 0\n	struct HemisphereLight {\n		vec3 direction;\n		vec3 skyColor;\n		vec3 groundColor;\n	};\n	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];\n	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {\n		float dotNL = dot( normal, hemiLight.direction );\n		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;\n		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );\n		return irradiance;\n	}\n	vec3 getHemisphereLightRadiance( const in HemisphereLight hemiLight, const in vec3 radianceVec, const in float roughness ) {\n		float alpha = pow2( roughness );\n		float t = 2.0 * alpha / ( 1.0 + alpha );\n		float dotRL = dot( radianceVec, hemiLight.direction );\n		float pixelHalfWidth = 0.5 * length( vec2( dFdx( dotRL ), dFdy( dotRL ) ) );\n		float lobeWidth2 = pow2( t ) * ( 1.0 - pow2( dotRL ) );\n		float upper = sqrt( pow2( dotRL + pixelHalfWidth ) + lobeWidth2 );\n		float lower = sqrt( pow2( dotRL - pixelHalfWidth ) + lobeWidth2 );\n		float hemiSpecularWeight = saturate( dotRL / max( upper + lower, 2e-4 ) + 0.5 );\n		return mix( hemiLight.groundColor, hemiLight.skyColor, hemiSpecularWeight ) * RECIPROCAL_PI;\n	}\n#endif\nvec3 getIndirectLightRadiance( const in vec3 lookupVec, const in vec3 lookupNormal, const in float roughness ) {\n	vec3 radiance = getAmbientLightIrradiance( ambientLightColor ) * RECIPROCAL_PI;\n	#if ( NUM_HEMI_LIGHTS > 0 )\n		vec3 radianceVec = normalize( mix( lookupVec, lookupNormal, pow4( roughness ) ) );\n		#pragma unroll_loop_start\n		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {\n			radiance += getHemisphereLightRadiance( hemisphereLights[ i ], radianceVec, roughness );\n		}\n		#pragma unroll_loop_end\n	#endif\n	return radiance;\n}\n#include <lightprobes_pars_fragment>";
var envmap_physical_pars_fragment = "#ifdef USE_ANISOTROPY\n	vec3 getAnisotropyBentNormal( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {\n		vec3 bentNormal = cross( bitangent, viewDir );\n		bentNormal = normalize( cross( bentNormal, bitangent ) );\n		return normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );\n	}\n#endif\n#ifdef USE_ENVMAP\n	vec3 getIBLIrradiance( const in vec3 normal ) {\n		#ifdef ENVMAP_TYPE_PMREM\n			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );\n			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );\n			return PI * envMapColor.rgb * envMapIntensity;\n		#else\n			return vec3( 0.0 );\n		#endif\n	}\n	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {\n		#ifdef ENVMAP_TYPE_PMREM\n			vec3 reflectVec = reflect( - viewDir, normal );\n			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );\n			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );\n			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );\n			return envMapColor.rgb * envMapIntensity;\n		#else\n			return vec3( 0.0 );\n		#endif\n	}\n	#ifdef USE_RETROREFLECTION\n		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {\n			#ifdef ENVMAP_TYPE_PMREM\n				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );\n				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );\n				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );\n				return envMapColor.rgb * envMapIntensity;\n			#else\n				return vec3( 0.0 );\n			#endif\n		}\n	#endif\n	#ifdef USE_ANISOTROPY\n		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {\n			#ifdef ENVMAP_TYPE_PMREM\n				return getIBLRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );\n			#else\n				return vec3( 0.0 );\n			#endif\n		}\n		#ifdef USE_RETROREFLECTION\n			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {\n				#ifdef ENVMAP_TYPE_PMREM\n					return getIBLRetroRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );\n				#else\n					return vec3( 0.0 );\n				#endif\n			}\n		#endif\n	#endif\n#endif";
var lights_toon_fragment = "ToonMaterial material;\nmaterial.diffuseColor = diffuseColor.rgb;";
var lights_toon_pars_fragment = "varying vec3 vViewPosition;\nstruct ToonMaterial {\n	vec3 diffuseColor;\n};\nvoid RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {\n	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;\n	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );\n}\nvoid RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {\n	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );\n}\n#define RE_Direct				RE_Direct_Toon\n#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon";
var lights_phong_fragment = "BlinnPhongMaterial material;\nmaterial.diffuseColor = diffuseColor.rgb;\nmaterial.specularColor = specular;\nmaterial.specularShininess = shininess;\nmaterial.specularStrength = specularStrength;";
var lights_phong_pars_fragment = "varying vec3 vViewPosition;\nstruct BlinnPhongMaterial {\n	vec3 diffuseColor;\n	vec3 specularColor;\n	float specularShininess;\n	float specularStrength;\n};\nvoid RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {\n	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );\n	vec3 irradiance = dotNL * directLight.color;\n	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );\n	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;\n}\nvoid RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {\n	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );\n}\n#define RE_Direct				RE_Direct_BlinnPhong\n#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong";
var lights_physical_fragment = "PhysicalMaterial material;\nmaterial.diffuseColor = diffuseColor.rgb;\nmaterial.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );\nmaterial.metalness = metalnessFactor;\nvec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );\nfloat geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );\nmaterial.roughness = max( roughnessFactor, 0.045 );\nmaterial.roughness += geometryRoughness;\nmaterial.roughness = min( material.roughness, 1.0 );\n#ifdef USE_DIFFUSE_ROUGHNESS\n	float diffuseRoughnessFactor = diffuseRoughness;\n	#ifdef USE_DIFFUSE_ROUGHNESSMAP\n		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;\n	#endif\n	material.diffuseRoughness = saturate( diffuseRoughnessFactor );\n#endif\n#ifdef IOR\n	material.ior = ior;\n	#ifdef USE_SPECULAR\n		float specularIntensityFactor = specularIntensity;\n		vec3 specularColorFactor = specularColor;\n		#ifdef USE_SPECULAR_COLORMAP\n			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;\n		#endif\n		#ifdef USE_SPECULAR_INTENSITYMAP\n			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;\n		#endif\n		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );\n	#else\n		float specularIntensityFactor = 1.0;\n		vec3 specularColorFactor = vec3( 1.0 );\n		material.specularF90 = 1.0;\n	#endif\n	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;\n	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );\n#else\n	material.specularColor = vec3( 0.04 );\n	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );\n	material.specularF90 = 1.0;\n#endif\n#ifdef USE_CLEARCOAT\n	material.clearcoat = clearcoat;\n	material.clearcoatRoughness = clearcoatRoughness;\n	material.clearcoatF0 = vec3( 0.04 );\n	material.clearcoatF90 = 1.0;\n	#ifdef USE_CLEARCOATMAP\n		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;\n	#endif\n	#ifdef USE_CLEARCOAT_ROUGHNESSMAP\n		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;\n	#endif\n	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );\n	material.clearcoatRoughness += geometryRoughness;\n	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );\n#endif\n#ifdef USE_DISPERSION\n	material.dispersion = dispersion;\n#endif\n#ifdef USE_RETROREFLECTION\n	material.retroreflectivity = retroreflectivity;\n#endif\n#ifdef USE_IRIDESCENCE\n	material.iridescence = iridescence;\n	material.iridescenceIOR = iridescenceIOR;\n	#ifdef USE_IRIDESCENCEMAP\n		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;\n	#endif\n	#ifdef USE_IRIDESCENCE_THICKNESSMAP\n		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;\n	#else\n		material.iridescenceThickness = iridescenceThicknessMaximum;\n	#endif\n#endif\n#ifdef USE_SHEEN\n	material.sheenColor = sheenColor;\n	#ifdef USE_SHEEN_COLORMAP\n		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;\n	#endif\n	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );\n	#ifdef USE_SHEEN_ROUGHNESSMAP\n		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;\n	#endif\n#endif\n#ifdef USE_ANISOTROPY\n	#ifdef USE_ANISOTROPYMAP\n		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );\n		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;\n		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;\n	#else\n		vec2 anisotropyV = anisotropyVector;\n	#endif\n	material.anisotropy = length( anisotropyV );\n	if( material.anisotropy == 0.0 ) {\n		anisotropyV = vec2( 1.0, 0.0 );\n	} else {\n		anisotropyV /= material.anisotropy;\n		material.anisotropy = saturate( material.anisotropy );\n	}\n	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );\n	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;\n	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;\n#endif";
var lights_physical_pars_fragment = "uniform sampler2D dfgLUT;\nstruct PhysicalMaterial {\n	vec3 diffuseColor;\n	vec3 diffuseContribution;\n	vec3 specularColor;\n	vec3 specularColorBlended;\n	float roughness;\n	float metalness;\n	float specularF90;\n	float dispersion;\n	vec2 dfg;\n	vec3 multiScatteringCompensation;\n	#ifdef USE_DIFFUSE_ROUGHNESS\n		float diffuseRoughness;\n	#endif\n	#ifdef USE_RETROREFLECTION\n		float retroreflectivity;\n	#endif\n	#ifdef USE_CLEARCOAT\n		float clearcoat;\n		float clearcoatRoughness;\n		vec3 clearcoatF0;\n		float clearcoatF90;\n	#endif\n	#ifdef USE_IRIDESCENCE\n		float iridescence;\n		float iridescenceIOR;\n		float iridescenceThickness;\n		vec3 iridescenceFresnel;\n		vec3 iridescenceF0Dielectric;\n		vec3 iridescenceF0Metallic;\n	#endif\n	#ifdef USE_SHEEN\n		vec3 sheenColor;\n		float sheenRoughness;\n	#endif\n	#ifdef IOR\n		float ior;\n	#endif\n	#ifdef USE_TRANSMISSION\n		float transmission;\n		float transmissionAlpha;\n		float thickness;\n		float attenuationDistance;\n		vec3 attenuationColor;\n	#endif\n	#ifdef USE_ANISOTROPY\n		float anisotropy;\n		float alphaT;\n		vec3 anisotropyT;\n		vec3 anisotropyB;\n	#endif\n};\nvec3 clearcoatSpecularDirect = vec3( 0.0 );\nvec3 clearcoatSpecularIndirect = vec3( 0.0 );\nvec3 sheenSpecularDirect = vec3( 0.0 );\nvec3 sheenSpecularIndirect = vec3(0.0 );\nvec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {\n    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );\n    float x2 = x * x;\n    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );\n    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );\n}\n#ifdef USE_DIFFUSE_ROUGHNESS\n	const float EON_EPSILON = 1e-7;\n	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {\n		float muComp = 1.0 - mu;\n		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );\n		return A * ( 1.0 + roughness * gOverPi );\n	}\n	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {\n		vec3 rho = saturate( diffuseColor );\n		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );\n		float dotNL = saturate( dot( normal, lightDir ) );\n		float dotNV = saturate( dot( normal, viewDir ) );\n		float s = dot( lightDir, viewDir ) - dotNL * dotNV;\n		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;\n		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );\n		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );\n		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );\n		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );\n		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );\n		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );\n		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI\n			* max( EON_EPSILON, 1.0 - albedoV )\n			* max( EON_EPSILON, 1.0 - albedoL )\n			/ max( EON_EPSILON, 1.0 - averageAlbedo );\n		return singleScatter + multiScatter;\n	}\n	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {\n		vec3 rho = saturate( diffuseColor );\n		if ( roughness <= EON_EPSILON ) return rho;\n		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );\n		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );\n		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );\n		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );\n		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );\n	}\n#endif\nfloat V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {\n	float a2 = pow2( alpha );\n	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );\n	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );\n	return 0.5 / max( gv + gl, EPSILON );\n}\nfloat D_GGX( const in float alpha, const in float dotNH ) {\n	float a2 = pow2( alpha );\n	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;\n	return RECIPROCAL_PI * a2 / pow2( denom );\n}\n#ifdef USE_ANISOTROPY\n	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {\n		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );\n		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );\n		return 0.5 / max( gv + gl, EPSILON );\n	}\n	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {\n		float a2 = alphaT * alphaB;\n		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );\n		highp float v2 = dot( v, v );\n		float w2 = a2 / v2;\n		return RECIPROCAL_PI * a2 * pow2 ( w2 );\n	}\n#endif\n#ifdef USE_CLEARCOAT\n	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {\n		vec3 f0 = material.clearcoatF0;\n		float f90 = material.clearcoatF90;\n		float roughness = max( material.clearcoatRoughness, 0.045 );\n		float alpha = pow2( roughness );\n		vec3 halfDir = normalize( lightDir + viewDir );\n		float dotNL = saturate( dot( normal, lightDir ) );\n		float dotNV = saturate( dot( normal, viewDir ) );\n		float dotNH = saturate( dot( normal, halfDir ) );\n		float dotVH = saturate( dot( viewDir, halfDir ) );\n		vec3 F = F_Schlick( f0, f90, dotVH );\n		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );\n		float D = D_GGX( alpha, dotNH );\n		return F * ( V * D );\n	}\n#endif\nvec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {\n	vec3 f0 = material.specularColorBlended;\n	float f90 = material.specularF90;\n	float roughness = max( material.roughness, 0.045 );\n	float alpha = pow2( roughness );\n	vec3 halfDir = normalize( lightDir + viewDir );\n	float dotNL = saturate( dot( normal, lightDir ) );\n	float dotNV = saturate( dot( normal, viewDir ) );\n	float dotNH = saturate( dot( normal, halfDir ) );\n	float dotVH = saturate( dot( viewDir, halfDir ) );\n	vec3 F = F_Schlick( f0, f90, dotVH );\n	#ifdef USE_IRIDESCENCE\n		F = mix( F, material.iridescenceFresnel, material.iridescence );\n	#endif\n	#ifdef USE_ANISOTROPY\n		float dotTL = dot( material.anisotropyT, lightDir );\n		float dotTV = dot( material.anisotropyT, viewDir );\n		float dotTH = dot( material.anisotropyT, halfDir );\n		float dotBL = dot( material.anisotropyB, lightDir );\n		float dotBV = dot( material.anisotropyB, viewDir );\n		float dotBH = dot( material.anisotropyB, halfDir );\n		float alphaT = max( material.alphaT, alpha );\n		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );\n		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );\n	#else\n		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );\n		float D = D_GGX( alpha, dotNH );\n	#endif\n	return F * ( V * D );\n}\nvec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {\n	const float LUT_SIZE = 64.0;\n	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;\n	const float LUT_BIAS = 0.5 / LUT_SIZE;\n	float dotNV = saturate( dot( N, V ) );\n	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );\n	uv = uv * LUT_SCALE + LUT_BIAS;\n	return uv;\n}\nfloat LTC_ClippedSphereFormFactor( const in vec3 f ) {\n	float l = length( f );\n	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );\n}\nvec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {\n	float x = dot( v1, v2 );\n	float y = abs( x );\n	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;\n	float b = 3.4175940 + ( 4.1616724 + y ) * y;\n	float v = a / b;\n	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;\n	return cross( v1, v2 ) * theta_sintheta;\n}\nvec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {\n	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];\n	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];\n	vec3 lightNormal = cross( v1, v2 );\n	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );\n	vec3 T1, T2;\n	T1 = normalize( V - N * dot( V, N ) );\n	T2 = - cross( N, T1 );\n	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );\n	vec3 coords[ 4 ];\n	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );\n	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );\n	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );\n	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );\n	coords[ 0 ] = normalize( coords[ 0 ] );\n	coords[ 1 ] = normalize( coords[ 1 ] );\n	coords[ 2 ] = normalize( coords[ 2 ] );\n	coords[ 3 ] = normalize( coords[ 3 ] );\n	vec3 vectorFormFactor = vec3( 0.0 );\n	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );\n	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );\n	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );\n	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );\n	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );\n	return vec3( result );\n}\n#if defined( USE_SHEEN )\nfloat D_Charlie( float roughness, float dotNH ) {\n	float alpha = pow2( roughness );\n	float invAlpha = 1.0 / alpha;\n	float cos2h = dotNH * dotNH;\n	float sin2h = max( 1.0 - cos2h, 0.0078125 );\n	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );\n}\nfloat V_Neubelt( float dotNV, float dotNL ) {\n	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );\n}\nvec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {\n	vec3 halfDir = normalize( lightDir + viewDir );\n	float dotNL = saturate( dot( normal, lightDir ) );\n	float dotNV = saturate( dot( normal, viewDir ) );\n	float dotNH = saturate( dot( normal, halfDir ) );\n	float D = D_Charlie( sheenRoughness, dotNH );\n	float V = V_Neubelt( dotNV, dotNL );\n	return sheenColor * ( D * V );\n}\n#endif\nfloat IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {\n	float dotNV = saturate( dot( normal, viewDir ) );\n	float r2 = roughness * roughness;\n	float rInv = 1.0 / ( roughness + 0.1 );\n	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;\n	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;\n	float DG = exp( a * dotNV + b );\n	return saturate( DG );\n}\nvec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {\n	float dotNV = saturate( dot( normal, viewDir ) );\n	vec2 fab = textureLod( dfgLUT, vec2( roughness, dotNV ), 0.0 ).rg;\n	return specularColor * fab.x + specularF90 * fab.y;\n}\n#ifdef USE_IRIDESCENCE\nvoid computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {\n#else\nvoid computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {\n#endif\n	#ifdef USE_IRIDESCENCE\n		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );\n	#else\n		vec3 Fr = specularColor;\n	#endif\n	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;\n	float Ess = fab.x + fab.y;\n	float Ems = 1.0 - Ess;\n	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );\n	singleScatter += FssEss;\n	multiScatter += Fms * Ems;\n}\n#if NUM_RECT_AREA_LIGHTS > 0\n	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {\n		vec3 normal = geometryNormal;\n		vec3 viewDir = geometryViewDir;\n		vec3 position = geometryPosition;\n		vec3 lightPos = rectAreaLight.position;\n		vec3 halfWidth = rectAreaLight.halfWidth;\n		vec3 halfHeight = rectAreaLight.halfHeight;\n		vec3 lightColor = rectAreaLight.color;\n		float roughness = material.roughness;\n		vec3 rectCoords[ 4 ];\n		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;\n		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;\n		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;\n		vec2 uv = LTC_Uv( normal, viewDir, roughness );\n		vec4 t1 = textureLod( ltc_1, uv, 0.0 );\n		vec4 t2 = textureLod( ltc_2, uv, 0.0 );\n		mat3 mInv = mat3(\n			vec3( t1.x, 0, t1.y ),\n			vec3(    0, 1,    0 ),\n			vec3( t1.z, 0, t1.w )\n		);\n		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );\n		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );\n		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );\n		#ifdef USE_CLEARCOAT\n			vec3 Ncc = geometryClearcoatNormal;\n			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );\n			vec4 t1Clearcoat = textureLod( ltc_1, uvClearcoat, 0.0 );\n			vec4 t2Clearcoat = textureLod( ltc_2, uvClearcoat, 0.0 );\n			mat3 mInvClearcoat = mat3(\n				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),\n				vec3(             0, 1,             0 ),\n				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )\n			);\n			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;\n			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );\n		#endif\n	}\n#endif\nvoid RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {\n	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );\n	vec3 irradiance = dotNL * directLight.color;\n	#ifdef USE_CLEARCOAT\n		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );\n		vec3 ccIrradiance = dotNLcc * directLight.color;\n		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );\n	#endif\n	#ifdef USE_SHEEN\n \n 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );\n \n 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );\n 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );\n \n 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );\n \n 		irradiance *= sheenEnergyComp;\n \n 	#endif\n	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );\n	#ifdef USE_RETROREFLECTION\n		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );\n		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );\n		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );\n	#endif\n	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;\n	vec3 halfDir = normalize( directLight.direction + geometryViewDir );\n	float dotVH = saturate( dot( geometryViewDir, halfDir ) );\n	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );\n	#ifdef USE_RETROREFLECTION\n		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );\n		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );\n		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );\n		F = mix( F, retroF, saturate( material.retroreflectivity ) );\n	#endif\n	#ifdef USE_DIFFUSE_ROUGHNESS\n		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );\n	#else\n		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );\n	#endif\n	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );\n}\nvoid RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {\n	vec3 singleScattering = vec3( 0.0 );\n	vec3 multiScattering = vec3( 0.0 );\n	#ifdef USE_IRIDESCENCE\n		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );\n	#else\n		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );\n	#endif\n	#ifdef USE_DIFFUSE_ROUGHNESS\n		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );\n		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );\n		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );\n	#else\n		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );\n	#endif\n	#ifdef USE_SHEEN\n		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );\n		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;\n		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;\n		diffuse *= sheenEnergyComp;\n	#endif\n	reflectedLight.indirectDiffuse += diffuse;\n}\nvoid RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {\n	#ifdef USE_CLEARCOAT\n		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );\n	#endif\n	vec3 singleScatteringDielectric = vec3( 0.0 );\n	vec3 multiScatteringDielectric = vec3( 0.0 );\n	vec3 singleScatteringMetallic = vec3( 0.0 );\n	vec3 multiScatteringMetallic = vec3( 0.0 );\n	#ifdef USE_IRIDESCENCE\n		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );\n		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );\n	#else\n		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );\n		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );\n	#endif\n	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );\n	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );\n	vec3 indirectSpecular = radiance * ( singleScattering + multiScattering );\n	#ifdef USE_SHEEN\n		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );\n		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;\n		indirectSpecular *= sheenEnergyComp;\n	#endif\n	reflectedLight.indirectSpecular += indirectSpecular;\n}\n#define RE_Direct				RE_Direct_Physical\n#define RE_Direct_RectArea		RE_Direct_RectArea_Physical\n#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical\n#define RE_IndirectSpecular		RE_IndirectSpecular_Physical\nfloat computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {\n	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );\n}\nvec3 computeMultiBounceOcclusion( const in float visibility, const in vec3 albedo ) {\n	vec3 a = 2.0404 * albedo - 0.3324;\n	vec3 b = - 4.7951 * albedo + 0.6417;\n	vec3 c = 2.7552 * albedo + 0.6903;\n	return max( vec3( visibility ), ( ( visibility * a + b ) * visibility + c ) * visibility );\n}";
var lights_fragment_begin = "\nvec3 geometryPosition = - vViewPosition;\nvec3 geometryNormal = normal;\nvec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );\nvec3 geometryClearcoatNormal = vec3( 0.0 );\n#ifdef USE_CLEARCOAT\n	geometryClearcoatNormal = clearcoatNormal;\n#endif\n#ifdef USE_IRIDESCENCE\n	float dotNVi = saturate( dot( normal, geometryViewDir ) );\n	if ( material.iridescenceThickness == 0.0 ) {\n		material.iridescence = 0.0;\n	} else {\n		material.iridescence = saturate( material.iridescence );\n	}\n	if ( material.iridescence > 0.0 ) {\n		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );\n		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );\n		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );\n		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );\n		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );\n	}\n#endif\n#ifdef STANDARD\n	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );\n	material.dfg = textureLod( dfgLUT, vec2( material.roughness, dotNVms ), 0.0 ).rg;\n	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )\n		float EssMs = material.dfg.x + material.dfg.y;\n		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );\n	#endif\n#endif\nIncidentLight directLight;\n#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )\n	PointLight pointLight;\n	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0\n	PointLightShadow pointLightShadow;\n	#endif\n	#pragma unroll_loop_start\n	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {\n		pointLight = pointLights[ i ];\n		getPointLightInfo( pointLight, geometryPosition, directLight );\n		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )\n		pointLightShadow = pointLightShadows[ i ];\n		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;\n		#endif\n		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );\n	}\n	#pragma unroll_loop_end\n#endif\n#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )\n	SpotLight spotLight;\n	vec4 spotColor;\n	vec3 spotLightCoord;\n	bool inSpotLightMap;\n	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0\n	SpotLightShadow spotLightShadow;\n	#endif\n	#pragma unroll_loop_start\n	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {\n		spotLight = spotLights[ i ];\n		getSpotLightInfo( spotLight, geometryPosition, directLight );\n		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )\n		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX\n		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )\n		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS\n		#else\n		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )\n		#endif\n		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )\n			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;\n			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );\n			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );\n			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;\n		#endif\n		#undef SPOT_LIGHT_MAP_INDEX\n		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )\n		spotLightShadow = spotLightShadows[ i ];\n		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;\n		#endif\n		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );\n	}\n	#pragma unroll_loop_end\n#endif\n#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )\n	SunLight sunLight;\n	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0\n	SunLightShadow sunLightShadow;\n	#endif\n	#pragma unroll_loop_start\n	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {\n		sunLight = sunLights[ i ];\n		getSunLightInfo( sunLight, directLight );\n		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )\n		sunLightShadow = sunLightShadows[ i ];\n		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;\n		#endif\n		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );\n	}\n	#pragma unroll_loop_end\n#endif\n#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )\n	DirectionalLight directionalLight;\n	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0\n	DirectionalLightShadow directionalLightShadow;\n	#endif\n	#pragma unroll_loop_start\n	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {\n		directionalLight = directionalLights[ i ];\n		getDirectionalLightInfo( directionalLight, directLight );\n		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )\n		directionalLightShadow = directionalLightShadows[ i ];\n		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;\n		#endif\n		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );\n	}\n	#pragma unroll_loop_end\n#endif\n#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )\n	RectAreaLight rectAreaLight;\n	#pragma unroll_loop_start\n	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {\n		rectAreaLight = rectAreaLights[ i ];\n		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );\n	}\n	#pragma unroll_loop_end\n#endif\n#if defined( RE_IndirectDiffuse )\n	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );\n	#if ( NUM_HEMI_LIGHTS > 0 )\n		#pragma unroll_loop_start\n		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {\n			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );\n		}\n		#pragma unroll_loop_end\n	#endif\n	#if NUM_LIGHT_PROBE_GRIDS > 0\n		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;\n		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );\n		int probeGrid = - 1;\n		#pragma unroll_loop_start\n		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {\n			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;\n		}\n		#pragma unroll_loop_end\n		#pragma unroll_loop_start\n		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {\n			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal ) * probesIntensity[ i ];\n		}\n		#pragma unroll_loop_end\n	#endif\n#endif\n#if defined( RE_IndirectSpecular )\n	#ifdef USE_ANISOTROPY\n		vec3 radianceNormal = getAnisotropyBentNormal( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );\n	#else\n		vec3 radianceNormal = geometryNormal;\n	#endif\n	vec3 radiance = getIndirectLightRadiance( reflect( - geometryViewDir, radianceNormal ), radianceNormal, material.roughness );\n	#ifdef USE_RETROREFLECTION\n		radiance = mix( radiance, getIndirectLightRadiance( geometryViewDir, radianceNormal, material.roughness ), saturate( material.retroreflectivity ) );\n	#endif\n	vec3 clearcoatRadiance = vec3( 0.0 );\n	#ifdef USE_CLEARCOAT\n		clearcoatRadiance += getIndirectLightRadiance( reflect( - geometryViewDir, geometryClearcoatNormal ), geometryClearcoatNormal, material.clearcoatRoughness );\n	#endif\n#endif";
var lights_fragment_maps = "#if defined( RE_IndirectDiffuse )\n	#ifdef USE_LIGHTMAP\n		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );\n		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;\n		irradiance += lightMapIrradiance;\n	#endif\n	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )\n		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )\n			irradiance += getIBLIrradiance( geometryNormal );\n		#endif\n	#endif\n#endif\n#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )\n	#ifdef USE_ANISOTROPY\n		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );\n	#else\n		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );\n	#endif\n	#ifdef USE_RETROREFLECTION\n		#ifdef USE_ANISOTROPY\n			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );\n		#else\n			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );\n		#endif\n		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );\n	#endif\n	radiance += iblRadiance;\n	#ifdef USE_CLEARCOAT\n		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );\n	#endif\n#endif";
var lights_fragment_end = "#if defined( RE_IndirectDiffuse )\n	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );\n#endif\n#if defined( RE_IndirectSpecular )\n	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );\n#endif";
var lightprobes_pars_fragment = "#if NUM_LIGHT_PROBE_GRIDS > 0\nuniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];\nuniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];\nuniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];\nuniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];\nuniform float probesIntensity[ NUM_LIGHT_PROBE_GRIDS ];\nbool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {\n	vec3 spacing = ( probesMax - probesMin ) / probesResolution;\n	vec3 samplePos = worldPos + worldNormal * spacing * 0.5 * step( 1.5, probesResolution );\n	vec3 margin = spacing * 0.01;\n	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );\n}\nvec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {\n	vec3 res = probesResolution;\n	vec3 gridRange = probesMax - probesMin;\n	vec3 probeSpacing = gridRange / res;\n	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;\n	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );\n	float nz          = res.z;\n	float paddedSlices = nz + 2.0;\n	float atlasDepth  = 7.0 * paddedSlices;\n	float uvZBase     = uvw.z * nz + 1.0;\n	vec4 s0 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ), 0.0 );\n	vec4 s1 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ), 0.0 );\n	vec4 s2 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ), 0.0 );\n	vec4 s3 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ), 0.0 );\n	vec4 s4 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ), 0.0 );\n	vec4 s5 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ), 0.0 );\n	vec4 s6 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ), 0.0 );\n	vec3 c0 = s0.xyz;\n	vec3 c1 = vec3( s0.w, s1.xy );\n	vec3 c2 = vec3( s1.zw, s2.x );\n	vec3 c3 = s2.yzw;\n	vec3 c4 = s3.xyz;\n	vec3 c5 = vec3( s3.w, s4.xy );\n	vec3 c6 = vec3( s4.zw, s5.x );\n	vec3 c7 = s5.yzw;\n	vec3 c8 = s6.xyz;\n	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;\n	vec3 result = c0 * 0.886227;\n	result += c1 * 2.0 * 0.511664 * y;\n	result += c2 * 2.0 * 0.511664 * z;\n	result += c3 * 2.0 * 0.511664 * x;\n	result += c4 * 2.0 * 0.429043 * x * y;\n	result += c5 * 2.0 * 0.429043 * y * z;\n	result += c6 * ( 0.743125 * z * z - 0.247708 );\n	result += c7 * 2.0 * 0.429043 * x * z;\n	result += c8 * 0.429043 * ( x * x - y * y );\n	return max( result, vec3( 0.0 ) );\n}\n#endif";
var logdepthbuf_fragment = "#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )\n	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;\n#endif";
var logdepthbuf_pars_fragment = "#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )\n	uniform float logDepthBufFC;\n	varying float vFragDepth;\n	varying float vIsPerspective;\n#endif";
var logdepthbuf_pars_vertex = "#ifdef USE_LOGARITHMIC_DEPTH_BUFFER\n	varying float vFragDepth;\n	varying float vIsPerspective;\n#endif";
var logdepthbuf_vertex = "#ifdef USE_LOGARITHMIC_DEPTH_BUFFER\n	vFragDepth = 1.0 + gl_Position.w;\n	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );\n#endif";
var map_fragment = "#ifdef USE_MAP\n	vec4 sampledDiffuseColor = texture2D( map, vMapUv );\n	#ifdef DECODE_VIDEO_TEXTURE\n		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );\n	#endif\n	diffuseColor *= sampledDiffuseColor;\n#endif";
var map_pars_fragment = "#ifdef USE_MAP\n	uniform sampler2D map;\n#endif";
var map_particle_fragment = "#if defined( USE_MAP ) || defined( USE_ALPHAMAP )\n	#if defined( USE_POINTS_UV )\n		vec2 uv = vUv;\n	#else\n		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;\n	#endif\n#endif\n#ifdef USE_MAP\n	diffuseColor *= texture2D( map, uv );\n#endif\n#ifdef USE_ALPHAMAP\n	diffuseColor.a *= texture2D( alphaMap, uv ).g;\n#endif";
var map_particle_pars_fragment = "#if defined( USE_POINTS_UV )\n	varying vec2 vUv;\n#else\n	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )\n		uniform mat3 uvTransform;\n	#endif\n#endif\n#ifdef USE_MAP\n	uniform sampler2D map;\n#endif\n#ifdef USE_ALPHAMAP\n	uniform sampler2D alphaMap;\n#endif";
var metalnessmap_fragment = "float metalnessFactor = metalness;\n#ifdef USE_METALNESSMAP\n	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );\n	metalnessFactor *= texelMetalness.b;\n#endif";
var metalnessmap_pars_fragment = "#ifdef USE_METALNESSMAP\n	uniform sampler2D metalnessMap;\n#endif";
var morphinstance_vertex = "#ifdef USE_INSTANCING_MORPH\n	float morphTargetInfluences[ MORPHTARGETS_COUNT ];\n	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;\n	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {\n		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;\n	}\n#endif";
var morphcolor_vertex = "#if defined( USE_MORPHCOLORS )\n	#if defined( USE_COLOR_ALPHA )\n		vColor *= morphTargetBaseInfluence;\n	#elif defined( USE_COLOR )\n		vColor.rgb *= morphTargetBaseInfluence;\n	#endif\n	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {\n		#if defined( USE_COLOR_ALPHA )\n			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];\n		#elif defined( USE_COLOR )\n			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];\n		#endif\n	}\n#endif";
var morphnormal_vertex = "#ifdef USE_MORPHNORMALS\n	objectNormal *= morphTargetBaseInfluence;\n	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {\n		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];\n	}\n#endif";
var morphtarget_pars_vertex = "#ifdef USE_MORPHTARGETS\n	#ifndef USE_INSTANCING_MORPH\n		uniform float morphTargetBaseInfluence;\n		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];\n	#endif\n	uniform sampler2DArray morphTargetsTexture;\n	uniform ivec2 morphTargetsTextureSize;\n	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {\n		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;\n		int y = texelIndex / morphTargetsTextureSize.x;\n		int x = texelIndex - y * morphTargetsTextureSize.x;\n		ivec3 morphUV = ivec3( x, y, morphTargetIndex );\n		return texelFetch( morphTargetsTexture, morphUV, 0 );\n	}\n#endif";
var morphtarget_vertex = "#ifdef USE_MORPHTARGETS\n	transformed *= morphTargetBaseInfluence;\n	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {\n		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];\n	}\n#endif";
var normal_fragment_begin = "float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;\n#ifdef FLAT_SHADED\n	vec3 fdx = dFdx( vViewPosition );\n	vec3 fdy = dFdy( vViewPosition );\n	vec3 normal = normalize( cross( fdx, fdy ) );\n#else\n	vec3 normal = normalize( vNormal );\n	#ifdef DOUBLE_SIDED\n		normal *= faceDirection;\n	#endif\n#endif\n#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )\n	#ifdef USE_TANGENT\n		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );\n	#else\n		mat3 tbn = getTangentFrame( - vViewPosition, normal,\n		#if defined( USE_NORMALMAP )\n			vNormalMapUv\n		#elif defined( USE_CLEARCOAT_NORMALMAP )\n			vClearcoatNormalMapUv\n		#else\n			vUv\n		#endif\n		);\n	#endif\n	#ifdef DOUBLE_SIDED\n		tbn[0] *= faceDirection;\n		tbn[1] *= faceDirection;\n	#endif\n#endif\n#ifdef USE_CLEARCOAT_NORMALMAP\n	#ifdef USE_TANGENT\n		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );\n	#else\n		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );\n	#endif\n	#ifdef DOUBLE_SIDED\n		tbn2[0] *= faceDirection;\n		tbn2[1] *= faceDirection;\n	#endif\n#endif\nvec3 nonPerturbedNormal = normal;";
var normal_fragment_maps = "#ifdef USE_NORMALMAP_OBJECTSPACE\n	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;\n	#ifdef FLIP_SIDED\n		normal = - normal;\n	#endif\n	#ifdef DOUBLE_SIDED\n		normal = normal * faceDirection;\n	#endif\n	normal = normalize( normalMatrix * normal );\n#elif defined( USE_NORMALMAP_TANGENTSPACE )\n	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;\n	#if defined( USE_PACKED_NORMALMAP )\n		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );\n	#endif\n	mapN.xy *= normalScale;\n	normal = normalize( tbn * mapN );\n#elif defined( USE_BUMPMAP )\n	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );\n#endif";
var normal_pars_fragment = "#ifndef FLAT_SHADED\n	varying vec3 vNormal;\n	#ifdef USE_TANGENT\n		varying vec3 vTangent;\n		varying vec3 vBitangent;\n	#endif\n#endif";
var normal_pars_vertex = "#ifndef FLAT_SHADED\n	varying vec3 vNormal;\n	#ifdef USE_TANGENT\n		varying vec3 vTangent;\n		varying vec3 vBitangent;\n	#endif\n#endif";
var normal_vertex = "#ifndef FLAT_SHADED\n	vNormal = normalize( transformedNormal );\n	#ifdef USE_TANGENT\n		vTangent = normalize( transformedTangent );\n		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );\n		#ifdef FLIP_SIDED\n			vBitangent = - vBitangent;\n		#endif\n	#endif\n#endif";
var normalmap_pars_fragment = "#ifdef USE_NORMALMAP\n	uniform sampler2D normalMap;\n	uniform vec2 normalScale;\n#endif\n#ifdef USE_NORMALMAP_OBJECTSPACE\n	uniform mat3 normalMatrix;\n#endif\n#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )\n	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {\n		vec3 q0 = dFdx( eye_pos.xyz );\n		vec3 q1 = dFdy( eye_pos.xyz );\n		vec2 st0 = dFdx( uv.st );\n		vec2 st1 = dFdy( uv.st );\n		vec3 N = surf_norm;\n		vec3 q1perp = cross( q1, N );\n		vec3 q0perp = cross( N, q0 );\n		vec3 T = q1perp * st0.x + q0perp * st1.x;\n		vec3 B = q1perp * st0.y + q0perp * st1.y;\n		float det = max( dot( T, T ), dot( B, B ) );\n		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );\n		return mat3( T * scale, B * scale, N );\n	}\n#endif";
var clearcoat_normal_fragment_begin = "#ifdef USE_CLEARCOAT\n	vec3 clearcoatNormal = nonPerturbedNormal;\n#endif";
var clearcoat_normal_fragment_maps = "#ifdef USE_CLEARCOAT_NORMALMAP\n	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;\n	clearcoatMapN.xy *= clearcoatNormalScale;\n	clearcoatNormal = normalize( tbn2 * clearcoatMapN );\n#endif";
var clearcoat_pars_fragment = "#ifdef USE_CLEARCOATMAP\n	uniform sampler2D clearcoatMap;\n#endif\n#ifdef USE_CLEARCOAT_NORMALMAP\n	uniform sampler2D clearcoatNormalMap;\n	uniform vec2 clearcoatNormalScale;\n#endif\n#ifdef USE_CLEARCOAT_ROUGHNESSMAP\n	uniform sampler2D clearcoatRoughnessMap;\n#endif";
var iridescence_pars_fragment = "#ifdef USE_IRIDESCENCEMAP\n	uniform sampler2D iridescenceMap;\n#endif\n#ifdef USE_IRIDESCENCE_THICKNESSMAP\n	uniform sampler2D iridescenceThicknessMap;\n#endif";
var opaque_fragment = "#ifdef OPAQUE\ndiffuseColor.a = 1.0;\n#endif\n#ifdef USE_TRANSMISSION\ndiffuseColor.a *= material.transmissionAlpha;\n#endif\ngl_FragColor = vec4( outgoingLight, diffuseColor.a );";
var packing = "vec3 packNormalToRGB( const in vec3 normal ) {\n	return normalize( normal ) * 0.5 + 0.5;\n}\nvec3 unpackRGBToNormal( const in vec3 rgb ) {\n	return 2.0 * rgb.xyz - 1.0;\n}\nconst float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;\nconst float Inv255 = 1. / 255.;\nconst vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );\nconst vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );\nconst vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );\nconst vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );\nvec4 packDepthToRGBA( const in float v ) {\n	if( v <= 0.0 )\n		return vec4( 0., 0., 0., 0. );\n	if( v >= 1.0 )\n		return vec4( 1., 1., 1., 1. );\n	float vuf;\n	float af = modf( v * PackFactors.a, vuf );\n	float bf = modf( vuf * ShiftRight8, vuf );\n	float gf = modf( vuf * ShiftRight8, vuf );\n	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );\n}\nvec3 packDepthToRGB( const in float v ) {\n	if( v <= 0.0 )\n		return vec3( 0., 0., 0. );\n	if( v >= 1.0 )\n		return vec3( 1., 1., 1. );\n	float vuf;\n	float bf = modf( v * PackFactors.b, vuf );\n	float gf = modf( vuf * ShiftRight8, vuf );\n	return vec3( vuf * Inv255, gf * PackUpscale, bf );\n}\nvec2 packDepthToRG( const in float v ) {\n	if( v <= 0.0 )\n		return vec2( 0., 0. );\n	if( v >= 1.0 )\n		return vec2( 1., 1. );\n	float vuf;\n	float gf = modf( v * 256., vuf );\n	return vec2( vuf * Inv255, gf );\n}\nfloat unpackRGBAToDepth( const in vec4 v ) {\n	return dot( v, UnpackFactors4 );\n}\nfloat unpackRGBToDepth( const in vec3 v ) {\n	return dot( v, UnpackFactors3 );\n}\nfloat unpackRGToDepth( const in vec2 v ) {\n	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;\n}\nvec4 pack2HalfToRGBA( const in vec2 v ) {\n	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );\n	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );\n}\nvec2 unpackRGBATo2Half( const in vec4 v ) {\n	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );\n}\nfloat viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {\n	return ( viewZ + near ) / ( near - far );\n}\nfloat orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {\n	#ifdef USE_REVERSED_DEPTH_BUFFER\n	\n		return depth * ( far - near ) - far;\n	#else\n		return depth * ( near - far ) - near;\n	#endif\n}\nfloat viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {\n	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );\n}\nfloat perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {\n	\n	#ifdef USE_REVERSED_DEPTH_BUFFER\n		return ( near * far ) / ( ( near - far ) * depth - near );\n	#else\n		return ( near * far ) / ( ( far - near ) * depth - far );\n	#endif\n}";
var premultiplied_alpha_fragment = "#ifdef PREMULTIPLIED_ALPHA\n	gl_FragColor.rgb *= gl_FragColor.a;\n#endif";
var project_vertex = "vec4 mvPosition = vec4( transformed, 1.0 );\n#ifdef USE_BATCHING\n	mvPosition = batchingMatrix * mvPosition;\n#endif\n#ifdef USE_INSTANCING\n	mvPosition = instanceMatrix * mvPosition;\n#endif\nmvPosition = modelViewMatrix * mvPosition;\ngl_Position = projectionMatrix * mvPosition;";
var dithering_fragment = "#ifdef DITHERING\n	gl_FragColor.rgb = dithering( gl_FragColor.rgb );\n#endif";
var dithering_pars_fragment = "#ifdef DITHERING\n	vec3 dithering( vec3 color ) {\n		float grid_position = rand( gl_FragCoord.xy );\n		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );\n		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );\n		return color + dither_shift_RGB;\n	}\n#endif";
var roughnessmap_fragment = "float roughnessFactor = roughness;\n#ifdef USE_ROUGHNESSMAP\n	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );\n	roughnessFactor *= texelRoughness.g;\n#endif";
var roughnessmap_pars_fragment = "#ifdef USE_ROUGHNESSMAP\n	uniform sampler2D roughnessMap;\n#endif";
var shadowmap_pars_fragment = "#if NUM_SPOT_LIGHT_COORDS > 0\n	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];\n#endif\n#if NUM_SPOT_LIGHT_MAPS > 0\n	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];\n#endif\n#ifdef USE_SHADOWMAP\n	#if NUM_SUN_LIGHT_SHADOWS > 0\n		#define SUN_LIGHT_CASCADES 2\n		#if defined( SHADOWMAP_TYPE_PCF )\n			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];\n		#else\n			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];\n		#endif\n		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];\n		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];\n		varying vec4 vSunShadowWorldPosition;\n		varying vec3 vSunShadowWorldNormal;\n		struct SunLightShadow {\n			float shadowIntensity;\n			float shadowBias;\n			float shadowNormalBias;\n			float shadowRadius;\n			vec2 shadowMapSize;\n		};\n		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];\n	#endif\n	#if NUM_DIR_LIGHT_SHADOWS > 0\n		#if defined( SHADOWMAP_TYPE_PCF )\n			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];\n		#else\n			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];\n		#endif\n		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];\n		struct DirectionalLightShadow {\n			float shadowIntensity;\n			float shadowBias;\n			float shadowNormalBias;\n			float shadowRadius;\n			vec2 shadowMapSize;\n		};\n		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];\n	#endif\n	#if NUM_SPOT_LIGHT_SHADOWS > 0\n		#if defined( SHADOWMAP_TYPE_PCF )\n			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];\n		#else\n			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];\n		#endif\n		struct SpotLightShadow {\n			float shadowIntensity;\n			float shadowBias;\n			float shadowNormalBias;\n			float shadowRadius;\n			vec2 shadowMapSize;\n		};\n		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];\n	#endif\n	#if NUM_POINT_LIGHT_SHADOWS > 0\n		#if defined( SHADOWMAP_TYPE_PCF )\n			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];\n		#elif defined( SHADOWMAP_TYPE_BASIC )\n			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];\n		#endif\n		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];\n		struct PointLightShadow {\n			float shadowIntensity;\n			float shadowBias;\n			float shadowNormalBias;\n			float shadowRadius;\n			vec2 shadowMapSize;\n			float shadowCameraNear;\n			float shadowCameraFar;\n		};\n		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];\n	#endif\n	#if defined( SHADOWMAP_TYPE_PCF )\n		float interleavedGradientNoise( vec2 position ) {\n			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );\n		}\n		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {\n			const float goldenAngle = 2.399963229728653;\n			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );\n			float theta = float( sampleIndex ) * goldenAngle + phi;\n			return vec2( cos( theta ), sin( theta ) ) * r;\n		}\n	#endif\n	#if defined( SHADOWMAP_TYPE_PCF )\n		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {\n			float shadow = 1.0;\n			shadowCoord.xyz /= shadowCoord.w;\n			#ifdef USE_REVERSED_DEPTH_BUFFER\n				shadowCoord.z -= shadowBias;\n			#else\n				shadowCoord.z += shadowBias;\n			#endif\n			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;\n			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;\n			if ( frustumTest ) {\n				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;\n				vec2 radius = shadowRadius * texelSize;\n				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;\n				shadow = (\n					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +\n					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +\n					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +\n					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +\n					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )\n				) * 0.2;\n			}\n			return mix( 1.0, shadow, shadowIntensity );\n		}\n	#elif defined( SHADOWMAP_TYPE_VSM )\n		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {\n			float shadow = 1.0;\n			shadowCoord.xyz /= shadowCoord.w;\n			#ifdef USE_REVERSED_DEPTH_BUFFER\n				shadowCoord.z -= shadowBias;\n			#else\n				shadowCoord.z += shadowBias;\n			#endif\n			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;\n			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;\n			if ( frustumTest ) {\n				vec2 distribution = textureLod( shadowMap, shadowCoord.xy, 0.0 ).rg;\n				float mean = distribution.x;\n				float variance = distribution.y * distribution.y;\n				#ifdef USE_REVERSED_DEPTH_BUFFER\n					float hard_shadow = step( mean, shadowCoord.z );\n				#else\n					float hard_shadow = step( shadowCoord.z, mean );\n				#endif\n				\n				if ( hard_shadow == 1.0 ) {\n					shadow = 1.0;\n				} else {\n					variance = max( variance, 0.0000001 );\n					float d = shadowCoord.z - mean;\n					float p_max = variance / ( variance + d * d );\n					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );\n					shadow = max( hard_shadow, p_max );\n				}\n			}\n			return mix( 1.0, shadow, shadowIntensity );\n		}\n	#else\n		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {\n			float shadow = 1.0;\n			shadowCoord.xyz /= shadowCoord.w;\n			#ifdef USE_REVERSED_DEPTH_BUFFER\n				shadowCoord.z -= shadowBias;\n			#else\n				shadowCoord.z += shadowBias;\n			#endif\n			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;\n			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;\n			if ( frustumTest ) {\n				float depth = textureLod( shadowMap, shadowCoord.xy, 0.0 ).r;\n				#ifdef USE_REVERSED_DEPTH_BUFFER\n					shadow = step( depth, shadowCoord.z );\n				#else\n					shadow = step( shadowCoord.z, depth );\n				#endif\n			}\n			return mix( 1.0, shadow, shadowIntensity );\n		}\n	#endif\n	#if NUM_SUN_LIGHT_SHADOWS > 0\n		float getSunShadow(\n			#if defined( SHADOWMAP_TYPE_PCF )\n				sampler2DShadow shadowMap,\n			#else\n				sampler2D shadowMap,\n			#endif\n			SunLightShadow sunLightShadow,\n			int shadowIndex\n		) {\n			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );\n			float viewDepth = vSunShadowWorldPosition.w;\n			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;\n			float shadow = 1.0;\n			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {\n				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];\n				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {\n					float cascadeShadow = getShadow(\n						shadowMap,\n						sunLightShadow.shadowMapSize,\n						sunLightShadow.shadowIntensity,\n						sunLightShadow.shadowBias,\n						sunLightShadow.shadowRadius,\n						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition\n					);\n					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );\n				}\n			}\n			return shadow;\n		}\n	#endif\n	#if NUM_POINT_LIGHT_SHADOWS > 0\n	#if defined( SHADOWMAP_TYPE_PCF )\n	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {\n		float shadow = 1.0;\n		vec3 lightToPosition = shadowCoord.xyz;\n		vec3 bd3D = normalize( lightToPosition );\n		vec3 absVec = abs( lightToPosition );\n		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );\n		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {\n			float lightDistance = length( lightToPosition );\n			float depthRange = shadowCameraFar - shadowCameraNear;\n			#ifdef USE_REVERSED_DEPTH_BUFFER\n				float depthA = - shadowCameraNear / depthRange - shadowBias;\n				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );\n			#else\n				float depthA = shadowCameraFar / depthRange + shadowBias;\n				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );\n			#endif\n			float texelSize = shadowRadius / shadowMapSize.x;\n			vec3 absDir = abs( bd3D );\n			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );\n			tangent = normalize( cross( bd3D, tangent ) );\n			vec3 bitangent = cross( bd3D, tangent );\n			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;\n			shadow = 0.0;\n			for ( int i = 0; i < 5; i ++ ) {\n				vec2 offset = vogelDiskSample( i, 5, phi );\n				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;\n				vec3 absDirection = abs( direction );\n				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );\n				shadow += texture( shadowMap, vec4( direction, dp ) );\n			}\n			shadow *= 0.2;\n		}\n		return mix( 1.0, shadow, shadowIntensity );\n	}\n	#elif defined( SHADOWMAP_TYPE_BASIC )\n	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {\n		float shadow = 1.0;\n		vec3 lightToPosition = shadowCoord.xyz;\n		vec3 absVec = abs( lightToPosition );\n		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );\n		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {\n			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );\n			dp += shadowBias;\n			vec3 bd3D = normalize( lightToPosition );\n			float depth = textureLod( shadowMap, bd3D, 0.0 ).r;\n			#ifdef USE_REVERSED_DEPTH_BUFFER\n				depth = 1.0 - depth;\n			#endif\n			shadow = step( dp, depth );\n		}\n		return mix( 1.0, shadow, shadowIntensity );\n	}\n	#endif\n	#endif\n#endif";
var shadowmap_pars_vertex = "#if NUM_SPOT_LIGHT_COORDS > 0\n	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];\n	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];\n#endif\n#ifdef USE_SHADOWMAP\n	#if NUM_SUN_LIGHT_SHADOWS > 0\n		varying vec4 vSunShadowWorldPosition;\n		varying vec3 vSunShadowWorldNormal;\n	#endif\n	#if NUM_DIR_LIGHT_SHADOWS > 0\n		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];\n		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];\n		struct DirectionalLightShadow {\n			float shadowIntensity;\n			float shadowBias;\n			float shadowNormalBias;\n			float shadowRadius;\n			vec2 shadowMapSize;\n		};\n		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];\n	#endif\n	#if NUM_SPOT_LIGHT_SHADOWS > 0\n		struct SpotLightShadow {\n			float shadowIntensity;\n			float shadowBias;\n			float shadowNormalBias;\n			float shadowRadius;\n			vec2 shadowMapSize;\n		};\n		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];\n	#endif\n	#if NUM_POINT_LIGHT_SHADOWS > 0\n		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];\n		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];\n		struct PointLightShadow {\n			float shadowIntensity;\n			float shadowBias;\n			float shadowNormalBias;\n			float shadowRadius;\n			vec2 shadowMapSize;\n			float shadowCameraNear;\n			float shadowCameraFar;\n		};\n		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];\n	#endif\n#endif";
var shadowmap_vertex = "#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )\n	#ifdef HAS_NORMAL\n		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );\n	#else\n		vec3 shadowWorldNormal = vec3( 0.0 );\n	#endif\n	vec4 shadowWorldPosition;\n#endif\n#if defined( USE_SHADOWMAP )\n	#if NUM_SUN_LIGHT_SHADOWS > 0\n		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );\n		vSunShadowWorldNormal = shadowWorldNormal;\n	#endif\n	#if NUM_DIR_LIGHT_SHADOWS > 0\n		#pragma unroll_loop_start\n		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {\n			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );\n			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;\n		}\n		#pragma unroll_loop_end\n	#endif\n	#if NUM_POINT_LIGHT_SHADOWS > 0\n		#pragma unroll_loop_start\n		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {\n			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );\n			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;\n		}\n		#pragma unroll_loop_end\n	#endif\n#endif\n#if NUM_SPOT_LIGHT_COORDS > 0\n	#pragma unroll_loop_start\n	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {\n		shadowWorldPosition = worldPosition;\n		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )\n			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;\n		#endif\n		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;\n	}\n	#pragma unroll_loop_end\n#endif";
var shadowmask_pars_fragment = "float getShadowMask() {\n	float shadow = 1.0;\n	#ifdef USE_SHADOWMAP\n	#if NUM_SUN_LIGHT_SHADOWS > 0\n	SunLightShadow sunLight;\n	#pragma unroll_loop_start\n	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {\n		sunLight = sunLightShadows[ i ];\n		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;\n	}\n	#pragma unroll_loop_end\n	#endif\n	#if NUM_DIR_LIGHT_SHADOWS > 0\n	DirectionalLightShadow directionalLight;\n	#pragma unroll_loop_start\n	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {\n		directionalLight = directionalLightShadows[ i ];\n		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;\n	}\n	#pragma unroll_loop_end\n	#endif\n	#if NUM_SPOT_LIGHT_SHADOWS > 0\n	SpotLightShadow spotLight;\n	#pragma unroll_loop_start\n	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {\n		spotLight = spotLightShadows[ i ];\n		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;\n	}\n	#pragma unroll_loop_end\n	#endif\n	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )\n	PointLightShadow pointLight;\n	#pragma unroll_loop_start\n	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {\n		pointLight = pointLightShadows[ i ];\n		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;\n	}\n	#pragma unroll_loop_end\n	#endif\n	#endif\n	return shadow;\n}";
var skinbase_vertex = "#ifdef USE_SKINNING\n	mat4 boneMatX = getBoneMatrix( skinIndex.x );\n	mat4 boneMatY = getBoneMatrix( skinIndex.y );\n	mat4 boneMatZ = getBoneMatrix( skinIndex.z );\n	mat4 boneMatW = getBoneMatrix( skinIndex.w );\n#endif";
var skinning_pars_vertex = "#ifdef USE_SKINNING\n	uniform mat4 bindMatrix;\n	uniform mat4 bindMatrixInverse;\n	uniform highp sampler2D boneTexture;\n	mat4 getBoneMatrix( const in float i ) {\n		int size = textureSize( boneTexture, 0 ).x;\n		int j = int( i ) * 4;\n		int x = j % size;\n		int y = j / size;\n		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );\n		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );\n		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );\n		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );\n		return mat4( v1, v2, v3, v4 );\n	}\n#endif";
var skinning_vertex = "#ifdef USE_SKINNING\n	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );\n	vec4 skinned = vec4( 0.0 );\n	skinned += boneMatX * skinVertex * skinWeight.x;\n	skinned += boneMatY * skinVertex * skinWeight.y;\n	skinned += boneMatZ * skinVertex * skinWeight.z;\n	skinned += boneMatW * skinVertex * skinWeight.w;\n	transformed = ( bindMatrixInverse * skinned ).xyz;\n#endif";
var skinnormal_vertex = "#ifdef USE_SKINNING\n	mat4 skinMatrix = mat4( 0.0 );\n	skinMatrix += skinWeight.x * boneMatX;\n	skinMatrix += skinWeight.y * boneMatY;\n	skinMatrix += skinWeight.z * boneMatZ;\n	skinMatrix += skinWeight.w * boneMatW;\n	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;\n	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;\n	#ifdef USE_TANGENT\n		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;\n	#endif\n#endif";
var specularmap_fragment = "float specularStrength;\n#ifdef USE_SPECULARMAP\n	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );\n	specularStrength = texelSpecular.r;\n#else\n	specularStrength = 1.0;\n#endif";
var specularmap_pars_fragment = "#ifdef USE_SPECULARMAP\n	uniform sampler2D specularMap;\n#endif";
var tonemapping_fragment = "#if defined( TONE_MAPPING )\n	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );\n#endif";
var tonemapping_pars_fragment = "#ifndef saturate\n#define saturate( a ) clamp( a, 0.0, 1.0 )\n#endif\nuniform float toneMappingExposure;\nvec3 LinearToneMapping( vec3 color ) {\n	return saturate( toneMappingExposure * color );\n}\nvec3 ReinhardToneMapping( vec3 color ) {\n	color *= toneMappingExposure;\n	return saturate( color / ( vec3( 1.0 ) + color ) );\n}\nvec3 CineonToneMapping( vec3 color ) {\n	color *= toneMappingExposure;\n	color = max( vec3( 0.0 ), color - 0.004 );\n	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );\n}\nvec3 RRTAndODTFit( vec3 v ) {\n	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;\n	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;\n	return a / b;\n}\nvec3 ACESFilmicToneMapping( vec3 color ) {\n	const mat3 ACESInputMat = mat3(\n		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),\n		vec3( 0.04823, 0.01566, 0.83777 )\n	);\n	const mat3 ACESOutputMat = mat3(\n		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),\n		vec3( -0.07367, -0.00605,  1.07602 )\n	);\n	color *= toneMappingExposure / 0.6;\n	color = ACESInputMat * color;\n	color = RRTAndODTFit( color );\n	color = ACESOutputMat * color;\n	return saturate( color );\n}\nconst mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(\n	vec3( 1.6605, - 0.1246, - 0.0182 ),\n	vec3( - 0.5876, 1.1329, - 0.1006 ),\n	vec3( - 0.0728, - 0.0083, 1.1187 )\n);\nconst mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(\n	vec3( 0.6274, 0.0691, 0.0164 ),\n	vec3( 0.3293, 0.9195, 0.0880 ),\n	vec3( 0.0433, 0.0113, 0.8956 )\n);\nvec3 agxDefaultContrastApprox( vec3 x ) {\n	vec3 x2 = x * x;\n	vec3 x4 = x2 * x2;\n	return + 15.5 * x4 * x2\n		- 40.14 * x4 * x\n		+ 31.96 * x4\n		- 6.868 * x2 * x\n		+ 0.4298 * x2\n		+ 0.1191 * x\n		- 0.00232;\n}\nvec3 AgXToneMapping( vec3 color ) {\n	const mat3 AgXInsetMatrix = mat3(\n		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),\n		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),\n		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )\n	);\n	const mat3 AgXOutsetMatrix = mat3(\n		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),\n		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),\n		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )\n	);\n	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;\n	color *= toneMappingExposure;\n	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;\n	color = AgXInsetMatrix * color;\n	color = max( color, 1e-10 );	color = log2( color );\n	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );\n	color = clamp( color, 0.0, 1.0 );\n	color = agxDefaultContrastApprox( color );\n	color = AgXOutsetMatrix * color;\n	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );\n	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;\n	color = clamp( color, 0.0, 1.0 );\n	return color;\n}\nvec3 NeutralToneMapping( vec3 color ) {\n	const float StartCompression = 0.8 - 0.04;\n	const float Desaturation = 0.15;\n	color *= toneMappingExposure;\n	float x = min( color.r, min( color.g, color.b ) );\n	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;\n	color -= offset;\n	float peak = max( color.r, max( color.g, color.b ) );\n	if ( peak < StartCompression ) return color;\n	float d = 1. - StartCompression;\n	float newPeak = 1. - d * d / ( peak + d - StartCompression );\n	color *= newPeak / peak;\n	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );\n	return mix( color, vec3( newPeak ), g );\n}\nvec3 CustomToneMapping( vec3 color ) { return color; }";
var transmission_fragment = "#ifdef USE_TRANSMISSION\n	material.transmission = transmission;\n	material.transmissionAlpha = 1.0;\n	material.thickness = thickness;\n	material.attenuationDistance = attenuationDistance;\n	material.attenuationColor = attenuationColor;\n	#ifdef USE_TRANSMISSIONMAP\n		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;\n	#endif\n	#ifdef USE_THICKNESSMAP\n		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;\n	#endif\n	vec3 pos = vWorldPosition;\n	vec3 v = normalize( cameraPosition - pos );\n	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );\n	vec4 transmitted = getIBLVolumeRefraction(\n		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,\n		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,\n		material.attenuationColor, material.attenuationDistance );\n	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );\n	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );\n#endif";
var transmission_pars_fragment = "#ifdef USE_TRANSMISSION\n	uniform float transmission;\n	uniform float thickness;\n	uniform float attenuationDistance;\n	uniform vec3 attenuationColor;\n	#ifdef USE_TRANSMISSIONMAP\n		uniform sampler2D transmissionMap;\n	#endif\n	#ifdef USE_THICKNESSMAP\n		uniform sampler2D thicknessMap;\n	#endif\n	uniform vec2 transmissionSamplerSize;\n	uniform sampler2D transmissionSamplerMap;\n	uniform mat4 modelMatrix;\n	uniform mat4 projectionMatrix;\n	varying vec3 vWorldPosition;\n	float w0( float a ) {\n		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );\n	}\n	float w1( float a ) {\n		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );\n	}\n	float w2( float a ){\n		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );\n	}\n	float w3( float a ) {\n		return ( 1.0 / 6.0 ) * ( a * a * a );\n	}\n	float g0( float a ) {\n		return w0( a ) + w1( a );\n	}\n	float g1( float a ) {\n		return w2( a ) + w3( a );\n	}\n	float h0( float a ) {\n		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );\n	}\n	float h1( float a ) {\n		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );\n	}\n	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {\n		uv = uv * texelSize.zw + 0.5;\n		vec2 iuv = floor( uv );\n		vec2 fuv = fract( uv );\n		float g0x = g0( fuv.x );\n		float g1x = g1( fuv.x );\n		float h0x = h0( fuv.x );\n		float h1x = h1( fuv.x );\n		float h0y = h0( fuv.y );\n		float h1y = h1( fuv.y );\n		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;\n		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;\n		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;\n		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;\n		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +\n			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );\n	}\n	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {\n		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );\n		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );\n		vec2 fLodSizeInv = 1.0 / fLodSize;\n		vec2 cLodSizeInv = 1.0 / cLodSize;\n		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );\n		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );\n		return mix( fSample, cSample, fract( lod ) );\n	}\n	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {\n		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );\n		vec3 modelScale;\n		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );\n		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );\n		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );\n		return normalize( refractionVector ) * thickness * modelScale;\n	}\n	float applyIorToRoughness( const in float roughness, const in float ior ) {\n		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );\n	}\n	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {\n		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );\n		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );\n	}\n	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {\n		if ( isinf( attenuationDistance ) ) {\n			return vec3( 1.0 );\n		} else {\n			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;\n			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;\n		}\n	}\n	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,\n		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,\n		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,\n		const in vec3 attenuationColor, const in float attenuationDistance ) {\n		vec4 transmittedLight;\n		vec3 transmittance;\n		#ifdef USE_DISPERSION\n			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;\n			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );\n			for ( int i = 0; i < 3; i ++ ) {\n				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );\n				vec3 refractedRayExit = position + transmissionRay;\n				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );\n				vec2 refractionCoords = ndcPos.xy / ndcPos.w;\n				refractionCoords += 1.0;\n				refractionCoords /= 2.0;\n				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );\n				transmittedLight[ i ] = transmissionSample[ i ];\n				transmittedLight.a += transmissionSample.a;\n				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];\n			}\n			transmittedLight.a /= 3.0;\n		#else\n			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );\n			vec3 refractedRayExit = position + transmissionRay;\n			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );\n			vec2 refractionCoords = ndcPos.xy / ndcPos.w;\n			refractionCoords += 1.0;\n			refractionCoords /= 2.0;\n			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );\n			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );\n		#endif\n		vec3 attenuatedColor = transmittance * transmittedLight.rgb;\n		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );\n		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;\n		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );\n	}\n#endif";
var uv_pars_fragment = "#if defined( USE_UV ) || defined( USE_ANISOTROPY )\n	varying vec2 vUv;\n#endif\n#ifdef USE_MAP\n	varying vec2 vMapUv;\n#endif\n#ifdef USE_ALPHAMAP\n	varying vec2 vAlphaMapUv;\n#endif\n#ifdef USE_LIGHTMAP\n	varying vec2 vLightMapUv;\n#endif\n#ifdef USE_AOMAP\n	varying vec2 vAoMapUv;\n#endif\n#ifdef USE_BUMPMAP\n	varying vec2 vBumpMapUv;\n#endif\n#ifdef USE_NORMALMAP\n	varying vec2 vNormalMapUv;\n#endif\n#ifdef USE_EMISSIVEMAP\n	varying vec2 vEmissiveMapUv;\n#endif\n#ifdef USE_METALNESSMAP\n	varying vec2 vMetalnessMapUv;\n#endif\n#ifdef USE_ROUGHNESSMAP\n	varying vec2 vRoughnessMapUv;\n#endif\n#ifdef USE_DIFFUSE_ROUGHNESSMAP\n	varying vec2 vDiffuseRoughnessMapUv;\n#endif\n#ifdef USE_ANISOTROPYMAP\n	varying vec2 vAnisotropyMapUv;\n#endif\n#ifdef USE_CLEARCOATMAP\n	varying vec2 vClearcoatMapUv;\n#endif\n#ifdef USE_CLEARCOAT_NORMALMAP\n	varying vec2 vClearcoatNormalMapUv;\n#endif\n#ifdef USE_CLEARCOAT_ROUGHNESSMAP\n	varying vec2 vClearcoatRoughnessMapUv;\n#endif\n#ifdef USE_IRIDESCENCEMAP\n	varying vec2 vIridescenceMapUv;\n#endif\n#ifdef USE_IRIDESCENCE_THICKNESSMAP\n	varying vec2 vIridescenceThicknessMapUv;\n#endif\n#ifdef USE_SHEEN_COLORMAP\n	varying vec2 vSheenColorMapUv;\n#endif\n#ifdef USE_SHEEN_ROUGHNESSMAP\n	varying vec2 vSheenRoughnessMapUv;\n#endif\n#ifdef USE_SPECULARMAP\n	varying vec2 vSpecularMapUv;\n#endif\n#ifdef USE_SPECULAR_COLORMAP\n	varying vec2 vSpecularColorMapUv;\n#endif\n#ifdef USE_SPECULAR_INTENSITYMAP\n	varying vec2 vSpecularIntensityMapUv;\n#endif\n#ifdef USE_TRANSMISSIONMAP\n	uniform mat3 transmissionMapTransform;\n	varying vec2 vTransmissionMapUv;\n#endif\n#ifdef USE_THICKNESSMAP\n	uniform mat3 thicknessMapTransform;\n	varying vec2 vThicknessMapUv;\n#endif";
var uv_pars_vertex = "#if defined( USE_UV ) || defined( USE_ANISOTROPY )\n	varying vec2 vUv;\n#endif\n#ifdef USE_MAP\n	uniform mat3 mapTransform;\n	varying vec2 vMapUv;\n#endif\n#ifdef USE_ALPHAMAP\n	uniform mat3 alphaMapTransform;\n	varying vec2 vAlphaMapUv;\n#endif\n#ifdef USE_LIGHTMAP\n	uniform mat3 lightMapTransform;\n	varying vec2 vLightMapUv;\n#endif\n#ifdef USE_AOMAP\n	uniform mat3 aoMapTransform;\n	varying vec2 vAoMapUv;\n#endif\n#ifdef USE_BUMPMAP\n	uniform mat3 bumpMapTransform;\n	varying vec2 vBumpMapUv;\n#endif\n#ifdef USE_NORMALMAP\n	uniform mat3 normalMapTransform;\n	varying vec2 vNormalMapUv;\n#endif\n#ifdef USE_DISPLACEMENTMAP\n	uniform mat3 displacementMapTransform;\n	varying vec2 vDisplacementMapUv;\n#endif\n#ifdef USE_EMISSIVEMAP\n	uniform mat3 emissiveMapTransform;\n	varying vec2 vEmissiveMapUv;\n#endif\n#ifdef USE_METALNESSMAP\n	uniform mat3 metalnessMapTransform;\n	varying vec2 vMetalnessMapUv;\n#endif\n#ifdef USE_ROUGHNESSMAP\n	uniform mat3 roughnessMapTransform;\n	varying vec2 vRoughnessMapUv;\n#endif\n#ifdef USE_DIFFUSE_ROUGHNESSMAP\n	uniform mat3 diffuseRoughnessMapTransform;\n	varying vec2 vDiffuseRoughnessMapUv;\n#endif\n#ifdef USE_ANISOTROPYMAP\n	uniform mat3 anisotropyMapTransform;\n	varying vec2 vAnisotropyMapUv;\n#endif\n#ifdef USE_CLEARCOATMAP\n	uniform mat3 clearcoatMapTransform;\n	varying vec2 vClearcoatMapUv;\n#endif\n#ifdef USE_CLEARCOAT_NORMALMAP\n	uniform mat3 clearcoatNormalMapTransform;\n	varying vec2 vClearcoatNormalMapUv;\n#endif\n#ifdef USE_CLEARCOAT_ROUGHNESSMAP\n	uniform mat3 clearcoatRoughnessMapTransform;\n	varying vec2 vClearcoatRoughnessMapUv;\n#endif\n#ifdef USE_SHEEN_COLORMAP\n	uniform mat3 sheenColorMapTransform;\n	varying vec2 vSheenColorMapUv;\n#endif\n#ifdef USE_SHEEN_ROUGHNESSMAP\n	uniform mat3 sheenRoughnessMapTransform;\n	varying vec2 vSheenRoughnessMapUv;\n#endif\n#ifdef USE_IRIDESCENCEMAP\n	uniform mat3 iridescenceMapTransform;\n	varying vec2 vIridescenceMapUv;\n#endif\n#ifdef USE_IRIDESCENCE_THICKNESSMAP\n	uniform mat3 iridescenceThicknessMapTransform;\n	varying vec2 vIridescenceThicknessMapUv;\n#endif\n#ifdef USE_SPECULARMAP\n	uniform mat3 specularMapTransform;\n	varying vec2 vSpecularMapUv;\n#endif\n#ifdef USE_SPECULAR_COLORMAP\n	uniform mat3 specularColorMapTransform;\n	varying vec2 vSpecularColorMapUv;\n#endif\n#ifdef USE_SPECULAR_INTENSITYMAP\n	uniform mat3 specularIntensityMapTransform;\n	varying vec2 vSpecularIntensityMapUv;\n#endif\n#ifdef USE_TRANSMISSIONMAP\n	uniform mat3 transmissionMapTransform;\n	varying vec2 vTransmissionMapUv;\n#endif\n#ifdef USE_THICKNESSMAP\n	uniform mat3 thicknessMapTransform;\n	varying vec2 vThicknessMapUv;\n#endif";
var uv_vertex = "#if defined( USE_UV ) || defined( USE_ANISOTROPY )\n	vUv = vec3( uv, 1 ).xy;\n#endif\n#ifdef USE_MAP\n	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_ALPHAMAP\n	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_LIGHTMAP\n	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_AOMAP\n	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_BUMPMAP\n	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_NORMALMAP\n	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_DISPLACEMENTMAP\n	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_EMISSIVEMAP\n	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_METALNESSMAP\n	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_ROUGHNESSMAP\n	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_DIFFUSE_ROUGHNESSMAP\n	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_ANISOTROPYMAP\n	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_CLEARCOATMAP\n	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_CLEARCOAT_NORMALMAP\n	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_CLEARCOAT_ROUGHNESSMAP\n	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_IRIDESCENCEMAP\n	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_IRIDESCENCE_THICKNESSMAP\n	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_SHEEN_COLORMAP\n	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_SHEEN_ROUGHNESSMAP\n	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_SPECULARMAP\n	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_SPECULAR_COLORMAP\n	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_SPECULAR_INTENSITYMAP\n	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_TRANSMISSIONMAP\n	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;\n#endif\n#ifdef USE_THICKNESSMAP\n	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;\n#endif";
var worldpos_vertex = "#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0\n	vec4 worldPosition = vec4( transformed, 1.0 );\n	#ifdef USE_BATCHING\n		worldPosition = batchingMatrix * worldPosition;\n	#endif\n	#ifdef USE_INSTANCING\n		worldPosition = instanceMatrix * worldPosition;\n	#endif\n	worldPosition = modelMatrix * worldPosition;\n#endif";
var vertex$h = "varying vec2 vUv;\nuniform mat3 uvTransform;\nvoid main() {\n	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;\n	gl_Position = vec4( position.xy, 1.0, 1.0 );\n}";
var fragment$h = "uniform sampler2D t2D;\nuniform float backgroundIntensity;\nvarying vec2 vUv;\nvoid main() {\n	vec4 texColor = texture2D( t2D, vUv );\n	#ifdef DECODE_VIDEO_TEXTURE\n		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );\n	#endif\n	texColor.rgb *= backgroundIntensity;\n	gl_FragColor = texColor;\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n}";
var vertex$g = "varying vec3 vWorldDirection;\n#include <common>\nvoid main() {\n	vWorldDirection = transformDirection( position, modelMatrix );\n	#include <begin_vertex>\n	#include <project_vertex>\n	gl_Position.z = gl_Position.w;\n}";
var fragment$g = "uniform float backgroundBlurriness;\nuniform float backgroundIntensity;\nuniform mat3 backgroundRotation;\nvarying vec3 vWorldDirection;\n#include <envmap_common_pars_fragment>\n#ifndef ENVMAP_TYPE_PMREM\nvec3 cubeDirection( int axis, float side, vec2 uv ) {\n	vec3 d = vec3( 2.0 * uv - 1.0, side );\n	return axis == 0 ? d.zxy : axis == 1 ? d.yzx : d;\n}\nvec4 sampleBlurred( vec3 direction ) {\n	vec3 a = abs( direction );\n	int axis = a.x > a.z && a.x > a.y ? 0 : a.z > a.y ? 2 : 1;\n	vec3 d = direction / max( max( a.x, a.y ), a.z );\n	float side = d[ axis ];\n	vec2 uv = 0.5 * ( axis == 0 ? d.yz : axis == 1 ? d.zx : d.xy ) + 0.5;\n	float size = float( textureSize( envMap, 0 ).x );\n	vec2 p = uv * size - 0.5;\n	vec2 i = floor( p );\n	vec2 f = p - i;\n	vec2 s1 = ( 1.0 + f * ( 3.0 + f * ( 3.0 - 2.0 * f ) ) ) / 6.0;\n	vec2 s0 = 1.0 - s1;\n	vec2 q = 1.0 - f;\n	vec2 t0 = ( i + 0.5 - q * q * q / ( 6.0 * s0 ) ) / size;\n	vec2 t1 = ( i + 1.5 + f * f * f / ( 6.0 * s1 ) ) / size;\n	return mix(\n		mix( textureCube( envMap, cubeDirection( axis, side, t0 ) ), textureCube( envMap, cubeDirection( axis, side, vec2( t1.x, t0.y ) ) ), s1.x ),\n		mix( textureCube( envMap, cubeDirection( axis, side, vec2( t0.x, t1.y ) ) ), textureCube( envMap, cubeDirection( axis, side, t1 ) ), s1.x ),\n		s1.y\n	);\n}\n#endif\nvoid main() {\n	#ifdef ENVMAP_TYPE_PMREM\n		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );\n	#else\n		vec3 direction = backgroundRotation * vWorldDirection;\n		vec4 texColor;\n		if ( backgroundBlurriness > 0.0 ) {\n			texColor = sampleBlurred( direction );\n		} else {\n			texColor = textureCube( envMap, direction );\n		}\n	#endif\n	texColor.rgb *= backgroundIntensity;\n	gl_FragColor = texColor;\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n}";
var vertex$f = "varying vec3 vWorldDirection;\n#include <common>\nvoid main() {\n	vWorldDirection = transformDirection( position, modelMatrix );\n	#include <begin_vertex>\n	#include <project_vertex>\n	gl_Position.z = gl_Position.w;\n}";
var fragment$f = "uniform samplerCube tCube;\nuniform float tFlip;\nuniform float opacity;\nvarying vec3 vWorldDirection;\nvoid main() {\n	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );\n	gl_FragColor = texColor;\n	gl_FragColor.a *= opacity;\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n}";
var vertex$e = "#include <common>\n#include <batching_pars_vertex>\n#include <uv_pars_vertex>\n#include <displacementmap_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <skinning_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <clipping_planes_pars_vertex>\nvarying vec2 vHighPrecisionZW;\nvoid main() {\n	#include <uv_vertex>\n	#include <batching_vertex>\n	#include <skinbase_vertex>\n	#include <morphinstance_vertex>\n	#ifdef USE_DISPLACEMENTMAP\n		#include <beginnormal_vertex>\n		#include <morphnormal_vertex>\n		#include <skinnormal_vertex>\n	#endif\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <skinning_vertex>\n	#include <displacementmap_vertex>\n	#include <project_vertex>\n	#include <logdepthbuf_vertex>\n	#include <clipping_planes_vertex>\n	vHighPrecisionZW = gl_Position.zw;\n}";
var fragment$e = "#if DEPTH_PACKING == 3200\n	uniform float opacity;\n#endif\n#include <common>\n#include <packing>\n#include <uv_pars_fragment>\n#include <map_pars_fragment>\n#include <alphamap_pars_fragment>\n#include <alphatest_pars_fragment>\n#include <alphahash_pars_fragment>\n#include <logdepthbuf_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvarying vec2 vHighPrecisionZW;\nvoid main() {\n	vec4 diffuseColor = vec4( 1.0 );\n	#include <clipping_planes_fragment>\n	#if DEPTH_PACKING == 3200\n		diffuseColor.a = opacity;\n	#endif\n	#include <map_fragment>\n	#include <alphamap_fragment>\n	#include <alphatest_fragment>\n	#include <alphahash_fragment>\n	#include <logdepthbuf_fragment>\n	#ifdef USE_REVERSED_DEPTH_BUFFER\n		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];\n	#else\n		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;\n	#endif\n	#if DEPTH_PACKING == 3200\n		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );\n	#elif DEPTH_PACKING == 3201\n		gl_FragColor = packDepthToRGBA( fragCoordZ );\n	#elif DEPTH_PACKING == 3202\n		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );\n	#elif DEPTH_PACKING == 3203\n		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );\n	#endif\n}";
var vertex$d = "#define DISTANCE\nvarying vec3 vWorldPosition;\n#include <common>\n#include <batching_pars_vertex>\n#include <uv_pars_vertex>\n#include <displacementmap_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <skinning_pars_vertex>\n#include <clipping_planes_pars_vertex>\nvoid main() {\n	#include <uv_vertex>\n	#include <batching_vertex>\n	#include <skinbase_vertex>\n	#include <morphinstance_vertex>\n	#ifdef USE_DISPLACEMENTMAP\n		#include <beginnormal_vertex>\n		#include <morphnormal_vertex>\n		#include <skinnormal_vertex>\n	#endif\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <skinning_vertex>\n	#include <displacementmap_vertex>\n	#include <project_vertex>\n	#include <worldpos_vertex>\n	#include <clipping_planes_vertex>\n	vWorldPosition = worldPosition.xyz;\n}";
var fragment$d = "#define DISTANCE\nuniform vec3 referencePosition;\nuniform float nearDistance;\nuniform float farDistance;\nvarying vec3 vWorldPosition;\n#include <common>\n#include <uv_pars_fragment>\n#include <map_pars_fragment>\n#include <alphamap_pars_fragment>\n#include <alphatest_pars_fragment>\n#include <alphahash_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvoid main() {\n	vec4 diffuseColor = vec4( 1.0 );\n	#include <clipping_planes_fragment>\n	#include <map_fragment>\n	#include <alphamap_fragment>\n	#include <alphatest_fragment>\n	#include <alphahash_fragment>\n	float dist = length( vWorldPosition - referencePosition );\n	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );\n	dist = saturate( dist );\n	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );\n}";
var vertex$c = "varying vec3 vWorldDirection;\n#include <common>\nvoid main() {\n	vWorldDirection = transformDirection( position, modelMatrix );\n	#include <begin_vertex>\n	#include <project_vertex>\n}";
var fragment$c = "uniform sampler2D tEquirect;\nvarying vec3 vWorldDirection;\n#include <common>\nvoid main() {\n	vec3 direction = normalize( vWorldDirection );\n	vec2 sampleUV = equirectUv( direction );\n	gl_FragColor = texture2D( tEquirect, sampleUV );\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n}";
var vertex$b = "uniform float scale;\nattribute float lineDistance;\nvarying float vLineDistance;\n#include <common>\n#include <uv_pars_vertex>\n#include <color_pars_vertex>\n#include <fog_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <clipping_planes_pars_vertex>\nvoid main() {\n	vLineDistance = scale * lineDistance;\n	#include <uv_vertex>\n	#include <color_vertex>\n	#include <morphinstance_vertex>\n	#include <morphcolor_vertex>\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <project_vertex>\n	#include <logdepthbuf_vertex>\n	#include <clipping_planes_vertex>\n	#include <fog_vertex>\n}";
var fragment$b = "uniform vec3 diffuse;\nuniform float opacity;\nuniform float dashSize;\nuniform float totalSize;\nvarying float vLineDistance;\n#include <common>\n#include <color_pars_fragment>\n#include <uv_pars_fragment>\n#include <map_pars_fragment>\n#include <fog_pars_fragment>\n#include <logdepthbuf_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvoid main() {\n	vec4 diffuseColor = vec4( diffuse, opacity );\n	#include <clipping_planes_fragment>\n	if ( mod( vLineDistance, totalSize ) > dashSize ) {\n		discard;\n	}\n	vec3 outgoingLight = vec3( 0.0 );\n	#include <logdepthbuf_fragment>\n	#include <map_fragment>\n	#include <color_fragment>\n	outgoingLight = diffuseColor.rgb;\n	#include <opaque_fragment>\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n	#include <fog_fragment>\n	#include <premultiplied_alpha_fragment>\n}";
var vertex$a = "#include <common>\n#include <batching_pars_vertex>\n#include <uv_pars_vertex>\n#include <envmap_pars_vertex>\n#include <color_pars_vertex>\n#include <fog_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <skinning_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <clipping_planes_pars_vertex>\nvoid main() {\n	#include <uv_vertex>\n	#include <color_vertex>\n	#include <morphinstance_vertex>\n	#include <morphcolor_vertex>\n	#include <batching_vertex>\n	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )\n		#include <beginnormal_vertex>\n		#include <morphnormal_vertex>\n		#include <skinbase_vertex>\n		#include <skinnormal_vertex>\n		#include <defaultnormal_vertex>\n	#endif\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <skinning_vertex>\n	#include <project_vertex>\n	#include <logdepthbuf_vertex>\n	#include <clipping_planes_vertex>\n	#include <worldpos_vertex>\n	#include <envmap_vertex>\n	#include <fog_vertex>\n}";
var fragment$a = "uniform vec3 diffuse;\nuniform float opacity;\n#ifndef FLAT_SHADED\n	varying vec3 vNormal;\n#endif\n#include <common>\n#include <dithering_pars_fragment>\n#include <color_pars_fragment>\n#include <uv_pars_fragment>\n#include <map_pars_fragment>\n#include <alphamap_pars_fragment>\n#include <alphatest_pars_fragment>\n#include <alphahash_pars_fragment>\n#include <aomap_pars_fragment>\n#include <lightmap_pars_fragment>\n#include <envmap_common_pars_fragment>\n#include <envmap_pars_fragment>\n#include <fog_pars_fragment>\n#include <specularmap_pars_fragment>\n#include <logdepthbuf_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvoid main() {\n	vec4 diffuseColor = vec4( diffuse, opacity );\n	#include <clipping_planes_fragment>\n	#include <logdepthbuf_fragment>\n	#include <map_fragment>\n	#include <color_fragment>\n	#include <alphamap_fragment>\n	#include <alphatest_fragment>\n	#include <alphahash_fragment>\n	#include <specularmap_fragment>\n	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );\n	#ifdef USE_LIGHTMAP\n		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );\n		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;\n	#else\n		reflectedLight.indirectDiffuse += vec3( 1.0 );\n	#endif\n	#include <aomap_fragment>\n	reflectedLight.indirectDiffuse *= diffuseColor.rgb;\n	vec3 outgoingLight = reflectedLight.indirectDiffuse;\n	#include <envmap_fragment>\n	#include <opaque_fragment>\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n	#include <fog_fragment>\n	#include <premultiplied_alpha_fragment>\n	#include <dithering_fragment>\n}";
var vertex$9 = "#define LAMBERT\nvarying vec3 vViewPosition;\n#include <common>\n#include <batching_pars_vertex>\n#include <uv_pars_vertex>\n#include <displacementmap_pars_vertex>\n#include <envmap_pars_vertex>\n#include <color_pars_vertex>\n#include <fog_pars_vertex>\n#include <normal_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <skinning_pars_vertex>\n#include <shadowmap_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <clipping_planes_pars_vertex>\nvoid main() {\n	#include <uv_vertex>\n	#include <color_vertex>\n	#include <morphinstance_vertex>\n	#include <morphcolor_vertex>\n	#include <batching_vertex>\n	#include <beginnormal_vertex>\n	#include <morphnormal_vertex>\n	#include <skinbase_vertex>\n	#include <skinnormal_vertex>\n	#include <defaultnormal_vertex>\n	#include <normal_vertex>\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <skinning_vertex>\n	#include <displacementmap_vertex>\n	#include <project_vertex>\n	#include <logdepthbuf_vertex>\n	#include <clipping_planes_vertex>\n	vViewPosition = - mvPosition.xyz;\n	#include <worldpos_vertex>\n	#include <envmap_vertex>\n	#include <shadowmap_vertex>\n	#include <fog_vertex>\n}";
var fragment$9 = "#define LAMBERT\nuniform vec3 diffuse;\nuniform vec3 emissive;\nuniform float opacity;\n#include <common>\n#include <dithering_pars_fragment>\n#include <color_pars_fragment>\n#include <uv_pars_fragment>\n#include <map_pars_fragment>\n#include <alphamap_pars_fragment>\n#include <alphatest_pars_fragment>\n#include <alphahash_pars_fragment>\n#include <aomap_pars_fragment>\n#include <lightmap_pars_fragment>\n#include <emissivemap_pars_fragment>\n#include <envmap_common_pars_fragment>\n#include <envmap_pars_fragment>\n#include <envmap_physical_pars_fragment>\n#include <fog_pars_fragment>\n#include <bsdfs>\n#include <lights_pars_begin>\n#include <normal_pars_fragment>\n#include <lights_lambert_pars_fragment>\n#include <shadowmap_pars_fragment>\n#include <bumpmap_pars_fragment>\n#include <normalmap_pars_fragment>\n#include <specularmap_pars_fragment>\n#include <logdepthbuf_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvoid main() {\n	vec4 diffuseColor = vec4( diffuse, opacity );\n	#include <clipping_planes_fragment>\n	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );\n	vec3 totalEmissiveRadiance = emissive;\n	#include <logdepthbuf_fragment>\n	#include <map_fragment>\n	#include <color_fragment>\n	#include <alphamap_fragment>\n	#include <alphatest_fragment>\n	#include <alphahash_fragment>\n	#include <specularmap_fragment>\n	#include <normal_fragment_begin>\n	#include <normal_fragment_maps>\n	#include <emissivemap_fragment>\n	#include <lights_lambert_fragment>\n	#include <lights_fragment_begin>\n	#include <lights_fragment_maps>\n	#include <lights_fragment_end>\n	#include <aomap_fragment>\n	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;\n	#include <envmap_fragment>\n	#include <opaque_fragment>\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n	#include <fog_fragment>\n	#include <premultiplied_alpha_fragment>\n	#include <dithering_fragment>\n}";
var vertex$8 = "#define MATCAP\nvarying vec3 vViewPosition;\n#include <common>\n#include <batching_pars_vertex>\n#include <uv_pars_vertex>\n#include <color_pars_vertex>\n#include <displacementmap_pars_vertex>\n#include <fog_pars_vertex>\n#include <normal_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <skinning_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <clipping_planes_pars_vertex>\nvoid main() {\n	#include <uv_vertex>\n	#include <color_vertex>\n	#include <morphinstance_vertex>\n	#include <morphcolor_vertex>\n	#include <batching_vertex>\n	#include <beginnormal_vertex>\n	#include <morphnormal_vertex>\n	#include <skinbase_vertex>\n	#include <skinnormal_vertex>\n	#include <defaultnormal_vertex>\n	#include <normal_vertex>\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <skinning_vertex>\n	#include <displacementmap_vertex>\n	#include <project_vertex>\n	#include <logdepthbuf_vertex>\n	#include <clipping_planes_vertex>\n	#include <fog_vertex>\n	vViewPosition = - mvPosition.xyz;\n}";
var fragment$8 = "#define MATCAP\nuniform vec3 diffuse;\nuniform float opacity;\nuniform sampler2D matcap;\nvarying vec3 vViewPosition;\n#include <common>\n#include <dithering_pars_fragment>\n#include <color_pars_fragment>\n#include <uv_pars_fragment>\n#include <map_pars_fragment>\n#include <alphamap_pars_fragment>\n#include <alphatest_pars_fragment>\n#include <alphahash_pars_fragment>\n#include <fog_pars_fragment>\n#include <normal_pars_fragment>\n#include <bumpmap_pars_fragment>\n#include <normalmap_pars_fragment>\n#include <logdepthbuf_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvoid main() {\n	vec4 diffuseColor = vec4( diffuse, opacity );\n	#include <clipping_planes_fragment>\n	#include <logdepthbuf_fragment>\n	#include <map_fragment>\n	#include <color_fragment>\n	#include <alphamap_fragment>\n	#include <alphatest_fragment>\n	#include <alphahash_fragment>\n	#include <normal_fragment_begin>\n	#include <normal_fragment_maps>\n	vec3 viewDir = normalize( vViewPosition );\n	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );\n	vec3 y = cross( viewDir, x );\n	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;\n	#ifdef USE_MATCAP\n		vec4 matcapColor = texture2D( matcap, uv );\n	#else\n		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );\n	#endif\n	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;\n	#include <opaque_fragment>\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n	#include <fog_fragment>\n	#include <premultiplied_alpha_fragment>\n	#include <dithering_fragment>\n}";
var vertex$7 = "#define NORMAL\n#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )\n	varying vec3 vViewPosition;\n#endif\n#include <common>\n#include <batching_pars_vertex>\n#include <uv_pars_vertex>\n#include <displacementmap_pars_vertex>\n#include <normal_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <skinning_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <clipping_planes_pars_vertex>\nvoid main() {\n	#include <uv_vertex>\n	#include <batching_vertex>\n	#include <beginnormal_vertex>\n	#include <morphinstance_vertex>\n	#include <morphnormal_vertex>\n	#include <skinbase_vertex>\n	#include <skinnormal_vertex>\n	#include <defaultnormal_vertex>\n	#include <normal_vertex>\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <skinning_vertex>\n	#include <displacementmap_vertex>\n	#include <project_vertex>\n	#include <logdepthbuf_vertex>\n	#include <clipping_planes_vertex>\n#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )\n	vViewPosition = - mvPosition.xyz;\n#endif\n}";
var fragment$7 = "#define NORMAL\nuniform float opacity;\n#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )\n	varying vec3 vViewPosition;\n#endif\n#include <uv_pars_fragment>\n#include <normal_pars_fragment>\n#include <bumpmap_pars_fragment>\n#include <normalmap_pars_fragment>\n#include <logdepthbuf_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvoid main() {\n	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );\n	#include <clipping_planes_fragment>\n	#include <logdepthbuf_fragment>\n	#include <normal_fragment_begin>\n	#include <normal_fragment_maps>\n	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );\n	#ifdef OPAQUE\n		gl_FragColor.a = 1.0;\n	#endif\n}";
var vertex$6 = "#define PHONG\nvarying vec3 vViewPosition;\n#include <common>\n#include <batching_pars_vertex>\n#include <uv_pars_vertex>\n#include <displacementmap_pars_vertex>\n#include <envmap_pars_vertex>\n#include <color_pars_vertex>\n#include <fog_pars_vertex>\n#include <normal_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <skinning_pars_vertex>\n#include <shadowmap_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <clipping_planes_pars_vertex>\nvoid main() {\n	#include <uv_vertex>\n	#include <color_vertex>\n	#include <morphcolor_vertex>\n	#include <batching_vertex>\n	#include <beginnormal_vertex>\n	#include <morphinstance_vertex>\n	#include <morphnormal_vertex>\n	#include <skinbase_vertex>\n	#include <skinnormal_vertex>\n	#include <defaultnormal_vertex>\n	#include <normal_vertex>\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <skinning_vertex>\n	#include <displacementmap_vertex>\n	#include <project_vertex>\n	#include <logdepthbuf_vertex>\n	#include <clipping_planes_vertex>\n	vViewPosition = - mvPosition.xyz;\n	#include <worldpos_vertex>\n	#include <envmap_vertex>\n	#include <shadowmap_vertex>\n	#include <fog_vertex>\n}";
var fragment$6 = "#define PHONG\nuniform vec3 diffuse;\nuniform vec3 emissive;\nuniform vec3 specular;\nuniform float shininess;\nuniform float opacity;\n#include <common>\n#include <dithering_pars_fragment>\n#include <color_pars_fragment>\n#include <uv_pars_fragment>\n#include <map_pars_fragment>\n#include <alphamap_pars_fragment>\n#include <alphatest_pars_fragment>\n#include <alphahash_pars_fragment>\n#include <aomap_pars_fragment>\n#include <lightmap_pars_fragment>\n#include <emissivemap_pars_fragment>\n#include <envmap_common_pars_fragment>\n#include <envmap_pars_fragment>\n#include <envmap_physical_pars_fragment>\n#include <fog_pars_fragment>\n#include <bsdfs>\n#include <lights_pars_begin>\n#include <normal_pars_fragment>\n#include <lights_phong_pars_fragment>\n#include <shadowmap_pars_fragment>\n#include <bumpmap_pars_fragment>\n#include <normalmap_pars_fragment>\n#include <specularmap_pars_fragment>\n#include <logdepthbuf_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvoid main() {\n	vec4 diffuseColor = vec4( diffuse, opacity );\n	#include <clipping_planes_fragment>\n	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );\n	vec3 totalEmissiveRadiance = emissive;\n	#include <logdepthbuf_fragment>\n	#include <map_fragment>\n	#include <color_fragment>\n	#include <alphamap_fragment>\n	#include <alphatest_fragment>\n	#include <alphahash_fragment>\n	#include <specularmap_fragment>\n	#include <normal_fragment_begin>\n	#include <normal_fragment_maps>\n	#include <emissivemap_fragment>\n	#include <lights_phong_fragment>\n	#include <lights_fragment_begin>\n	#include <lights_fragment_maps>\n	#include <lights_fragment_end>\n	#include <aomap_fragment>\n	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;\n	#include <envmap_fragment>\n	#include <opaque_fragment>\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n	#include <fog_fragment>\n	#include <premultiplied_alpha_fragment>\n	#include <dithering_fragment>\n}";
var vertex$5 = "#define STANDARD\nvarying vec3 vViewPosition;\n#ifdef USE_TRANSMISSION\n	varying vec3 vWorldPosition;\n#endif\n#include <common>\n#include <batching_pars_vertex>\n#include <uv_pars_vertex>\n#include <displacementmap_pars_vertex>\n#include <color_pars_vertex>\n#include <fog_pars_vertex>\n#include <normal_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <skinning_pars_vertex>\n#include <shadowmap_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <clipping_planes_pars_vertex>\nvoid main() {\n	#include <uv_vertex>\n	#include <color_vertex>\n	#include <morphinstance_vertex>\n	#include <morphcolor_vertex>\n	#include <batching_vertex>\n	#include <beginnormal_vertex>\n	#include <morphnormal_vertex>\n	#include <skinbase_vertex>\n	#include <skinnormal_vertex>\n	#include <defaultnormal_vertex>\n	#include <normal_vertex>\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <skinning_vertex>\n	#include <displacementmap_vertex>\n	#include <project_vertex>\n	#include <logdepthbuf_vertex>\n	#include <clipping_planes_vertex>\n	vViewPosition = - mvPosition.xyz;\n	#include <worldpos_vertex>\n	#include <shadowmap_vertex>\n	#include <fog_vertex>\n#ifdef USE_TRANSMISSION\n	vWorldPosition = worldPosition.xyz;\n#endif\n}";
var fragment$5 = "#define STANDARD\n#ifdef PHYSICAL\n	#define IOR\n	#define USE_SPECULAR\n#endif\nuniform vec3 diffuse;\nuniform vec3 emissive;\nuniform float roughness;\nuniform float metalness;\nuniform float opacity;\n#ifdef IOR\n	uniform float ior;\n#endif\n#ifdef USE_SPECULAR\n	uniform float specularIntensity;\n	uniform vec3 specularColor;\n	#ifdef USE_SPECULAR_COLORMAP\n		uniform sampler2D specularColorMap;\n	#endif\n	#ifdef USE_SPECULAR_INTENSITYMAP\n		uniform sampler2D specularIntensityMap;\n	#endif\n#endif\n#ifdef USE_CLEARCOAT\n	uniform float clearcoat;\n	uniform float clearcoatRoughness;\n#endif\n#ifdef USE_DIFFUSE_ROUGHNESS\n	uniform float diffuseRoughness;\n	#ifdef USE_DIFFUSE_ROUGHNESSMAP\n		uniform sampler2D diffuseRoughnessMap;\n	#endif\n#endif\n#ifdef USE_DISPERSION\n	uniform float dispersion;\n#endif\n#ifdef USE_RETROREFLECTION\n	uniform float retroreflectivity;\n#endif\n#ifdef USE_IRIDESCENCE\n	uniform float iridescence;\n	uniform float iridescenceIOR;\n	uniform float iridescenceThicknessMinimum;\n	uniform float iridescenceThicknessMaximum;\n#endif\n#ifdef USE_SHEEN\n	uniform vec3 sheenColor;\n	uniform float sheenRoughness;\n	#ifdef USE_SHEEN_COLORMAP\n		uniform sampler2D sheenColorMap;\n	#endif\n	#ifdef USE_SHEEN_ROUGHNESSMAP\n		uniform sampler2D sheenRoughnessMap;\n	#endif\n#endif\n#ifdef USE_ANISOTROPY\n	uniform vec2 anisotropyVector;\n	#ifdef USE_ANISOTROPYMAP\n		uniform sampler2D anisotropyMap;\n	#endif\n#endif\nvarying vec3 vViewPosition;\n#include <common>\n#include <dithering_pars_fragment>\n#include <color_pars_fragment>\n#include <uv_pars_fragment>\n#include <map_pars_fragment>\n#include <alphamap_pars_fragment>\n#include <alphatest_pars_fragment>\n#include <alphahash_pars_fragment>\n#include <aomap_pars_fragment>\n#include <lightmap_pars_fragment>\n#include <emissivemap_pars_fragment>\n#include <iridescence_fragment>\n#include <envmap_common_pars_fragment>\n#include <envmap_physical_pars_fragment>\n#include <fog_pars_fragment>\n#include <lights_pars_begin>\n#include <normal_pars_fragment>\n#include <lights_physical_pars_fragment>\n#include <transmission_pars_fragment>\n#include <shadowmap_pars_fragment>\n#include <bumpmap_pars_fragment>\n#include <normalmap_pars_fragment>\n#include <clearcoat_pars_fragment>\n#include <iridescence_pars_fragment>\n#include <roughnessmap_pars_fragment>\n#include <metalnessmap_pars_fragment>\n#include <logdepthbuf_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvoid main() {\n	vec4 diffuseColor = vec4( diffuse, opacity );\n	#include <clipping_planes_fragment>\n	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );\n	vec3 totalEmissiveRadiance = emissive;\n	#include <logdepthbuf_fragment>\n	#include <map_fragment>\n	#include <color_fragment>\n	#include <alphamap_fragment>\n	#include <alphatest_fragment>\n	#include <alphahash_fragment>\n	#include <roughnessmap_fragment>\n	#include <metalnessmap_fragment>\n	#include <normal_fragment_begin>\n	#include <normal_fragment_maps>\n	#include <clearcoat_normal_fragment_begin>\n	#include <clearcoat_normal_fragment_maps>\n	#include <emissivemap_fragment>\n	#include <lights_physical_fragment>\n	#include <lights_fragment_begin>\n	#include <lights_fragment_maps>\n	#include <lights_fragment_end>\n	#include <aomap_fragment>\n	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;\n	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;\n	#include <transmission_fragment>\n	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;\n	#ifdef USE_SHEEN\n \n		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;\n \n 	#endif\n	#ifdef USE_CLEARCOAT\n		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );\n		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );\n		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;\n	#endif\n	#include <opaque_fragment>\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n	#include <fog_fragment>\n	#include <premultiplied_alpha_fragment>\n	#include <dithering_fragment>\n}";
var vertex$4 = "#define TOON\nvarying vec3 vViewPosition;\n#include <common>\n#include <batching_pars_vertex>\n#include <uv_pars_vertex>\n#include <displacementmap_pars_vertex>\n#include <color_pars_vertex>\n#include <fog_pars_vertex>\n#include <normal_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <skinning_pars_vertex>\n#include <shadowmap_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <clipping_planes_pars_vertex>\nvoid main() {\n	#include <uv_vertex>\n	#include <color_vertex>\n	#include <morphinstance_vertex>\n	#include <morphcolor_vertex>\n	#include <batching_vertex>\n	#include <beginnormal_vertex>\n	#include <morphnormal_vertex>\n	#include <skinbase_vertex>\n	#include <skinnormal_vertex>\n	#include <defaultnormal_vertex>\n	#include <normal_vertex>\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <skinning_vertex>\n	#include <displacementmap_vertex>\n	#include <project_vertex>\n	#include <logdepthbuf_vertex>\n	#include <clipping_planes_vertex>\n	vViewPosition = - mvPosition.xyz;\n	#include <worldpos_vertex>\n	#include <shadowmap_vertex>\n	#include <fog_vertex>\n}";
var fragment$4 = "#define TOON\nuniform vec3 diffuse;\nuniform vec3 emissive;\nuniform float opacity;\n#include <common>\n#include <dithering_pars_fragment>\n#include <color_pars_fragment>\n#include <uv_pars_fragment>\n#include <map_pars_fragment>\n#include <alphamap_pars_fragment>\n#include <alphatest_pars_fragment>\n#include <alphahash_pars_fragment>\n#include <aomap_pars_fragment>\n#include <lightmap_pars_fragment>\n#include <emissivemap_pars_fragment>\n#include <gradientmap_pars_fragment>\n#include <fog_pars_fragment>\n#include <bsdfs>\n#include <lights_pars_begin>\n#include <normal_pars_fragment>\n#include <lights_toon_pars_fragment>\n#include <shadowmap_pars_fragment>\n#include <bumpmap_pars_fragment>\n#include <normalmap_pars_fragment>\n#include <logdepthbuf_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvoid main() {\n	vec4 diffuseColor = vec4( diffuse, opacity );\n	#include <clipping_planes_fragment>\n	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );\n	vec3 totalEmissiveRadiance = emissive;\n	#include <logdepthbuf_fragment>\n	#include <map_fragment>\n	#include <color_fragment>\n	#include <alphamap_fragment>\n	#include <alphatest_fragment>\n	#include <alphahash_fragment>\n	#include <normal_fragment_begin>\n	#include <normal_fragment_maps>\n	#include <emissivemap_fragment>\n	#include <lights_toon_fragment>\n	#include <lights_fragment_begin>\n	#include <lights_fragment_maps>\n	#include <lights_fragment_end>\n	#include <aomap_fragment>\n	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;\n	#include <opaque_fragment>\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n	#include <fog_fragment>\n	#include <premultiplied_alpha_fragment>\n	#include <dithering_fragment>\n}";
var vertex$3 = "uniform float size;\nuniform float scale;\n#include <common>\n#include <color_pars_vertex>\n#include <fog_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <clipping_planes_pars_vertex>\n#ifdef USE_POINTS_UV\n	varying vec2 vUv;\n	uniform mat3 uvTransform;\n#endif\nvoid main() {\n	#ifdef USE_POINTS_UV\n		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;\n	#endif\n	#include <color_vertex>\n	#include <morphinstance_vertex>\n	#include <morphcolor_vertex>\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <project_vertex>\n	gl_PointSize = size;\n	#ifdef USE_SIZEATTENUATION\n		bool isPerspective = isPerspectiveMatrix( projectionMatrix );\n		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );\n	#endif\n	#include <logdepthbuf_vertex>\n	#include <clipping_planes_vertex>\n	#include <worldpos_vertex>\n	#include <fog_vertex>\n}";
var fragment$3 = "uniform vec3 diffuse;\nuniform float opacity;\n#include <common>\n#include <color_pars_fragment>\n#include <map_particle_pars_fragment>\n#include <alphatest_pars_fragment>\n#include <alphahash_pars_fragment>\n#include <fog_pars_fragment>\n#include <logdepthbuf_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvoid main() {\n	vec4 diffuseColor = vec4( diffuse, opacity );\n	#include <clipping_planes_fragment>\n	vec3 outgoingLight = vec3( 0.0 );\n	#include <logdepthbuf_fragment>\n	#include <map_particle_fragment>\n	#include <color_fragment>\n	#include <alphatest_fragment>\n	#include <alphahash_fragment>\n	outgoingLight = diffuseColor.rgb;\n	#include <opaque_fragment>\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n	#include <fog_fragment>\n	#include <premultiplied_alpha_fragment>\n}";
var vertex$2 = "#include <common>\n#include <batching_pars_vertex>\n#include <fog_pars_vertex>\n#include <morphtarget_pars_vertex>\n#include <skinning_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <shadowmap_pars_vertex>\nvoid main() {\n	#include <batching_vertex>\n	#include <beginnormal_vertex>\n	#include <morphinstance_vertex>\n	#include <morphnormal_vertex>\n	#include <skinbase_vertex>\n	#include <skinnormal_vertex>\n	#include <defaultnormal_vertex>\n	#include <begin_vertex>\n	#include <morphtarget_vertex>\n	#include <skinning_vertex>\n	#include <project_vertex>\n	#include <logdepthbuf_vertex>\n	#include <worldpos_vertex>\n	#include <shadowmap_vertex>\n	#include <fog_vertex>\n}";
var fragment$2 = "uniform vec3 color;\nuniform float opacity;\n#include <common>\n#include <fog_pars_fragment>\n#include <bsdfs>\n#include <lights_pars_begin>\n#include <logdepthbuf_pars_fragment>\n#include <shadowmap_pars_fragment>\n#include <shadowmask_pars_fragment>\nvoid main() {\n	#include <logdepthbuf_fragment>\n	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n	#include <fog_fragment>\n	#include <premultiplied_alpha_fragment>\n}";
var vertex$1 = "uniform float rotation;\nuniform vec2 center;\n#include <common>\n#include <uv_pars_vertex>\n#include <fog_pars_vertex>\n#include <logdepthbuf_pars_vertex>\n#include <clipping_planes_pars_vertex>\nvoid main() {\n	#include <uv_vertex>\n	vec4 mvPosition = modelViewMatrix[ 3 ];\n	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );\n	#ifndef USE_SIZEATTENUATION\n		bool isPerspective = isPerspectiveMatrix( projectionMatrix );\n		if ( isPerspective ) scale *= - mvPosition.z;\n	#endif\n	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;\n	vec2 rotatedPosition;\n	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;\n	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;\n	mvPosition.xy += rotatedPosition;\n	gl_Position = projectionMatrix * mvPosition;\n	#include <logdepthbuf_vertex>\n	#include <clipping_planes_vertex>\n	#include <fog_vertex>\n}";
var fragment$1 = "uniform vec3 diffuse;\nuniform float opacity;\n#include <common>\n#include <uv_pars_fragment>\n#include <map_pars_fragment>\n#include <alphamap_pars_fragment>\n#include <alphatest_pars_fragment>\n#include <alphahash_pars_fragment>\n#include <fog_pars_fragment>\n#include <logdepthbuf_pars_fragment>\n#include <clipping_planes_pars_fragment>\nvoid main() {\n	vec4 diffuseColor = vec4( diffuse, opacity );\n	#include <clipping_planes_fragment>\n	vec3 outgoingLight = vec3( 0.0 );\n	#include <logdepthbuf_fragment>\n	#include <map_fragment>\n	#include <alphamap_fragment>\n	#include <alphatest_fragment>\n	#include <alphahash_fragment>\n	outgoingLight = diffuseColor.rgb;\n	#include <opaque_fragment>\n	#include <tonemapping_fragment>\n	#include <colorspace_fragment>\n	#include <fog_fragment>\n}";
var ShaderChunk = {
  alphahash_fragment,
  alphahash_pars_fragment,
  alphamap_fragment,
  alphamap_pars_fragment,
  alphatest_fragment,
  alphatest_pars_fragment,
  aomap_fragment,
  aomap_pars_fragment,
  batching_pars_vertex,
  batching_vertex,
  begin_vertex,
  beginnormal_vertex,
  bsdfs,
  iridescence_fragment,
  bumpmap_pars_fragment,
  clipping_planes_fragment,
  clipping_planes_pars_fragment,
  clipping_planes_pars_vertex,
  clipping_planes_vertex,
  color_fragment,
  color_pars_fragment,
  color_pars_vertex,
  color_vertex,
  common,
  defaultnormal_vertex,
  displacementmap_pars_vertex,
  displacementmap_vertex,
  emissivemap_fragment,
  emissivemap_pars_fragment,
  colorspace_fragment,
  colorspace_pars_fragment,
  envmap_fragment,
  envmap_common_pars_fragment,
  envmap_pars_fragment,
  envmap_pars_vertex,
  envmap_physical_pars_fragment,
  envmap_vertex,
  fog_vertex,
  fog_pars_vertex,
  fog_fragment,
  fog_pars_fragment,
  gradientmap_pars_fragment,
  lightmap_pars_fragment,
  lights_lambert_fragment,
  lights_lambert_pars_fragment,
  lights_pars_begin,
  lights_toon_fragment,
  lights_toon_pars_fragment,
  lights_phong_fragment,
  lights_phong_pars_fragment,
  lights_physical_fragment,
  lights_physical_pars_fragment,
  lights_fragment_begin,
  lights_fragment_maps,
  lights_fragment_end,
  lightprobes_pars_fragment,
  logdepthbuf_fragment,
  logdepthbuf_pars_fragment,
  logdepthbuf_pars_vertex,
  logdepthbuf_vertex,
  map_fragment,
  map_pars_fragment,
  map_particle_fragment,
  map_particle_pars_fragment,
  metalnessmap_fragment,
  metalnessmap_pars_fragment,
  morphinstance_vertex,
  morphcolor_vertex,
  morphnormal_vertex,
  morphtarget_pars_vertex,
  morphtarget_vertex,
  normal_fragment_begin,
  normal_fragment_maps,
  normal_pars_fragment,
  normal_pars_vertex,
  normal_vertex,
  normalmap_pars_fragment,
  clearcoat_normal_fragment_begin,
  clearcoat_normal_fragment_maps,
  clearcoat_pars_fragment,
  iridescence_pars_fragment,
  opaque_fragment,
  packing,
  premultiplied_alpha_fragment,
  project_vertex,
  dithering_fragment,
  dithering_pars_fragment,
  roughnessmap_fragment,
  roughnessmap_pars_fragment,
  shadowmap_pars_fragment,
  shadowmap_pars_vertex,
  shadowmap_vertex,
  shadowmask_pars_fragment,
  skinbase_vertex,
  skinning_pars_vertex,
  skinning_vertex,
  skinnormal_vertex,
  specularmap_fragment,
  specularmap_pars_fragment,
  tonemapping_fragment,
  tonemapping_pars_fragment,
  transmission_fragment,
  transmission_pars_fragment,
  uv_pars_fragment,
  uv_pars_vertex,
  uv_vertex,
  worldpos_vertex,
  background_vert: vertex$h,
  background_frag: fragment$h,
  backgroundCube_vert: vertex$g,
  backgroundCube_frag: fragment$g,
  cube_vert: vertex$f,
  cube_frag: fragment$f,
  depth_vert: vertex$e,
  depth_frag: fragment$e,
  distance_vert: vertex$d,
  distance_frag: fragment$d,
  equirect_vert: vertex$c,
  equirect_frag: fragment$c,
  linedashed_vert: vertex$b,
  linedashed_frag: fragment$b,
  meshbasic_vert: vertex$a,
  meshbasic_frag: fragment$a,
  meshlambert_vert: vertex$9,
  meshlambert_frag: fragment$9,
  meshmatcap_vert: vertex$8,
  meshmatcap_frag: fragment$8,
  meshnormal_vert: vertex$7,
  meshnormal_frag: fragment$7,
  meshphong_vert: vertex$6,
  meshphong_frag: fragment$6,
  meshphysical_vert: vertex$5,
  meshphysical_frag: fragment$5,
  meshtoon_vert: vertex$4,
  meshtoon_frag: fragment$4,
  points_vert: vertex$3,
  points_frag: fragment$3,
  shadow_vert: vertex$2,
  shadow_frag: fragment$2,
  sprite_vert: vertex$1,
  sprite_frag: fragment$1
};
var UniformsLib = {
  common: {
    diffuse: { value: /* @__PURE__ */ new Color(16777215) },
    opacity: { value: 1 },
    map: { value: null },
    mapTransform: { value: /* @__PURE__ */ new Matrix3() },
    alphaMap: { value: null },
    alphaMapTransform: { value: /* @__PURE__ */ new Matrix3() },
    alphaTest: { value: 0 }
  },
  specularmap: {
    specularMap: { value: null },
    specularMapTransform: { value: /* @__PURE__ */ new Matrix3() }
  },
  envmap: {
    envMap: { value: null },
    envMapRotation: { value: /* @__PURE__ */ new Matrix3() },
    reflectivity: { value: 1 },
    // basic, lambert, phong
    ior: { value: 1.5 },
    // physical
    refractionRatio: { value: 0.98 },
    // basic, lambert, phong
    dfgLUT: { value: null }
    // DFG LUT for physically-based rendering
  },
  aomap: {
    aoMap: { value: null },
    aoMapIntensity: { value: 1 },
    aoMapTransform: { value: /* @__PURE__ */ new Matrix3() }
  },
  lightmap: {
    lightMap: { value: null },
    lightMapIntensity: { value: 1 },
    lightMapTransform: { value: /* @__PURE__ */ new Matrix3() }
  },
  bumpmap: {
    bumpMap: { value: null },
    bumpMapTransform: { value: /* @__PURE__ */ new Matrix3() },
    bumpScale: { value: 1 }
  },
  normalmap: {
    normalMap: { value: null },
    normalMapTransform: { value: /* @__PURE__ */ new Matrix3() },
    normalScale: { value: /* @__PURE__ */ new Vector2(1, 1) }
  },
  displacementmap: {
    displacementMap: { value: null },
    displacementMapTransform: { value: /* @__PURE__ */ new Matrix3() },
    displacementScale: { value: 1 },
    displacementBias: { value: 0 }
  },
  emissivemap: {
    emissiveMap: { value: null },
    emissiveMapTransform: { value: /* @__PURE__ */ new Matrix3() }
  },
  metalnessmap: {
    metalnessMap: { value: null },
    metalnessMapTransform: { value: /* @__PURE__ */ new Matrix3() }
  },
  roughnessmap: {
    roughnessMap: { value: null },
    roughnessMapTransform: { value: /* @__PURE__ */ new Matrix3() }
  },
  gradientmap: {
    gradientMap: { value: null }
  },
  fog: {
    fogDensity: { value: 25e-5 },
    fogNear: { value: 1 },
    fogFar: { value: 2e3 },
    fogColor: { value: /* @__PURE__ */ new Color(16777215) }
  },
  lights: {
    ambientLightColor: { value: [] },
    sunLights: { value: [], properties: {
      direction: {},
      color: {}
    } },
    sunLightShadows: { value: [], properties: {
      shadowIntensity: 1,
      shadowBias: {},
      shadowNormalBias: {},
      shadowRadius: {},
      shadowMapSize: {}
    } },
    sunShadowMatrix: { value: [] },
    sunShadowCascade: { value: [] },
    directionalLights: { value: [], properties: {
      direction: {},
      color: {}
    } },
    directionalLightShadows: { value: [], properties: {
      shadowIntensity: 1,
      shadowBias: {},
      shadowNormalBias: {},
      shadowRadius: {},
      shadowMapSize: {}
    } },
    directionalShadowMatrix: { value: [] },
    spotLights: { value: [], properties: {
      color: {},
      position: {},
      direction: {},
      distance: {},
      coneCos: {},
      penumbraCos: {},
      decay: {}
    } },
    spotLightShadows: { value: [], properties: {
      shadowIntensity: 1,
      shadowBias: {},
      shadowNormalBias: {},
      shadowRadius: {},
      shadowMapSize: {}
    } },
    spotLightMap: { value: [] },
    spotLightMatrix: { value: [] },
    pointLights: { value: [], properties: {
      color: {},
      position: {},
      decay: {},
      distance: {}
    } },
    pointLightShadows: { value: [], properties: {
      shadowIntensity: 1,
      shadowBias: {},
      shadowNormalBias: {},
      shadowRadius: {},
      shadowMapSize: {},
      shadowCameraNear: {},
      shadowCameraFar: {}
    } },
    pointShadowMatrix: { value: [] },
    hemisphereLights: { value: [], properties: {
      direction: {},
      skyColor: {},
      groundColor: {}
    } },
    // TODO (abelnation): RectAreaLight BRDF data needs to be moved from example to main src
    rectAreaLights: { value: [], properties: {
      color: {},
      position: {},
      width: {},
      height: {}
    } },
    ltc_1: { value: null },
    ltc_2: { value: null },
    probesSH: { value: [] },
    probesMin: { value: [] },
    probesMax: { value: [] },
    probesResolution: { value: [] },
    probesIntensity: { value: [] }
  },
  points: {
    diffuse: { value: /* @__PURE__ */ new Color(16777215) },
    opacity: { value: 1 },
    size: { value: 1 },
    scale: { value: 1 },
    map: { value: null },
    alphaMap: { value: null },
    alphaMapTransform: { value: /* @__PURE__ */ new Matrix3() },
    alphaTest: { value: 0 },
    uvTransform: { value: /* @__PURE__ */ new Matrix3() }
  },
  sprite: {
    diffuse: { value: /* @__PURE__ */ new Color(16777215) },
    opacity: { value: 1 },
    center: { value: /* @__PURE__ */ new Vector2(0.5, 0.5) },
    rotation: { value: 0 },
    map: { value: null },
    mapTransform: { value: /* @__PURE__ */ new Matrix3() },
    alphaMap: { value: null },
    alphaMapTransform: { value: /* @__PURE__ */ new Matrix3() },
    alphaTest: { value: 0 }
  }
};
var ShaderLib = {
  basic: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.common,
      UniformsLib.specularmap,
      UniformsLib.envmap,
      UniformsLib.aomap,
      UniformsLib.lightmap,
      UniformsLib.fog
    ]),
    vertexShader: ShaderChunk.meshbasic_vert,
    fragmentShader: ShaderChunk.meshbasic_frag
  },
  lambert: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.common,
      UniformsLib.specularmap,
      UniformsLib.envmap,
      UniformsLib.aomap,
      UniformsLib.lightmap,
      UniformsLib.emissivemap,
      UniformsLib.bumpmap,
      UniformsLib.normalmap,
      UniformsLib.displacementmap,
      UniformsLib.fog,
      UniformsLib.lights,
      {
        emissive: { value: /* @__PURE__ */ new Color(0) },
        envMapIntensity: { value: 1 }
      }
    ]),
    vertexShader: ShaderChunk.meshlambert_vert,
    fragmentShader: ShaderChunk.meshlambert_frag
  },
  phong: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.common,
      UniformsLib.specularmap,
      UniformsLib.envmap,
      UniformsLib.aomap,
      UniformsLib.lightmap,
      UniformsLib.emissivemap,
      UniformsLib.bumpmap,
      UniformsLib.normalmap,
      UniformsLib.displacementmap,
      UniformsLib.fog,
      UniformsLib.lights,
      {
        emissive: { value: /* @__PURE__ */ new Color(0) },
        specular: { value: /* @__PURE__ */ new Color(1118481) },
        shininess: { value: 30 },
        envMapIntensity: { value: 1 }
      }
    ]),
    vertexShader: ShaderChunk.meshphong_vert,
    fragmentShader: ShaderChunk.meshphong_frag
  },
  standard: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.common,
      UniformsLib.envmap,
      UniformsLib.aomap,
      UniformsLib.lightmap,
      UniformsLib.emissivemap,
      UniformsLib.bumpmap,
      UniformsLib.normalmap,
      UniformsLib.displacementmap,
      UniformsLib.roughnessmap,
      UniformsLib.metalnessmap,
      UniformsLib.fog,
      UniformsLib.lights,
      {
        emissive: { value: /* @__PURE__ */ new Color(0) },
        roughness: { value: 1 },
        metalness: { value: 0 },
        envMapIntensity: { value: 1 }
      }
    ]),
    vertexShader: ShaderChunk.meshphysical_vert,
    fragmentShader: ShaderChunk.meshphysical_frag
  },
  toon: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.common,
      UniformsLib.aomap,
      UniformsLib.lightmap,
      UniformsLib.emissivemap,
      UniformsLib.bumpmap,
      UniformsLib.normalmap,
      UniformsLib.displacementmap,
      UniformsLib.gradientmap,
      UniformsLib.fog,
      UniformsLib.lights,
      {
        emissive: { value: /* @__PURE__ */ new Color(0) }
      }
    ]),
    vertexShader: ShaderChunk.meshtoon_vert,
    fragmentShader: ShaderChunk.meshtoon_frag
  },
  matcap: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.common,
      UniformsLib.bumpmap,
      UniformsLib.normalmap,
      UniformsLib.displacementmap,
      UniformsLib.fog,
      {
        matcap: { value: null }
      }
    ]),
    vertexShader: ShaderChunk.meshmatcap_vert,
    fragmentShader: ShaderChunk.meshmatcap_frag
  },
  points: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.points,
      UniformsLib.fog
    ]),
    vertexShader: ShaderChunk.points_vert,
    fragmentShader: ShaderChunk.points_frag
  },
  dashed: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.common,
      UniformsLib.fog,
      {
        scale: { value: 1 },
        dashSize: { value: 1 },
        totalSize: { value: 2 }
      }
    ]),
    vertexShader: ShaderChunk.linedashed_vert,
    fragmentShader: ShaderChunk.linedashed_frag
  },
  depth: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.common,
      UniformsLib.displacementmap
    ]),
    vertexShader: ShaderChunk.depth_vert,
    fragmentShader: ShaderChunk.depth_frag
  },
  normal: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.common,
      UniformsLib.bumpmap,
      UniformsLib.normalmap,
      UniformsLib.displacementmap,
      {
        opacity: { value: 1 }
      }
    ]),
    vertexShader: ShaderChunk.meshnormal_vert,
    fragmentShader: ShaderChunk.meshnormal_frag
  },
  sprite: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.sprite,
      UniformsLib.fog
    ]),
    vertexShader: ShaderChunk.sprite_vert,
    fragmentShader: ShaderChunk.sprite_frag
  },
  background: {
    uniforms: {
      uvTransform: { value: /* @__PURE__ */ new Matrix3() },
      t2D: { value: null },
      backgroundIntensity: { value: 1 }
    },
    vertexShader: ShaderChunk.background_vert,
    fragmentShader: ShaderChunk.background_frag
  },
  backgroundCube: {
    uniforms: {
      envMap: { value: null },
      backgroundBlurriness: { value: 0 },
      backgroundIntensity: { value: 1 },
      backgroundRotation: { value: /* @__PURE__ */ new Matrix3() }
    },
    vertexShader: ShaderChunk.backgroundCube_vert,
    fragmentShader: ShaderChunk.backgroundCube_frag
  },
  cube: {
    uniforms: {
      tCube: { value: null },
      tFlip: { value: -1 },
      opacity: { value: 1 }
    },
    vertexShader: ShaderChunk.cube_vert,
    fragmentShader: ShaderChunk.cube_frag
  },
  equirect: {
    uniforms: {
      tEquirect: { value: null }
    },
    vertexShader: ShaderChunk.equirect_vert,
    fragmentShader: ShaderChunk.equirect_frag
  },
  distance: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.common,
      UniformsLib.displacementmap,
      {
        referencePosition: { value: /* @__PURE__ */ new Vector3() },
        nearDistance: { value: 1 },
        farDistance: { value: 1e3 }
      }
    ]),
    vertexShader: ShaderChunk.distance_vert,
    fragmentShader: ShaderChunk.distance_frag
  },
  shadow: {
    uniforms: /* @__PURE__ */ mergeUniforms([
      UniformsLib.lights,
      UniformsLib.fog,
      {
        color: { value: /* @__PURE__ */ new Color(0) },
        opacity: { value: 1 }
      }
    ]),
    vertexShader: ShaderChunk.shadow_vert,
    fragmentShader: ShaderChunk.shadow_frag
  }
};
ShaderLib.physical = {
  uniforms: /* @__PURE__ */ mergeUniforms([
    ShaderLib.standard.uniforms,
    {
      clearcoat: { value: 0 },
      clearcoatMap: { value: null },
      clearcoatMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      clearcoatNormalMap: { value: null },
      clearcoatNormalMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      clearcoatNormalScale: { value: /* @__PURE__ */ new Vector2(1, 1) },
      clearcoatRoughness: { value: 0 },
      clearcoatRoughnessMap: { value: null },
      clearcoatRoughnessMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      diffuseRoughness: { value: 0 },
      diffuseRoughnessMap: { value: null },
      diffuseRoughnessMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      dispersion: { value: 0 },
      retroreflectivity: { value: 0 },
      iridescence: { value: 0 },
      iridescenceMap: { value: null },
      iridescenceMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      iridescenceIOR: { value: 1.3 },
      iridescenceThicknessMinimum: { value: 100 },
      iridescenceThicknessMaximum: { value: 400 },
      iridescenceThicknessMap: { value: null },
      iridescenceThicknessMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      sheen: { value: 0 },
      sheenColor: { value: /* @__PURE__ */ new Color(0) },
      sheenColorMap: { value: null },
      sheenColorMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      sheenRoughness: { value: 1 },
      sheenRoughnessMap: { value: null },
      sheenRoughnessMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      transmission: { value: 0 },
      transmissionMap: { value: null },
      transmissionMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      transmissionSamplerSize: { value: /* @__PURE__ */ new Vector2() },
      transmissionSamplerMap: { value: null },
      thickness: { value: 0 },
      thicknessMap: { value: null },
      thicknessMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      attenuationDistance: { value: 0 },
      attenuationColor: { value: /* @__PURE__ */ new Color(0) },
      specularColor: { value: /* @__PURE__ */ new Color(1, 1, 1) },
      specularColorMap: { value: null },
      specularColorMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      specularIntensity: { value: 1 },
      specularIntensityMap: { value: null },
      specularIntensityMapTransform: { value: /* @__PURE__ */ new Matrix3() },
      anisotropyVector: { value: /* @__PURE__ */ new Vector2() },
      anisotropyMap: { value: null },
      anisotropyMapTransform: { value: /* @__PURE__ */ new Matrix3() }
    }
  ]),
  vertexShader: ShaderChunk.meshphysical_vert,
  fragmentShader: ShaderChunk.meshphysical_frag
};
var _m$1 = /* @__PURE__ */ new Matrix3();
_m$1.set(-1, 0, 0, 0, 1, 0, 0, 0, 1);
var toneMappingMap = {
  [LinearToneMapping]: "LINEAR_TONE_MAPPING",
  [ReinhardToneMapping]: "REINHARD_TONE_MAPPING",
  [CineonToneMapping]: "CINEON_TONE_MAPPING",
  [ACESFilmicToneMapping]: "ACES_FILMIC_TONE_MAPPING",
  [AgXToneMapping]: "AGX_TONE_MAPPING",
  [NeutralToneMapping]: "NEUTRAL_TONE_MAPPING",
  [CustomToneMapping]: "CUSTOM_TONE_MAPPING"
};
var mat4array = new Float32Array(16);
var mat3array = new Float32Array(9);
var mat2array = new Float32Array(4);
var toneMappingFunctions = {
  [LinearToneMapping]: "Linear",
  [ReinhardToneMapping]: "Reinhard",
  [CineonToneMapping]: "Cineon",
  [ACESFilmicToneMapping]: "ACESFilmic",
  [AgXToneMapping]: "AgX",
  [NeutralToneMapping]: "Neutral",
  [CustomToneMapping]: "Custom"
};
var shadowMapTypeDefines = {
  [PCFShadowMap]: "SHADOWMAP_TYPE_PCF",
  [VSMShadowMap]: "SHADOWMAP_TYPE_VSM"
};
var envMapModeDefines = {
  [CubeRefractionMapping]: "ENVMAP_MODE_REFRACTION"
};
var envMapBlendingDefines = {
  [MultiplyOperation]: "ENVMAP_BLENDING_MULTIPLY",
  [MixOperation]: "ENVMAP_BLENDING_MIX",
  [AddOperation]: "ENVMAP_BLENDING_ADD"
};
var _m = /* @__PURE__ */ new Matrix3();
_m.set(-1, 0, 0, 0, 1, 0, 0, 0, 1);
var DATA = new Uint16Array([
  12469,
  15057,
  12620,
  14925,
  13266,
  14620,
  13807,
  14376,
  14323,
  13990,
  14545,
  13625,
  14713,
  13328,
  14840,
  12882,
  14931,
  12528,
  14996,
  12233,
  15039,
  11829,
  15066,
  11525,
  15080,
  11295,
  15085,
  10976,
  15082,
  10705,
  15073,
  10495,
  13880,
  14564,
  13898,
  14542,
  13977,
  14430,
  14158,
  14124,
  14393,
  13732,
  14556,
  13410,
  14702,
  12996,
  14814,
  12596,
  14891,
  12291,
  14937,
  11834,
  14957,
  11489,
  14958,
  11194,
  14943,
  10803,
  14921,
  10506,
  14893,
  10278,
  14858,
  9960,
  14484,
  14039,
  14487,
  14025,
  14499,
  13941,
  14524,
  13740,
  14574,
  13468,
  14654,
  13106,
  14743,
  12678,
  14818,
  12344,
  14867,
  11893,
  14889,
  11509,
  14893,
  11180,
  14881,
  10751,
  14852,
  10428,
  14812,
  10128,
  14765,
  9754,
  14712,
  9466,
  14764,
  13480,
  14764,
  13475,
  14766,
  13440,
  14766,
  13347,
  14769,
  13070,
  14786,
  12713,
  14816,
  12387,
  14844,
  11957,
  14860,
  11549,
  14868,
  11215,
  14855,
  10751,
  14825,
  10403,
  14782,
  10044,
  14729,
  9651,
  14666,
  9352,
  14599,
  9029,
  14967,
  12835,
  14966,
  12831,
  14963,
  12804,
  14954,
  12723,
  14936,
  12564,
  14917,
  12347,
  14900,
  11958,
  14886,
  11569,
  14878,
  11247,
  14859,
  10765,
  14828,
  10401,
  14784,
  10011,
  14727,
  9600,
  14660,
  9289,
  14586,
  8893,
  14508,
  8533,
  15111,
  12234,
  15110,
  12234,
  15104,
  12216,
  15092,
  12156,
  15067,
  12010,
  15028,
  11776,
  14981,
  11500,
  14942,
  11205,
  14902,
  10752,
  14861,
  10393,
  14812,
  9991,
  14752,
  9570,
  14682,
  9252,
  14603,
  8808,
  14519,
  8445,
  14431,
  8145,
  15209,
  11449,
  15208,
  11451,
  15202,
  11451,
  15190,
  11438,
  15163,
  11384,
  15117,
  11274,
  15055,
  10979,
  14994,
  10648,
  14932,
  10343,
  14871,
  9936,
  14803,
  9532,
  14729,
  9218,
  14645,
  8742,
  14556,
  8381,
  14461,
  8020,
  14365,
  7603,
  15273,
  10603,
  15272,
  10607,
  15267,
  10619,
  15256,
  10631,
  15231,
  10614,
  15182,
  10535,
  15118,
  10389,
  15042,
  10167,
  14963,
  9787,
  14883,
  9447,
  14800,
  9115,
  14710,
  8665,
  14615,
  8318,
  14514,
  7911,
  14411,
  7507,
  14279,
  7198,
  15314,
  9675,
  15313,
  9683,
  15309,
  9712,
  15298,
  9759,
  15277,
  9797,
  15229,
  9773,
  15166,
  9668,
  15084,
  9487,
  14995,
  9274,
  14898,
  8910,
  14800,
  8539,
  14697,
  8234,
  14590,
  7790,
  14479,
  7409,
  14367,
  7067,
  14178,
  6621,
  15337,
  8619,
  15337,
  8631,
  15333,
  8677,
  15325,
  8769,
  15305,
  8871,
  15264,
  8940,
  15202,
  8909,
  15119,
  8775,
  15022,
  8565,
  14916,
  8328,
  14804,
  8009,
  14688,
  7614,
  14569,
  7287,
  14448,
  6888,
  14321,
  6483,
  14088,
  6171,
  15350,
  7402,
  15350,
  7419,
  15347,
  7480,
  15340,
  7613,
  15322,
  7804,
  15287,
  7973,
  15229,
  8057,
  15148,
  8012,
  15046,
  7846,
  14933,
  7611,
  14810,
  7357,
  14682,
  7069,
  14552,
  6656,
  14421,
  6316,
  14251,
  5948,
  14007,
  5528,
  15356,
  5942,
  15356,
  5977,
  15353,
  6119,
  15348,
  6294,
  15332,
  6551,
  15302,
  6824,
  15249,
  7044,
  15171,
  7122,
  15070,
  7050,
  14949,
  6861,
  14818,
  6611,
  14679,
  6349,
  14538,
  6067,
  14398,
  5651,
  14189,
  5311,
  13935,
  4958,
  15359,
  4123,
  15359,
  4153,
  15356,
  4296,
  15353,
  4646,
  15338,
  5160,
  15311,
  5508,
  15263,
  5829,
  15188,
  6042,
  15088,
  6094,
  14966,
  6001,
  14826,
  5796,
  14678,
  5543,
  14527,
  5287,
  14377,
  4985,
  14133,
  4586,
  13869,
  4257,
  15360,
  1563,
  15360,
  1642,
  15358,
  2076,
  15354,
  2636,
  15341,
  3350,
  15317,
  4019,
  15273,
  4429,
  15203,
  4732,
  15105,
  4911,
  14981,
  4932,
  14836,
  4818,
  14679,
  4621,
  14517,
  4386,
  14359,
  4156,
  14083,
  3795,
  13808,
  3437,
  15360,
  122,
  15360,
  137,
  15358,
  285,
  15355,
  636,
  15344,
  1274,
  15322,
  2177,
  15281,
  2765,
  15215,
  3223,
  15120,
  3451,
  14995,
  3569,
  14846,
  3567,
  14681,
  3466,
  14511,
  3305,
  14344,
  3121,
  14037,
  2800,
  13753,
  2467,
  15360,
  0,
  15360,
  1,
  15359,
  21,
  15355,
  89,
  15346,
  253,
  15325,
  479,
  15287,
  796,
  15225,
  1148,
  15133,
  1492,
  15008,
  1749,
  14856,
  1882,
  14685,
  1886,
  14506,
  1783,
  14324,
  1608,
  13996,
  1398,
  13702,
  1183
]);

// ../../../../../home/user/machine_vision-test/game/web/src/fx.js
function overlay(m, add) {
  Object.assign(m, { transparent: true, blending: CustomBlending, blendEquation: AddEquation, blendSrc: SrcAlphaFactor, blendDst: add ? OneFactor : OneMinusSrcAlphaFactor, blendSrcAlpha: ZeroFactor, blendDstAlpha: OneFactor });
  return m;
}
var cv = new Vector3();

// ../../../../../home/user/machine_vision-test/game/web/src/solids.json
var solids_default = { diner: [[-3.4, 2.85, 0.4, 1.1, 0.46], [-2, 2.85, 0.4, 1.1, 0.46], [-0.9, 2.85, 0.4, 1.1, 0.46], [0.5, 2.85, 0.4, 1.1, 0.46], [1.6, 2.85, 0.4, 1.1, 0.46], [3.1, 2.85, 0.4, 1.1, 0.46], [1.4, 0.8, 0.4, 0.4, 0.52], [3.9, 0.05, 0.2, 0.3, 0.34], [1.5, 1.05, 0.4, 0.1, 0.58], [1.35, 0.55, 0.3, 0.1, 0.44], [-1.35, 0.65, 0.3, 0.1, 0.32], [-1.5, -1.55, 5.2, 0.7, 1.13], [-1.75, -3.05, 5.7, 0.3, 1.05], [-2.7, 2.85, 0.8, 1.1, 0.75], [-0.2, 2.85, 0.8, 1.1, 0.75], [2.35, 2.85, 0.7, 1.1, 0.75], [4.6, 2.45, 0.6, 0.9, 1.15], [1.5, -1.75, 0.8, 0.3, 1.17], [-3.7, 2.85, 0.2, 1.1, 1], [-1.7, 2.85, 0.2, 1.1, 1], [-1.2, 2.85, 0.2, 1.1, 1], [0.8, 2.85, 0.2, 1.1, 1], [-1.25, -0.95, 0.3, 0.5, 1.07], [-0.75, -0.65, 0.3, 0.5, 1.07], [2.3, -3.05, 0.4, 0.3, 0.92], [1.75, -1.4, 0.3, 0.4, 1.05], [1.35, 2.85, 0.1, 1.1, 1.02], [3.35, 2.85, 0.1, 1.1, 1.02], [-3.6, -0.8, 0.2, 0.4, 0.75], [-2.8, -0.8, 0.2, 0.4, 0.75], [-2, -0.8, 0.2, 0.4, 0.75], [0.4, -0.8, 0.2, 0.4, 0.75], [1.2, -0.8, 0.2, 0.4, 0.75], [1.35, -1.25, 0.5, 0.1, 1.17], [4.05, 2.05, 0.5, 0.1, 1.17], [4.05, 2.85, 0.5, 0.1, 1.17], [-4.4, -2.8, 0.2, 0.2, 0.94], [-4.55, -3.35, 0.1, 0.3, 0.92], [2.45, -3.35, 0.1, 0.3, 0.92], [-1.05, -3.35, 6.9, 0.3, 1.71], [4.05, 2.45, 0.5, 0.7, 1.47], [1.6, -3.05, 1, 0.3, 1.44], [1.35, -1.45, 0.3, 0.3, 1.61], [1.5, -2.85, 0.6, 0.1, 1.41]], kitchen: [[-1, 2.45, 0.4, 0.3, 0.57], [3.45, -2.55, 0.3, 0.3, 0.54], [3.65, -1.95, 0.3, 0.3, 0.64], [-3.4, 2.4, 0.2, 0.4, 0.33], [-1.25, 1.3, 0.3, 0.2, 0.33], [2.95, 2.5, 0.1, 0.4, 0.66], [3.85, 2.5, 0.1, 0.4, 0.66], [-0.9, 2.7, 0.2, 0.2, 0.54], [0.05, -2.15, 0.1, 0.3, 0.37], [1.1, -0.35, 2, 0.9, 1.06], [1.35, -2.65, 2.3, 0.7, 1.18], [3.7, 1.45, 0.6, 1.1, 0.89], [3.7, 0.6, 0.6, 0.4, 0.89], [0.1, -2.55, 0.2, 0.3, 1.01], [-1.75, -1.9, 0.3, 0.2, 1.24], [2.85, 1, 0.3, 0.2, 1.01], [-3.4, -1.9, 0.2, 0.2, 1.04], [-2.6, -1.9, 0.2, 0.2, 0.89], [3.55, 0.85, 0.3, 0.1, 0.88], [2.35, 1.35, 0.1, 0.3, 0.95], [-3.6, 1.2, 0.4, 1, 1.49], [3.85, 0.85, 0.3, 0.1, 1.28]], drug: [[1.95, 0.95, 1.1, 2, 0.6], [2.7, 0.95, 0.2, 2, 0.69], [-3.4, -2.3, 0.6, 0.5, 0.44], [-2.6, 2.85, 0.2, 0.4, 0.33], [1.6, -0.1, 0.6, 0.1, 0.68], [1.6, 2, 0.6, 0.1, 0.68], [-1.7, -2.9, 0.4, 0.1, 0.63], [-3.65, 0.35, 0.1, 0.4, 0.66], [3.15, 2.35, 0.1, 0.4, 0.33], [3.25, 2.55, 0.1, 0.4, 0.33], [2.6, 2.65, 0.2, 0.2, 0.32], [-2.85, 2.85, 0.1, 0.4, 0.33], [1.65, -2.9, 0.3, 0.1, 0.35], [-3.15, 0.9, 0.3, 0.1, 0.37], [-3.55, 2.8, 0.3, 0.1, 0.66], [2.75, 2.9, 0.1, 0.3, 0.33], [-0.85, -1.5, 2.3, 0.7, 1.14], [-2.85, -1.5, 1.1, 0.7, 1.18], [-3.75, -1.5, 0.5, 0.7, 1.07], [-2.1, -3, 3.4, 0.1, 0.95], [0.9, -1.5, 0.4, 0.7, 1.07], [0.8, -3, 2.2, 0.1, 1.22], [2.55, 0.95, 0.1, 2.2, 0.88], [-2.15, -1.35, 0.3, 0.4, 1.07], [0.5, -1.75, 0.4, 0.2, 1.18], [2.4, -0.95, 0.4, 0.2, 0.87], [-3.6, 0.75, 0.2, 0.4, 0.85], [-2.15, -1.75, 0.3, 0.2, 1.07], [2.2, -0.1, 0.6, 0.1, 0.85], [2.2, 2, 0.6, 0.1, 0.85], [-3.55, 2.65, 0.3, 0.2, 0.99], [-3.2, -2.9, 0.4, 0.1, 0.91], [2.3, -1.25, 0.2, 0.2, 0.88], [0.5, -1.2, 0.4, 0.1, 1.07], [-3.4, 0.85, 0.2, 0.2, 0.98], [-1.55, -1.9, 0.3, 0.1, 1.08], [-3.45, -1.7, 0.1, 0.3, 1.21], [-3.45, -1.3, 0.1, 0.3, 1.07], [-3.75, 2.8, 0.1, 0.3, 0.85], [-0.95, -3.15, 5.7, 0.2, 1.76], [-1.35, 0.95, 0.5, 2.2, 1.46], [0.45, -1.4, 0.3, 0.3, 1.6], [-2.5, 3.15, 0.2, 0.2, 1.6], [-2.15, -1.6, 0.3, 0.1, 1.39]], upper: [[4.75, -0.85, 0.5, 0.3, 0.56], [0.05, 0.1, 0.3, 0.2, 0.32], [-5.65, 0.8, 0.3, 0.2, 0.54], [4.85, 0.8, 0.3, 0.2, 0.54], [4.6, 0.9, 0.2, 0.2, 0.56], [1.55, 0.55, 0.1, 0.3, 0.35], [1.15, 1.05, 0.3, 0.1, 0.61], [-3, -1, 1, 0.4, 1.04], [5.35, 0.8, 0.5, 0.8, 1.04], [1.25, -1.15, 3.7, 0.1, 1.04], [-2, 1.15, 2.6, 0.1, 1.04], [1.6, 1.15, 2.6, 0.1, 1.04], [5.95, 0, 0.1, 2.4, 1.04], [3, 0.6, 0.4, 0.6, 1.19], [5, -1.15, 1.8, 0.1, 1.04], [-5.15, 1.15, 1.7, 0.1, 1.04], [-5.25, -1.15, 1.5, 0.1, 1.04], [-2.05, -1.15, 0.9, 0.1, 1.04], [4.7, 1.15, 0.8, 0.1, 1.04], [1.5, 0.85, 0.2, 0.3, 0.95], [3.25, 0.75, 0.1, 0.5, 1.19], [-3, -0.75, 0.4, 0.1, 0.75], [5.3, 0.3, 0.2, 0.2, 0.95], [2.75, 0.45, 0.1, 0.3, 1.17], [3.05, 0.95, 0.3, 0.1, 1.15], [5.75, 1.15, 0.3, 0.1, 1.04], [3.6, 1.15, 1.4, 0.1, 1.78]], r203a: [[-1.65, -0.75, 0.3, 0.9, 0.64], [-2.2, -1.85, 0.4, 0.5, 0.56], [-1.2, -2.15, 0.6, 0.3, 0.67], [-2.5, -1.1, 0.2, 0.8, 0.67], [-2.5, -0.4, 0.4, 0.4, 0.61], [2, -0.3, 0.4, 0.4, 0.45], [-1.95, -0.35, 0.3, 0.5, 0.61], [-1.85, -1.5, 0.1, 1.2, 0.62], [-2.2, -1.45, 0.2, 0.3, 0.56], [-1.95, -1.2, 0.1, 0.6, 0.61], [-2.65, -0.9, 0.1, 0.6, 0.69], [-2.85, 2, 0.3, 0.2, 0.52], [-2.55, -1.75, 0.1, 0.5, 0.56], [-2.35, -0.15, 0.5, 0.1, 0.53], [-1.95, -1.95, 0.1, 0.3, 0.7], [2.75, -0.35, 0.9, 2.1, 1.04], [-0.65, -2.45, 5.1, 0.1, 1.04], [-3.15, 0.05, 0.1, 4.9, 1.04], [-0.85, 2.45, 4.5, 0.1, 1.04], [-2.15, -0.95, 0.3, 0.7, 1], [3.15, 1.6, 0.1, 1.8, 1.04], [3.15, -1.95, 0.1, 1.1, 1.04], [2.75, 2.45, 0.7, 0.1, 1.04], [-2.35, -1.3, 0.1, 0.6, 0.78], [-2.2, -0.45, 0.2, 0.3, 0.83], [-2.45, -1.7, 0.1, 0.4, 0.73], [2.95, -2.45, 0.3, 0.1, 1.04], [-1.95, -1.65, 0.1, 0.3, 0.85], [-2.35, -0.75, 0.1, 0.3, 0.76], [-1.95, -0.75, 0.1, 0.3, 0.84], [2.75, 1.35, 0.5, 1.1, 1.46]], r206a: [[0, 0.35, 0.4, 0.3, 0.59], [-2.4, 1.85, 0.2, 0.5, 0.55], [-0.55, -2.1, 0.3, 0.2, 0.54], [2.75, -2.1, 0.3, 0.2, 0.66], [-0.15, 0.6, 0.3, 0.2, 0.46], [-2.75, 1.85, 0.1, 0.5, 0.55], [-1, -2.1, 0.2, 0.2, 0.54], [-0.5, -1.8, 0.2, 0.2, 0.68], [-0.95, -1.75, 0.3, 0.1, 0.68], [-0.35, 0.45, 0.3, 0.1, 0.45], [-0.75, -1.05, 2.1, 0.9, 1.1], [-3.15, 0, 0.1, 5, 1.04], [-0.85, 2.45, 4.5, 0.1, 1.04], [-0.9, -2.45, 4.4, 0.1, 1.04], [3.15, 1.25, 0.1, 2.5, 1.04], [3.15, -1.85, 0.1, 1.3, 1.04], [2.75, 2.45, 0.7, 0.1, 1.04], [-0.85, -0.4, 0.3, 0.2, 0.8], [-2.6, 1.85, 0.2, 0.3, 0.81], [2.9, -2.45, 0.4, 0.1, 1.04], [-0.8, -1.85, 0.4, 0.1, 1.1], [-0.55, -1.95, 0.3, 0.1, 1.1], [-0.75, -1.65, 0.3, 0.1, 0.81], [-2.8, 0.65, 0.4, 1.9, 1.76], [2, -2.4, 1.4, 0.2, 1.5], [3.1, -0.75, 0.2, 0.7, 1.76], [-3.05, 0.2, 0.1, 1, 1.46], [-2.55, 0.2, 0.1, 1, 1.46], [-2.85, -1.75, 0.1, 0.7, 1.61], [-0.8, -2, 0.2, 0.2, 1.36], [3.15, -0.2, 0.1, 0.4, 1.7]], records: [[2.1, 0, 0.4, 0.6, 0.65], [-0.6, 2.55, 0.4, 0.3, 0.6], [1.8, -0.05, 0.2, 0.3, 0.69], [0.15, 2.65, 0.1, 0.5, 0.33], [-3.8, -0.15, 0.4, 0.1, 0.64], [2.1, 0.4, 0.2, 0.2, 0.68], [-1.3, 0.8, 0.2, 0.2, 0.32], [3.8, 0.9, 0.2, 0.2, 0.52], [2.45, 0.05, 0.3, 0.1, 0.57], [-0.05, 2.45, 0.1, 0.3, 0.33], [-0.35, 2.65, 0.1, 0.3, 0.59], [-0.05, 2.75, 0.3, 0.1, 0.32], [2.7, -0.6, 0.6, 1.2, 1.08], [3.2, -0.1, 0.4, 0.8, 0.79], [2.25, -1.05, 0.3, 0.7, 0.79], [2.6, -1.35, 0.4, 0.3, 0.79], [2.9, 0.25, 0.2, 0.5, 0.79], [1.85, 0.45, 0.3, 0.3, 1.02], [3.1, -0.65, 0.2, 0.3, 0.79], [-3.85, -0.3, 0.3, 0.2, 1.08], [3.45, -0.1, 0.1, 0.6, 0.79], [1.65, 0.2, 0.3, 0.2, 1.01], [2.05, -1.1, 0.1, 0.4, 0.79], [2.3, -0.6, 0.2, 0.2, 0.79], [2.7, 0.1, 0.2, 0.2, 0.79], [2.35, -0.15, 0.1, 0.3, 0.78], [-2.75, -1.55, 0.5, 2.3, 1.58], [-1.15, -1.55, 0.5, 2.3, 1.78], [0.45, -1.55, 0.5, 2.3, 1.76], [2.6, -2.7, 2.2, 0.4, 1.76], [-3.65, 1.75, 0.5, 1.7, 1.76], [3.95, 0.2, 0.1, 0.4, 1.55], [-2.75, -0.35, 0.3, 0.1, 1.68], [-1.15, -0.35, 0.3, 0.1, 1.68], [0.45, -0.35, 0.3, 0.1, 1.68]], flat: [[-0.75, 1.2, 0.9, 0.6, 0.59], [-0.9, 2, 1.4, 0.4, 0.63], [-2.15, 0.05, 0.5, 0.5, 0.64], [0.8, -0.55, 0.4, 0.5, 0.58], [0.55, -0.45, 0.1, 0.5, 0.58], [-2.1, -0.3, 0.2, 0.2, 0.55], [-2.05, 2, 0.1, 0.4, 0.66], [-1.7, 1.9, 0.2, 0.2, 0.62], [-0.1, 1.9, 0.2, 0.2, 0.62], [0.25, 2, 0.1, 0.4, 0.66], [-3, 2.3, 0.2, 0.2, 0.37], [-0.9, 2.35, 0.4, 0.1, 0.65], [1.05, -0.45, 0.1, 0.3, 0.58], [-1.85, 0.15, 0.1, 0.3, 0.68], [-2.9, -0.1, 1, 2, 1.08], [0.75, 0.35, 0.9, 0.9, 0.92], [0, 2.65, 6.8, 0.1, 1.04], [2.95, -0.55, 0.5, 0.9, 1.03], [3.35, -0.8, 0.1, 3.8, 1.04], [-0.9, 2.45, 2, 0.1, 0.95], [-0.9, 2.25, 1.8, 0.1, 0.86], [-3.35, 1.75, 0.1, 1.7, 1.04], [-3.35, -1.9, 0.1, 1.6, 1.04], [-1.75, -0.2, 0.3, 0.4, 1.02], [-0.4, -2.65, 1, 0.1, 1.04], [-2.9, -2.65, 0.8, 0.1, 1.04], [-1.9, 2, 0.2, 0.4, 0.72], [0.1, 2, 0.2, 0.4, 0.72], [2.95, -2.65, 0.7, 0.1, 1.04], [0.75, -0.15, 0.7, 0.1, 0.9], [0.25, 0.35, 0.1, 0.7, 0.9], [1.25, 0.35, 0.1, 0.7, 0.9], [0.75, 0.85, 0.7, 0.1, 0.9], [1.5, -2.65, 0.6, 0.1, 1.04], [3.35, 2.35, 0.1, 0.5, 1.04], [2.95, 2.35, 0.5, 0.1, 0.97], [-2.3, -0.3, 0.2, 0.2, 0.79], [0.75, -0.25, 0.3, 0.1, 0.9], [0.15, 0.35, 0.1, 0.3, 0.9], [1.35, 0.35, 0.1, 0.3, 0.9], [0.75, 0.95, 0.3, 0.1, 0.9], [3.15, 2.25, 0.3, 0.1, 0.97], [-1.25, 2.35, 0.3, 0.1, 0.83], [-0.55, 2.35, 0.3, 0.1, 0.83], [0.65, -2.45, 1.1, 0.5, 1.65], [-1.7, -2.65, 1.6, 0.1, 1.78]], chief: [[0.9, 1.35, 1, 1.1, 0.39], [0.9, 2.2, 1.4, 0.4, 0.52], [0.3, -2.15, 0.6, 0.5, 0.56], [0.9, 2.6, 1, 0.2, 0.58], [-0.5, 0.05, 0.4, 0.3, 0.45], [1.15, 0.3, 0.3, 0.4, 0.49], [1.4, 0.45, 0.2, 0.3, 0.59], [-1.6, -1.2, 0.2, 0.2, 0.34], [-1.2, -1, 0.2, 0.2, 0.34], [0.3, 2.5, 0.2, 0.2, 0.58], [1.5, 2.5, 0.2, 0.2, 0.58], [-1.65, 2.15, 0.3, 0.1, 0.68], [0.15, 2.25, 0.1, 0.3, 0.52], [1.65, 2.25, 0.1, 0.3, 0.52], [-2.05, 2.25, 0.3, 0.1, 0.62], [-1.45, 2.55, 0.3, 0.1, 0.62], [-1.85, 2.65, 0.3, 0.1, 0.68], [0.25, -1.1, 2.3, 1, 1.12], [0, 2.85, 7.4, 0.1, 1.04], [-1.35, -2.85, 4.7, 0.1, 1.04], [-3.65, -0.95, 0.1, 3.7, 1.04], [3.05, -2.85, 1.3, 0.1, 1.04], [3.65, 2.25, 0.1, 1.1, 1.04], [-3.65, 2.35, 0.1, 0.9, 1.04], [3.65, -2.5, 0.1, 0.6, 1.04], [-3.1, -0.75, 0.2, 0.3, 1.14], [3.65, -0.75, 0.1, 0.5, 1.04], [-3.3, -0.6, 0.2, 0.2, 0.95], [-0.7, 0.3, 0.2, 0.2, 0.97], [-1.7, 2.25, 0.4, 0.1, 1.14], [-2, 2.35, 0.4, 0.1, 1.2], [-1.5, 2.45, 0.4, 0.1, 1.2], [-1.8, 2.55, 0.4, 0.1, 1.14], [0.15, -1.85, 0.3, 0.1, 0.87], [3.35, -1.6, 0.7, 1.2, 1.7], [3.45, 0.1, 0.5, 1.2, 1.75], [1.7, -2.85, 1.4, 0.1, 1.78], [3.35, 2.3, 0.3, 0.4, 1.46], [3.65, 1.25, 0.1, 0.9, 1.66], [-1.55, 2.35, 0.5, 0.1, 1.36], [-1.95, 2.45, 0.5, 0.1, 1.36], [3.15, 2.45, 0.1, 0.3, 1.46]], pump: [[-0.55, 2.6, 6.1, 0.2, 0.41], [-1.25, 2.3, 0.3, 0.4, 0.37], [-0.75, 2.3, 0.3, 0.4, 0.37], [3.1, 2.6, 0.6, 0.2, 0.41], [0.75, 1.55, 0.3, 0.3, 0.35], [3.7, -0.6, 0.2, 0.2, 0.69], [0.4, 1.6, 0.2, 0.2, 0.32], [3.05, 0.15, 0.3, 0.1, 0.37], [1.05, 1.45, 0.3, 0.1, 0.34], [2.65, 2.65, 0.3, 0.1, 0.41], [-3.45, 1.3, 0.5, 1.8, 1.16], [-1.9, 0.9, 0.6, 0.6, 0.92], [-0.25, -1.55, 0.5, 0.5, 0.91], [1.55, -1.55, 0.5, 0.5, 0.91], [2.65, 2.3, 0.5, 0.4, 0.9], [3.3, 1.9, 0.4, 0.4, 0.88], [0.6, -1.55, 0.2, 0.3, 0.89], [2.4, -1.55, 0.2, 0.3, 0.89], [-1.95, 0.1, 0.3, 0.2, 0.94], [3.4, 0.35, 0.2, 0.3, 0.96], [3.7, -0.4, 0.2, 0.2, 1.15], [3.6, 2.6, 0.2, 0.2, 1.13], [0.05, -1.55, 0.1, 0.3, 0.96], [1.85, -1.55, 0.1, 0.3, 0.96], [2.65, 2.05, 0.3, 0.1, 0.9], [2.65, 2.55, 0.3, 0.1, 0.9], [-3.75, 1.3, 0.1, 1.6, 1.54], [0.25, -1.55, 0.3, 0.3, 1.67], [2.05, -1.55, 0.3, 0.3, 1.67], [-1.9, 0.4, 0.2, 0.4, 1.49], [-0.8, -2.75, 0.4, 0.1, 1.65]], voss: [[0.6, -1, 0.1, 3.8, 3], [-2.2, -2.3, 2.4, 0.8, 0.95], [3.2, -1.7, 1, 2, 0.95], [-3.6, -0.6, 0.5, 1.4, 0.95], [2.2, 2.5, 1.6, 0.5, 0.95]], tramhill: [[6.7, -8.6, 3.8, 10.8, 3], [6.7, 6.55, 3.8, 11.9, 3], [0.9, -1.5, 2.4, 8.5, 2.4, 0.419], [-3.3, 6.6, 1.9, 4.4, 2.4, -0.105], [3.4, 8.6, 1.9, 4.4, 2.4, 0.209], [7.6, -2.3, 1.6, 1, 0.95], [4.3, -9.5, 0.4, 0.4, 3], [-4.3, -6.5, 0.4, 0.4, 3]], plaza: [[-9, -8.15, 8, 3.3, 3], [9, -8.15, 8, 3.3, 3], [0, 1.2, 2.4, 2.4, 0.95], [7.6, 0.4, 2.6, 10, 2.4, 1.082], [-7.2, -2.2, 1.8, 0.8, 0.95], [-4.8, -2.2, 1.8, 0.8, 0.95], [-9.6, -2.2, 1.8, 0.8, 0.95], [3, 5.6, 1.9, 4.4, 2.4, -0.524], [-4.3, -8.9, 0.8, 0.8, 3], [4.3, -8.9, 0.8, 0.8, 3], [-2.4, -8.9, 0.7, 0.7, 3], [2.4, -8.9, 0.7, 0.7, 3], [11.8, 6, 0.7, 2, 0.95], [11.8, -3.5, 0.7, 2, 0.95]], police: [[-7.35, 6.15, 2.5, 1.5, 3], [7.35, 6.15, 2.5, 1.5, 3], [-2, -4.95, 0.12, 0.6, 3], [2, -4.95, 0.12, 0.6, 3], [0, 2.2, 1.6, 1.6, 0.95], [-4, 4.3, 2.4, 0.9, 0.95], [-6, 0.8, 0.2, 12.4, 0.95], [6, 0.8, 0.2, 12.4, 0.95], [-2, -3.1, 0.15, 3, 3], [2, -3.1, 0.15, 3, 3], [4, -5.42, 3.9, 0.12, 3], [-4, -5.42, 3.9, 0.12, 3], [4.2, 5.4, 2.4, 1.6, 0.95], [-3.6, -2.6, 0.7, 0.7, 3], [3.6, -2.6, 0.7, 0.7, 3], [2.3, 6.3, 1.6, 0.6, 0.95, 0.349]], longroom: [[-1.35, -5.8, 15.1, 2.8, 3], [-1.2, -1.6, 11, 0.9, 2.4], [-4.2, 2.2, 2.2, 0.9, 0.95], [1.4, 2.2, 2.2, 0.9, 0.95], [5, -4, 2, 0.6, 0.95], [-3, -4.1, 7, 0.5, 0.95], [6.1, -6, 0.15, 2.6, 3]], clockroom: [[0, -0.9, 1.8, 1.1, 0.95], [-2.9, -1.9, 0.9, 0.9, 3], [-2.05, 0.95, 2.8, 0.08, 3], [2.05, 0.95, 2.8, 0.08, 3], [2.6, -2.2, 1.4, 0.4, 0.95]], pupper: [[1.1, 3.8, 11.4, 5.2, 3], [4.6, -0.9, 1.6, 0.5, 0.95], [-1.4, -0.95, 2.4, 0.45, 0.95], [3.4, 0.95, 1.2, 0.4, 0.95], [-6.4, 3, 0.5, 1.6, 0.95]], pbreak: [[-2.05, -0.9, 1, 2, 0.95], [0.4, -1.5, 1.2, 0.8, 0.95], [2.3, -0.9, 0.5, 1.2, 0.95]], pyard: [[-2.6, 3.6, 2.4, 0.9, 0.95], [3.6, 2.8, 0.8, 0.8, 3], [-3.6, -2.6, 1.4, 1.4, 0.95], [3.4, -3.6, 1.8, 1.2, 0.95, 0.314], [6.55, -3.9, 0.12, 6, 3]], evidence: [[-0.2, 0.2, 3.4, 0.5, 0.95], [2.5, 1.5, 0.6, 1.4, 0.95], [-0.6, -2.1, 2.4, 0.5, 0.95]], bonded: [[-4.25, 4.1, 5.3, 3.8, 3], [4.25, 4.1, 5.3, 3.8, 3], [-3.4, 1.3, 0.9, 0.9, 3], [-3.4, -1.3, 0.9, 0.9, 3], [3.4, 1.3, 0.9, 0.9, 3], [3.4, -1.3, 0.9, 0.9, 3], [0, -1.7, 3.2, 0.8, 0.95], [0.9, 4.9, 0.9, 2, 0.95]], chapel: [[-7.1, -7.5, 9.8, 4, 3], [3.9, 5.75, 19.8, 8.5, 3], [8, -7.5, 11.6, 4, 3], [7.2, -0.2, 9, 2.5, 2.4, -0.209], [-2.9, -5.75, 1.2, 0.5, 0.95], [2.9, -5.75, 1.2, 0.5, 0.95], [-6.4, -4.8, 0.5, 0.5, 3], [3.4, -4.8, 0.5, 0.5, 3], [0, -8.8, 1.8, 0.6, 0.95]], forecourt: [[0, 1.6, 3.8, 3.8, 2.4], [-6.2, -3.4, 3.4, 2.8, 2.4], [7.2, -1.6, 2.1, 5.4, 2.4, 0.14], [7.8, 4.6, 2.1, 5.4, 2.4, -0.105], [-4, 6.6, 2.1, 5.4, 2.4, 1.501], [-2.8, -6.4, 0.3, 0.3, 3], [2.8, -6.4, 0.3, 0.3, 3]], atrium: [[5.7, -6.75, 2.4, 2.3, 3], [0, 0.4, 3, 3, 2.4], [3.8, 5.4, 2.4, 0.6, 0.95], [-3.4, 5.6, 2.4, 0.6, 0.95], [4.6, -2.6, 0.95, 2, 0.95, 0.349], [2.4, -3.6, 0.95, 2, 0.95, -0.244], [-3.2, -3.4, 0.95, 2, 0.95, 0.175], [-0.4, -5.5, 9.8, 0.12, 3], [-5.25, -3, 0.12, 5.1, 3], [4.55, -6.8, 0.12, 2.2, 3]], kids: [[1.65, -1.95, 0.5, 2.7, 3], [-0.8, 0.4, 1.6, 0.9, 0.95], [-3.6, -2.4, 0.9, 1.7, 0.95], [-1.8, -2.6, 0.9, 1.4, 0.95], [0.2, -2.6, 0.9, 1.4, 0.95], [-3.4, 2.7, 1.7, 0.9, 0.95], [3.8, 1.6, 0.9, 1.7, 0.95], [1.65, -2.1, 0.12, 2.5, 3], [2.1, -0.7, 1.3, 0.12, 3], [4.1, -0.7, 0.6, 0.12, 3]], viaduct: [[-7.5, -9, 4, 10, 3], [-7.5, 5, 4, 8, 3], [0.4, -6.2, 1.9, 1.9, 0.95], [0.4, 4.6, 1.9, 1.9, 0.95], [-2.4, -1.8, 2.4, 5.2, 2.4, 0.489], [4.7, -2.2, 0.8, 3.6, 0.95], [-8.4, -2.6, 1.8, 0.8, 0.95], [3.6, -10.8, 1.9, 4.4, 2.4, 0.14]], intake: [[-2.55, 1.6, 2.7, 5.2, 3], [-3.65, 6.6, 0.5, 4.8, 3], [2.55, 1.6, 2.7, 5.2, 3], [3.65, 6.6, 0.5, 4.8, 3], [-2.2, 7, 1.4, 2.8, 0.95], [2.7, 8.2, 1, 1, 3], [0, -5, 2.6, 1, 0.95], [-3.5, -3.4, 0.6, 2.8, 0.95], [3.5, -7.6, 0.6, 0.6, 3]], shaft: [[6.647, 6.647, 8.616, 2, 3, 0.785], [6.647, -6.647, 8.616, 2, 3, 2.356], [-6.647, -6.647, 8.616, 2, 3, 3.927], [-6.647, 6.647, 8.616, 2, 3, 5.498], [0, 0, 10.8, 4.474, 1.1, 0], [0, 0, 10.8, 4.474, 1.1, 0.785], [0, 0, 10.8, 4.474, 1.1, 1.571], [0, 0, 10.8, 4.474, 1.1, 2.356], [0, 0, 1.6, 1.6, 3, 0.4]], lounge: [[4.2, -2.2, 3.4, 3.4, 3], [-1.6, 0.6, 4.6, 1.2, 0.95], [-1.8, -3.4, 2.2, 0.7, 0.95], [4.4, 3.3, 1.8, 0.7, 0.95], [1.9, -2.9, 0.6, 1.4, 0.95]], cold: [[1.6, 0, 12.4, 2.6, 3], [1.6, 0, 12.4, 2.5, 2.4], [-7.4, 1.8, 0.5, 1.2, 0.95], [4.6, 3.6, 2, 0.5, 0.95]], grow: [[-3.7, -6.85, 3, 0.9, 3], [-3.3, 6.5, 3.6, 1.4, 0.95], [3.3, 6.5, 3.6, 1.4, 0.95], [-3.3, 3, 3.6, 1.4, 0.95], [3.3, 3, 3.6, 1.4, 0.95], [-3.3, -0.5, 3.6, 1.4, 0.95], [3.3, -0.5, 3.6, 1.4, 0.95], [-3.3, -4, 3.6, 1.4, 0.95], [3.3, -4, 3.6, 1.4, 0.95], [-3.6, -7.2, 3, 0.12, 3], [1.9, -6.3, 8, 0.12, 3], [4.8, -7.6, 1.6, 0.7, 0.95]], control: [[5.5, -0.85, 2.8, 3.1, 3], [-1.6, -1.5, 5, 0.8, 0.95], [4.1, -0.9, 0.1, 3.1, 3], [5.5, 0.65, 2.8, 0.1, 3]], lab: [[-2.9, 6, 1.3, 1.3, 0.95], [-2.9, 3, 1.3, 1.3, 0.95], [-2.9, 0, 1.3, 1.3, 0.95], [-2.9, -3, 1.3, 1.3, 0.95], [-2.9, -6, 1.3, 1.3, 0.95], [2.9, 6, 1.3, 1.3, 0.95], [2.9, 3, 1.3, 1.3, 0.95], [2.9, 0, 1.3, 1.3, 0.95], [2.9, -3, 1.3, 1.3, 0.95], [2.9, -6, 1.3, 1.3, 0.95], [-3.75, 6, 0.12, 7.6, 3], [-2.4, -8.6, 1.5, 1.5, 0.95], [2.4, -8.4, 1, 0.6, 0.95]], testroom: [[5.657, 5.657, 7.456, 2, 3, 0.785], [5.657, -5.657, 7.456, 2, 3, 2.356], [-5.657, -5.657, 7.456, 2, 3, 3.927], [-5.657, 5.657, 7.456, 2, 3, 5.498]], under: [[-2.5, 3.45, 11, 3.5, 3], [7.2, 3.45, 1.5999999999999996, 3.5, 3], [-3.4, -1.5, 0.35, 0.35, 2]], underpass: [[-6.699999999999999, -9, 3.8, 10, 3], [-6.699999999999999, 7.25, 3.8, 10.5, 3], [-3.9, -5, 0.9, 0.9, 4], [-3.9, 2, 0.9, 0.9, 4], [3.9, -5, 0.9, 0.9, 4], [3.9, 2, 0.9, 0.9, 4], [-6.8, -3.3, 0.6, 0.6, 0.9], [-7.6, 0.1, 1.4, 1.4, 1.2]] };

// ../../../../../home/user/machine_vision-test/game/web/src/kitroom.js
var PI = Math.PI;
var H = PI / 2;
var D = PI / 180;
var solids = (k, list) => list.forEach((c) => k.solid(...c));
var box = (k, id) => solids_default[id].forEach((c) => k.solid(...c));
var cam = (plate, ...zone) => zone.length ? { plate, zone } : { plate };
var say = (...t) => async (g) => g.ui.say(t);
var look = (id, x, z, r, ...t) => ({ id, at: [x, z], r, run: say(...t) });
var type = (at, r = 0.7) => ({ id: "type", at, r, run: (g) => g.typewriter() });
var chest = (at, r = 0.7) => ({ id: "box", at, r, run: (g) => g.itemBox() });
var tube = (k, x, z, y, i, o = {}) => k.lamp(x, y, z, o.c ?? "#dff4d8", i, { shadow: true, spot: [x, 0, z], angle: 1.4, dist: 10, ...o });
function outdoors(k, sun = 0.9, drops = 900) {
  const s = new DirectionalLight("#8fa6c8", sun);
  s.castShadow = true;
  s.shadow.mapSize.set(1024, 1024);
  Object.assign(s.shadow.camera, { left: -5, right: 5, top: 5, bottom: -5, near: 1, far: 30 });
  s.shadow.bias = -5e-4;
  s.shadow.normalBias = 0.02;
  s.shadow.radius = 5;
  k.scene.add(s, s.target);
  const p = new Float32Array(drops * 6), g = new BufferGeometry();
  for (let i = 0; i < drops; i++) {
    const x = (Math.random() - 0.5) * 16, y = Math.random() * 9, z = (Math.random() - 0.5) * 16;
    p.set([x, y, z, x + 0.015, y + 0.34, z], i * 6);
  }
  g.setAttribute("position", new BufferAttribute(p, 3));
  const rain = new LineSegments(g, overlay(new LineBasicMaterial({ color: "#9db4cc", opacity: 0.16, depthWrite: false, fog: false })));
  rain.frustumCulled = false;
  k.scene.add(rain);
  return (w, dt) => {
    const f = w.focus;
    if (f) {
      s.position.set(f.x + 2.2, f.y + 14, f.z + 1.5);
      s.target.position.copy(f);
      rain.position.set(f.x, 0, f.z);
    }
    const a = g.attributes.position;
    for (let i = 0; i < a.count; i += 2) {
      let y = a.getY(i) - dt * 13;
      if (y < 0) y += 9;
      a.setY(i, y);
      a.setY(i + 1, y + 0.34);
    }
    a.needsUpdate = true;
  };
}

// ../../../../../home/user/machine_vision-test/game/web/src/rooms_civic.js
var CIVIC = {
  astair: {
    name: "\u8001\u516C\u5BD3 \u697C\u68AF\u95F4",
    area: 1,
    amb: "inside",
    surface: "wood",
    map: [2.4, 8.1, 1.5, 1.7],
    bounds: [-3.2, -3.2, 3.2, 3.2],
    cams: [{ plate: "astair1", zone: [-3.2, -3.2, 3.2, 3.2] }, { plate: "astair2" }],
    catchers: [[-3.2, -3.2, 3.2, 3.2, 6e-3]],
    build(k) {
      solids(k, [[-2.4, -1.5, 1.62, 3.5, 2.2], [2.4, -1.45, 1.66, 3.6, 0.9], [0.2, 1.4, 0.75, 0.6, 0.4, 30 * D], [-1, 0.9, 0.6, 0.6, 0.4], [2.85, 2.85, 0.5, 0.5, 0.9], [0.9, 2.2, 0.4, 0.4, 0.3], [1.05, -2.85, 0.5, 0.6, 0.8], [-0.7, -2.95, 0.6, 0.3, 0.3]]);
      k.ambient("#7c745c", "#33261a", 0.72);
      k.lamp(0, 3.9, 0.4, "#ffc684", 30, { shadow: true, spot: [0, 0, 0.4], angle: 1.3, dist: 9 });
      k.lamp(-0.75, 0.5, -2.7, "#ff9a48", 4, { dist: 4, flicker: true });
      k.lamp(2.4, 0.4, -2.2, "#9ec4ff", 8, { dist: 5 });
    },
    doors: [{ id: "as1", at: [-1.3, 2.9], style: "metal", to: { room: "garage", pos: [-5.4, -4.7], yaw: 0 } }, { id: "as2", at: [0.15, -2.95], to: { room: "apartment", pos: [-1.4, 2.1], yaw: PI } }, { id: "as3", at: [-2.95, 1.9], r: 0.7, key: "key301", lockMsg: ["301 \u5BA4\u3002\u95E8\u724C\u4E0B\u9762\u8D34\u7740\u4E00\u679A\u8B66\u5FBD\u3002", "\u95E8\u9501\u7740\u3002\u95E8\u7F1D\u5E95\u4E0B\uFF0C\u6709\u5F71\u5B50\u5728\u52A8\u3002"], to: { room: "flat", pos: [2.6, 1.6], yaw: -H } }],
    items: [{ id: "as_note", file: "neighbour", pos: [0.75, 0.012, 0.55], at: [0.75, 0.6], ry: 0.5 }, { id: "as_ammo", item: "ammo9", n: 10, pos: [1.2, 0, 1.75], at: [1.2, 1.7] }],
    spots: [
      look("kids", -2.8, 0.45, 0.6, "\u51E0\u5F20\u8721\u7B14\u753B\u8D34\u5728\u697C\u68AF\u8FB9\u3002\u753B\u4E0A\u7684\u4E00\u5BB6\u4EBA\u90FD\u5728\u7B11\u3002", "\u6700\u53F3\u8FB9\u90A3\u5F20\u6CA1\u6709\u753B\u8138\u3002"),
      look("up", -2.4, 0.55, 0.45, "\u5F80\u4E0A\u7684\u697C\u68AF\u5806\u6EE1\u4E86\u5BB6\u5177\u3002", "\u6709\u4EBA\u5728\u697C\u4E0A\u6162\u6162\u5730\u8D70\u3002\u8D70\u5230\u5934\uFF0C\u8F6C\u8EAB\uFF0C\u518D\u8D70\u56DE\u6765\u3002"),
      look("down", 2.35, 0.65, 0.5, "\u5F80\u4E0B\u4E24\u7EA7\u5C31\u662F\u6C34\u3002\u6574\u4E2A\u5730\u4E0B\u5BA4\u90FD\u6DF9\u4E86\u3002", "\u6C34\u9762\u4E0A\u6F02\u7740\u4E00\u53EA\u62D6\u978B\u3002"),
      look("candle", -0.6, -2.4, 0.5, "\u8721\u70DB\u56F4\u7740\u4E24\u5F20\u7167\u7247\u3002", "\u8721\u6CB9\u662F\u4ECA\u665A\u624D\u51DD\u4F4F\u7684\u3002"),
      look("girl", 1.05, -2.2, 0.5, "\u5979\u9760\u7740\u5899\u5750\u7740\uFF0C\u50CF\u662F\u8D70\u7D2F\u4E86\u3002", "\u624B\u91CC\u7684\u94A5\u5319\u5DF2\u7ECF\u63D2\u4E0D\u8FDB\u4EFB\u4F55\u4E00\u6247\u95E8\u3002"),
      look("man", 0, -0.4, 0.45, "\u4E00\u4E2A\u7537\u4EBA\u8DB4\u5728\u8D70\u5ECA\u4E2D\u95F4\u3002\u4ED6\u662F\u671D\u7740\u697C\u4E0A\u722C\u7684\u3002", "\u5730\u4E0A\u7684\u62D6\u75D5\u4ECE 304 \u7684\u95E8\u53E3\u5F00\u59CB\u3002")
    ],
    enemies: [{ id: "e1", kind: "patient", pos: [1.05, 0.9], yaw: PI }]
  },
  squad: {
    name: "\u4FA6\u63A2\u5BA4\u4E0E\u62D8\u7559\u5BA4",
    area: 1,
    amb: "inside",
    surface: "stone",
    map: [4.5, 3.7, 2.5, 1.9],
    bounds: [-6.2, -4.2, 6.2, 4],
    cams: [{ plate: "squad1", zone: [-6.2, -4.2, 0.6, 4] }, { plate: "squad2", zone: [-0.6, -4.2, 6.2, 4] }, { plate: "squad3" }, { plate: "squad4" }],
    catchers: [[-6.2, -4.2, 6.2, 4, 6e-3]],
    build(k) {
      solids(k, [
        [-0.3, -1.75, 2.6, 0.1, 3],
        [1.46, -1.75, 0.92, 0.1, 3],
        [3.19, -1.75, 0.85, 0.1, 3],
        [4.06, -1.75, 0.92, 0.1, 3],
        [5.8, -1.75, 0.83, 0.1, 3],
        [-1.6, -3, 0.14, 2.6, 3],
        [1, -3, 0.14, 2.6, 3],
        [3.6, -3, 0.14, 2.6, 3],
        [2.86, -2.17, 0.08, 0.85, 3],
        [2.3, -3.8, 1.95, 0.8, 0.5],
        [4.9, -3.8, 1.95, 0.8, 0.5],
        [3.2, -2.7, 0.4, 0.4, 0.4],
        [5.8, -2.7, 0.4, 0.4, 0.4],
        [-5.95, 2.07, 0.55, 2.55, 2],
        [-5.85, -3.55, 0.6, 0.9, 1],
        [-4.4, -3.85, 0.9, 0.55, 1],
        [-3.2, 0.55, 1.65, 0.85, 0.8, 6 * D],
        [-3.1, 2.7, 1.65, 0.85, 0.8, 4 * D],
        [-0.4, 1.9, 1.65, 0.85, 0.8, 12 * D],
        [2.3, 2.5, 1.65, 0.85, 0.8, -4 * D],
        [-0.35, 2.85, 0.55, 0.6, 1.2],
        [-3.1, 1.55, 0.5, 0.5, 0.8],
        [-1.7, 0.5, 0.6, 0.6, 0.4],
        [4.9, 3.4, 1.1, 0.4, 1.6, 26 * D],
        [5.75, -0.6, 0.5, 1.1, 1.8],
        [5, 0.4, 0.5, 0.5, 0.6],
        [-1.75, -1.35, 0.3, 0.3, 0.6]
      ]);
      k.ambient("#7c8472", "#30281e", 0.72);
      tube(k, -3.4, 1.2, 2.7, 22);
      tube(k, 3.8, 1.2, 2.7, 15);
      k.lamp(-0.2, 2.6, -2.8, "#cfe8c8", 5, { dist: 5 });
      k.lamp(2.4, 2.6, -2.8, "#cfe8c8", 7, { dist: 5, flicker: true });
      k.lamp(5, 2.5, -1.6, "#ff2418", 8, { dist: 6 });
      k.lamp(-5.2, 2.2, -0.6, "#ffc07a", 8, { dist: 6 });
      k.lamp(5.9, 2.2, 2.4, "#ffc07a", 8, { dist: 6 });
    },
    doors: [{ id: "sq2", at: [-5.95, -1.6], r: 0.8, style: "metal", flag: "evopen", lockMsg: ["\u8BC1\u7269\u5E93\u3002\u6709\u4EBA\u4ECE\u53E6\u4E00\u8FB9\u7528\u94C1\u67DC\u9876\u6B7B\u4E86\u95E8\u3002", "\u95E8\u4E0A\u5199\u7740\uFF1A\u201C\u6C83\u65AF\u65E9\u5C31\u77E5\u9053\u3002\u201D"], to: { room: "evidence", pos: [2, -1.2], yaw: -H } }, { id: "sq1", at: [5.95, 2.4], r: 0.8, style: "metal", to: { room: "police", pos: [-5, 0.5], yaw: H } }],
    items: [{ id: "sq_key", item: "key301", pos: [-3.45, 0.8, 0.4], at: [-3.3, -0.1], ry: 0.4, scale: 1.5 }, { id: "sq_memo", file: "milo", pos: [-0.75, 0.8, 1.72], at: [-0.6, 1.25], ry: 0.4 }, { id: "sq_shell", item: "shells", n: 6, pos: [2, 0.8, 2.4], at: [2, 1.85] }, { id: "sq_red", item: "herbR", pos: [5.7, 0, -3.1], at: [5.5, -2.9] }, { id: "sq_green", item: "herbG", pos: [2.9, 0, -3.1], at: [2.6, -2.95] }],
    spots: [
      { id: "locker", at: [-5.4, 1.76], r: 0.7, run: async (g) => {
        if (g.flag("locker")) return g.ui.say(["C \u67DC\u5F00\u7740\u3002\u91CC\u9762\u5DF2\u7ECF\u7A7A\u4E86\u3002"]);
        await g.ui.say(["\u56DB\u4E2A\u8BC1\u7269\u67DC\uFF0C\u5171\u7528\u4E00\u53EA\u5BC6\u7801\u76D8\u3002", "C \u67DC\u7684\u95E8\u7F1D\u91CC\uFF0C\u6709\u4EC0\u4E48\u94DC\u7684\u4E1C\u897F\u53CD\u7740\u5149\u3002"]);
        const c = await g.ui.code("\u8BC1\u7269\u67DC\u5BC6\u7801\uFF08\u4E09\u4F4D\uFF09", 3);
        if (c == null) return;
        if (c !== "176") {
          g.audio.play("deny");
          return g.ui.say(["\u201C\u5494\u201D\u7684\u4E00\u58F0\uFF0C\u9501\u53C8\u5F39\u4E86\u56DE\u53BB\u3002"]);
        }
        g.audio.play("unlock");
        if (!await g.ui.pickup("weightFish", 1) || !await g.give("weightFish", 1)) return;
        g.setFlag("locker");
        if (!await g.give("ammo44", 6)) g.s.box.push({ id: "ammo44", n: 6 });
        await g.ui.say(["\u8FD8\u6709\u4E00\u76D2\u70B9\u56DB\u56DB\u5B50\u5F39\u3002", "\u6807\u7B7E\u4E0A\u5199\u7740\uFF1A\u201CC-17\u3002\u5927\u5385\u516C\u5E73\u79E4\uFF0C\u9C7C\u3002\u5C40\u957F\u4EE4\uFF1A\u4E0D\u5F97\u5F52\u8FD8\u539F\u5904\u3002\u201D", "\u62D8\u7559\u5BA4\u91CC\uFF0C\u6709\u4EC0\u4E48\u4E1C\u897F\u7AD9\u8D77\u6765\u4E86\u3002"]);
        g.audio.play("scream");
        g.shake(0.3);
        g.spawn("r1");
        g.spawn("r2");
      } },
      look("cell1", -0.2, -1.4, 0.5, "\u7B2C\u4E00\u95F4\u3002\u91CC\u9762\u7684\u4EBA\u9760\u5899\u5750\u7740\uFF0C\u4E00\u76F4\u5728\u5899\u4E0A\u5212\u9053\u9053\u3002", "\u5212\u5230\u7B2C\u4E03\u9053\u5C31\u505C\u4E86\u3002"),
      look("cell2", 2.3, -1.3, 0.5, "\u7B2C\u4E8C\u95F4\u3002\u95E8\u662F\u7528\u94A5\u5319\u6253\u5F00\u7684\u3002", "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u539F\u8C05\u6211\u4EEC\u201D\u3002\u94A5\u5319\u8FD8\u63D2\u5728\u9501\u4E0A\u3002"),
      look("cell3", 4.9, -1.2, 0.5, "\u7B2C\u4E09\u95F4\u3002\u6805\u95E8\u8EBA\u5728\u5916\u9762\u7684\u5730\u4E0A\uFF0C\u94F0\u94FE\u662F\u671D\u5916\u65AD\u7684\u3002", "\u94C1\u95E8\u3002\u671D\u5916\u3002"),
      look("board", 3, 3.3, 0.6, "\u8F6F\u6728\u677F\u4E0A\u9489\u7740\u5341\u4E00\u4E2A\u4EBA\u7684\u7167\u7247\uFF0C\u7EA2\u7EBF\u5168\u90FD\u8FDE\u5230\u540C\u4E00\u4E2A\u5730\u65B9\uFF1A", "\u201C\u5723\u827E\u683C\u5C3C\u4E1D\u533B\u9662\uFF0CC \u75C5\u533A\u201D\u3002"),
      look("suicide", -0.4, 1.3, 0.45, "\u4ED6\u5750\u5728\u81EA\u5DF1\u7684\u4F4D\u5B50\u4E0A\uFF0C\u684C\u4E0A\u6446\u7740\u4E00\u5F20\u5168\u5BB6\u798F\u3002", "\u62A5\u544A\u5199\u5230\u4E00\u534A\uFF1A\u201C\u6211\u5EFA\u8BAE\u7ACB\u523B\u901A\u77E5\u2014\u2014\u201D"),
      look("city", 2.7, 1.9, 0.4, "\u952E\u76D8\u4E0A\u5168\u662F\u5E72\u6389\u7684\u8840\u6307\u5370\u3002", "\u5C4F\u5E55\u4E0A\u53EA\u6709\u4E00\u884C\u5B57\uFF1A\u201C\u7EBF\u8DEF\u5FD9\uFF0C\u8BF7\u7A0D\u5019\u3002\u201D"),
      look("chalk", 4.5, 2.9, 0.5, "\u9ED1\u677F\u4E0A\u662F\u64A4\u79BB\u8DEF\u7EBF\uFF1A\u6D77\u5173\u5BAB\u2014\u2014\u4E0A\u57CE\u2014\u2014\u516C\u56ED\u2014\u2014\u5730\u94C1\u2014\u2014\u7801\u5934\u3002", "\u6BCF\u4E00\u6BB5\u540E\u9762\u90FD\u6253\u4E86\u53C9\uFF0C\u53EA\u6709\u7801\u5934\u6CA1\u6709\u3002"),
      look("duty", -3.1, 2.1, 0.72, "\u62BD\u5C49\u91CC\u6709\u534A\u74F6\u5A01\u58EB\u5FCC\uFF0C\u548C\u4E00\u5F20\u6CA1\u5BC4\u51FA\u53BB\u7684\u751F\u65E5\u5361\u3002")
    ],
    enemies: [{ id: "e1", kind: "cop", pos: [0.9, 0.2], yaw: H }, { id: "e2", kind: "cop", pos: [-4.6, -2.2], yaw: 0, mode: "eat" }, { id: "r1", kind: "runner", pos: [4.9, -2.7], yaw: 0, hidden: true }, { id: "r2", kind: "patient", pos: [2.35, -2.6], yaw: 0, hidden: true }]
  },
  hstair: {
    name: "\u533B\u9662 \u697C\u68AF\u95F4",
    area: 2,
    amb: "inside",
    surface: "stone",
    map: [0, 4.2, 1.8, 1.9],
    bounds: [-3.2, -3.6, 3.2, 3.4],
    cams: [{ plate: "hstair1", zone: [-3.2, -3.6, 3.2, 3.4] }, { plate: "hstair2" }],
    catchers: [[-3.2, -3.6, 1.45, 3.4, 6e-3], [1.45, 0.3, 3.2, 3.4, 6e-3]],
    build(k) {
      solids(k, [[-2.35, -1.5, 1.72, 3.75, 2.2], [2.35, -1.7, 1.78, 4, 0.9], [1, 2.45, 0.95, 2.05, 0.7, 80 * D], [0.9, -1.4, 0.5, 1.9, 0.3, 20 * D], [0.3, -1.6, 0.5, 1.9, 0.3, 12 * D], [0.75, -3.2, 0.5, 0.6, 0.8], [-2.8, 2.9, 0.5, 0.5, 0.5], [2.8, 2.9, 0.5, 0.5, 0.8]]);
      k.ambient("#74826f", "#2a2c28", 0.72);
      k.lamp(-0.2, 3.2, 1.2, "#dff4d8", 32, { shadow: true, spot: [-0.2, 0, 1], angle: 1.35, dist: 9 });
      k.lamp(-0.1, 4, -3.2, "#e6ffe2", 12, { dist: 7 });
      k.lamp(2.4, 0.2, -2.6, "#ff2418", 16, { dist: 6 });
      k.lamp(0.3, 0.3, 0.4, "#ffe0a0", 3, { dist: 4 });
    },
    doors: [{ id: "hs4", at: [0, -3.35], r: 0.8, style: "metal", key: "liftKey", lockMsg: ["\u533B\u9662\u7684\u7535\u68AF\u3002\u9762\u677F\u4E0A\u63D2\u7740\u4E00\u628A\u9501\uFF1A\u201C\u5458\u5DE5\u4E13\u7528\u201D\u3002", "\u6709\u4E1C\u897F\u5728\u8F7F\u53A2\u9876\u4E0A\u8D70\u6765\u8D70\u53BB\u3002"], useMsg: "\u628A\u62A4\u58EB\u957F\u7684\u94A5\u5319\u63D2\u8FDB\u9762\u677F\u3002\u7535\u68AF\u53F9\u4E86\u53E3\u6C14\uFF0C\u4EAE\u4E86\u3002", to: { room: "kids", pos: [-3.5, 0.6], yaw: H } }, { id: "hs1", at: [-1.38, 3], style: "metal", flag: "ward", lockMsg: "\u95E8\u7684\u53E6\u4E00\u8FB9\u7F20\u7740\u94C1\u94FE\u3002\u4ECE\u8FD9\u8FB9\u6253\u4E0D\u5F00\u3002", to: { room: "hospital", pos: [4.6, 1.5], yaw: -H } }, { id: "hs2", at: [-2.35, 0.65], r: 0.65, style: "stairs", to: { room: "ward", pos: [-6.1, 0.1], yaw: H } }, { id: "hs3", at: [2.35, 0.7], r: 0.65, style: "stairs", to: { room: "morgue", pos: [-3, 1.35], yaw: H } }],
    items: [{ id: "hs_ammo", item: "ammo9", n: 12, pos: [-0.5, 0, -2.9], at: [-0.5, -2.7] }, { id: "hs_green", item: "herbG", pos: [1.35, 0, 0.75], at: [1.3, 0.7] }],
    spots: [look("floors", -2.8, 2, 0.6, "\u697C\u5C42\u7D22\u5F15\uFF1A", "\u201C\u4E09\u697C\uFF1AC \u9694\u79BB\u75C5\u533A\u3001\u624B\u672F\u5BA4\u3002\u4E8C\u697C\uFF1A\u5DF2\u5C01\u95ED\u3002\u4E00\u697C\uFF1A\u6025\u8BCA\u3002\u5730\u4E0B\u4E00\u5C42\uFF1A\u505C\u5C38\u95F4\u3002\u201D"), look("quiet", -1.2, -0.2, 0.4, "\u5899\u4E0A\u7528\u8840\u5199\u7740\uFF1A\u201C\u5B89\u9759\u3002\u5979\u5728\u542C\u3002\u201D"), look("wheel", -1.7, 1, 0.35, "\u8F6E\u6905\u7FFB\u5728\u697C\u68AF\u534A\u8170\u4E0A\u3002", "\u6709\u4EBA\u63A8\u7740\u5B83\u4E0A\u697C\uFF0C\u4E0D\u662F\u4E0B\u697C\u3002"), look("medic", -0.7, 1.1, 0.45, "\u62A4\u58EB\u7684\u978B\u5E95\u78E8\u7834\u4E86\u3002\u5979\u6765\u6765\u56DE\u56DE\u8DD1\u4E86\u5F88\u591A\u8D9F\u3002"), look("bags", 0.6, -0.4, 0.4, "\u4E24\u53EA\u88F9\u5C38\u888B\u9760\u5728\u4E00\u8D77\u3002", "\u505C\u5C38\u95F4\u653E\u4E0D\u4E0B\u7684\uFF0C\u90FD\u505C\u5728\u8FD9\u91CC\u3002")],
    enemies: [{ id: "e1", kind: "nurse", pos: [-0.6, 0.4], yaw: 0 }]
  }
};

// ../../../../../home/user/machine_vision-test/game/web/src/story.js
var CUTS = {
  radio: ["\u201C\u2026\u2026\u8FD9\u91CC\u662F\u6E21\u8F6E\u5723\u827E\u5C14\u6469\u53F7\u2026\u2026\u8FD8\u6709\u4EBA\u5417\u2026\u2026\u201D", "\u4FA7\u95E8\u4E0A\u6709\u4EBA\u6572\u95E8\u3002", "\u4E09\u4E0B\u3002\u505C\u4E00\u4E0B\u3002\u4E24\u4E0B\u3002", "\u6CA1\u6709\u4EBA\u53BB\u5F00\u3002\u95E8\u677F\u6574\u4E2A\u9F13\u4E86\u8D77\u6765\u3002"],
  hunter: ["\u5B83\u8DEA\u5728\u5730\u4E0A\uFF0C\u4F24\u53E3\u5728\u81EA\u5DF1\u5408\u62E2\u3002", "\u5B83\u770B\u7740\u4F60\uFF0C\u50CF\u662F\u5728\u7B49\u4F60\u8BF4\u4EC0\u4E48\u3002", "\u7136\u540E\u5B83\u649E\u5F00\u4FA7\u95E8\uFF0C\u8D70\u4E86\u3002", "\u201C\u2026\u2026\u542C\u5230\u4E86\uFF01\u6211\u4EEC\u5728\u4E09\u53F7\u7801\u5934\uFF0C\u6700\u591A\u7B49\u5230\u5929\u4EAE\uFF01\u201D", "\u201C\u6D77\u8FB9\u8D70\u4E0D\u901A\uFF0C\u9AD8\u67B6\u6865\u584C\u4E86\uFF01\u5148\u4E0A\u5C71\uFF0C\u53BB\u5723\u827E\u683C\u5C3C\u4E1D\uFF01\u7EFF\u9053\u7684\u4EBA\u6709\u5361\uFF0C\u4ED6\u4EEC\u7684\u5347\u964D\u673A\u76F4\u901A\u7801\u5934\uFF01\u201D"],
  tram: ["\u96E8\u5C0F\u4E86\u4E00\u70B9\u3002", "\u5761\u9876\u90A3\u5EA7\u949F\u8FD8\u4EAE\u7740\uFF0C\u505C\u5728\u56DB\u70B9\u5341\u4E03\u5206\u3002"],
  bell: ["\u5341\u4E00\u4E0B\u3002\u6574\u5EA7\u697C\u90FD\u5728\u54CD\u3002", "\u5C0F\u6728\u95E8\u5F00\u4E86\u3002\u5B88\u706F\u4EBA\u6367\u7740\u4ED6\u7684\u706F\uFF0C\u8D70\u51FA\u6765\uFF0C\u505C\u4F4F\u3002", "\u949F\u58F0\u505C\u4E86\u4EE5\u540E\uFF0C\u697C\u4E0B\u6709\u9774\u5B50\u58F0\u3002", "\u5F88\u6574\u9F50\u3002\u50CF\u662F\u6765\u6362\u73ED\u7684\u3002"],
  rider: ["\u8E44\u58F0\u505C\u4E86\u3002", "\u7B2C\u516D\u95F4\u9A6C\u53A9\u7684\u95E8\uFF0C\u4ECE\u91CC\u9762\u88AB\u63A8\u5F00\u3002", "\u9A6C\u5148\u51FA\u6765\u3002\u7136\u540E\u662F\u9A6C\u80CC\u4E0A\u7684\u4EBA\u3002\u4E2D\u95F4\u6CA1\u6709\u7F1D\u3002"],
  rider_end: ["\u5B83\u5012\u4E86\u5F88\u4E45\u624D\u5012\u4E0B\u3002", "\u574E\u8D1D\u5C14\u7684\u624B\u8FD8\u63E1\u7740\u7F30\u7EF3\u3002\u7F30\u7EF3\u662F\u4ECE\u4ED6\u624B\u91CC\u957F\u51FA\u6765\u7684\u3002"],
  scale_one: ["\u79E4\u76D8\u6C89\u4E86\u4E00\u683C\u3002", "\u5899\u91CC\u7684\u94C1\u94FE\u8DDF\u7740\u8D70\u4E86\u4E00\u6BB5\u3002"],
  scale: ["\u53F3\u8FB9\u7684\u79E4\u76D8\u6162\u6162\u6C89\u5230\u4E86\u5E95\u3002", "\u5DE6\u8FB9\u7684\u94C5\u5757\u5347\u8D77\u6765\u3002\u94C1\u94FE\u4E00\u8282\u4E00\u8282\u5730\u7A7F\u8FC7\u5730\u9762\uFF0C\u7A7F\u8FC7\u5899\u3002", "\u697C\u68AF\u4E0A\uFF0C\u94DC\u95E8\u7684\u4E09\u9053\u6A2A\u95E9\u62AC\u4E86\u8D77\u6765\u3002", "\u524D\u53F0\u540E\u9762\uFF0C\u970D\u5C14\u8B66\u5B98\u628A\u8BDD\u7B52\u653E\u56DE\u4E86\u539F\u5904\u3002", "\u5979\u7AD9\u4E86\u8D77\u6765\u3002"],
  bronze: ["\u95E8\u7684\u53E6\u4E00\u8FB9\u6709\u4EBA\u6572\u95E8\u3002", "\u4E09\u4E0B\u3002\u505C\u4E00\u4E0B\u3002\u4E24\u4E0B\u3002", "\u4F60\u6CA1\u6709\u51FA\u58F0\u3002", "\u8FC7\u4E86\u4E00\u4F1A\u513F\uFF0C\u95E8\u5916\u4F20\u6765\u811A\u6B65\u58F0\u3002\u5149\u7740\u811A\uFF0C\u5F88\u91CD\uFF0C\u5F80\u5C71\u4E0A\u53BB\u4E86\u3002"],
  atrium: ["\u706F\u90FD\u4EAE\u7740\u3002", "\u5587\u53ED\u91CC\u6709\u4E2A\u5973\u4EBA\u5728\u54FC\u6B4C\u3002\u5E8A\u4E0A\u7684\u4EBA\u90FD\u7761\u7740\uFF0C\u547C\u5438\u548C\u5979\u4E00\u6837\u6162\u3002"],
  xylo: ["\u7B2C\u4E09\u53E5\u5F39\u5B8C\u4E86\u3002", "\u5E7F\u64AD\u91CC\u7684\u6B4C\u58F0\u505C\u4E86\u4E24\u79D2\u3002\u50CF\u662F\u6709\u4EBA\u62AC\u8D77\u5934\uFF0C\u5728\u542C\u3002", "\u7136\u540E\u5979\u63A5\u7740\u5F80\u4E0B\u5531\u3002\u5531\u7684\u662F\u7B2C\u56DB\u53E5\u3002", "\u7535\u68AF\u54CD\u4E86\u4E00\u58F0\uFF0C\u81EA\u5DF1\u4E0A\u6765\u4E86\u3002"],
  matron_end: ["\u6B4C\u58F0\u505C\u4E86\u3002\u8FD9\u4E00\u6B21\u6CA1\u6709\u518D\u54CD\u8D77\u6765\u3002", "\u6574\u680B\u697C\u7684\u5587\u53ED\u90FD\u5B89\u9759\u4E86\u3002", "\u5979\u7684\u624B\u91CC\u6525\u7740\u4E00\u5F20\u95E8\u7981\u5361\uFF0C\u548C\u4E00\u53EA\u7EB8\u8239\u3002", "\u697C\u4E0B\uFF0C\u6709\u5F88\u591A\u5F20\u5E8A\u5F00\u59CB\u54CD\u3002"],
  viaduct: ["\u5377\u5E18\u5728\u8EAB\u540E\u843D\u5230\u4E86\u5E95\u3002", "\u98CE\u662F\u54B8\u7684\u3002\u6865\u4E0B\u9762\uFF0C\u51E0\u767E\u76CF\u5C3E\u706F\u8FD8\u4EAE\u7740\u3002"],
  band: ["\u4E00\u5708\u7425\u73C0\u8272\u7684\u5149\uFF0C\u7ED5\u7740\u4F60\u7684\u624B\u8155\u6263\u4E0A\u3002", "\u201C\u6B22\u8FCE\u56DE\u6765\uFF0C\u9A6C\u6D1B\u5973\u58EB\u3002\u8FD0\u8F93\u7EC4\u3002\u201D", "\u201C\u4E0A\u6B21\u4EA4\u63A5\uFF1A\u5341\u6708\u516D\u65E5\uFF0C\u661F\u671F\u4E8C\u3002\u4ECA\u65E5\u8D27\u7269\uFF1A\u65E0\u3002\u201D", "\u201C\u5496\u5561\u5728\u63A5\u5F85\u5385\u3002\u201D"],
  irene_a: ["\u201C\u522B\u62AC\u5934\u627E\u3002\u6211\u5728\u4E0A\u9762\u90A3\u6392\u73BB\u7483\u540E\u9762\u3002\u201D", "\u201C\u95E8\u7981\u8BF4\uFF0C\u8FDB\u6765\u7684\u662F\u8FD0\u8F93\u7EC4\u7684\u4EBA\u3002\u59D3\u9A6C\u6D1B\u3002\u201D", "\u201C\u4ED6\u4EEC\u8BF4\u8FC7\uFF0C\u53F8\u673A\u59D3\u9A6C\u6D1B\u3002\u201D", "\u5979\u505C\u4E86\u5F88\u4E45\u3002", "\u201C\u5F80\u91CC\u8D70\u8981\u53D7\u8BD5\u8005\u7684\u624B\u73AF\u3002\u5728\u63A5\u5F85\u5385\uFF0C\u7B7E\u4E2A\u5B57\u5C31\u6709\u3002\u4ED6\u4EEC\u5C31\u662F\u8FD9\u4E48\u8BBE\u8BA1\u7684\u3002\u201D"],
  sign: ["\u4F60\u5199\u4E86\u81EA\u5DF1\u7684\u540D\u5B57\u3002\u8FD9\u4E00\u6B21\u6CA1\u6709\u7528\u7F29\u5199\u3002", "\u201C\u611F\u8C22\u60A8\u7684\u914D\u5408\uFF0C42 \u53F7\u3002\u201D", "\u624B\u73AF\u4E0A\u591A\u4E86\u4E00\u5708\u9752\u8272\u7684\u5149\u3002"],
  irene_b: ["\u5979\u9760\u7740\u73BB\u7483\u5750\u7740\uFF0C\u5DE6\u81C2\u7528\u76AE\u5E26\u624E\u5F97\u5F88\u7D27\u3002", "\u201C\u4F60\u5C31\u662F\u5F00\u8F66\u7684\u90A3\u4E2A\u4EBA\u3002\u201D", "\u4F60\u8BF4\uFF1A\u201C\u662F\u3002\u201D", "\u201C\u4E39\u5C3C\u5C14\u8BF4\uFF0C\u90A3\u5929\u665A\u4E0A\u8F66\u91CC\u653E\u7740\u6B4C\u3002\u4ED6\u6572\u95E8\uFF0C\u6B4C\u5C31\u53D8\u54CD\u4E86\u3002\u201D", "\u4F60\u8BF4\uFF1A\u201C\u6211\u542C\u89C1\u4E86\u3002\u201D", "\u201C\u6211\u77E5\u9053\u4F60\u542C\u89C1\u4E86\u3002\u201D", "\u5979\u6CA1\u6709\u518D\u8BF4\u8FD9\u4EF6\u4E8B\u3002"],
  login: ["\u201C\u767B\u5F55\u6210\u529F\u3002\u827E\u7433\xB7\u6C83\u65AF\uFF0C\u9879\u76EE\u8054\u7EDC\u5458\u3002\u6743\u9650\u4FDD\u7559\u81F3\uFF1A\u6B7B\u4EA1\u3002\u201D", "\u201C\u8FD8\u6765\u5F97\u53CA\u3002\u201D\u5979\u8BF4\u3002"],
  irene_c: ["\u5979\u7B7E\u5F97\u5F88\u6162\uFF0C\u6BCF\u4E00\u7B14\u90FD\u5199\u5B8C\u3002", "\u201C\u8FD8\u8981\u4E24\u6837\u4E1C\u897F\uFF1A\u4ED6\u539F\u6765\u7684\u8840\uFF0C\u548C\u5F53\u521D\u8FD0\u4ED6\u6765\u7684\u4EBA\u3002\u201D", "\u201C\u4F60\u90FD\u5E26\u6765\u4E86\u3002\u201D", "\u624B\u73AF\u53D8\u6210\u4E86\u7EA2\u8272\u3002", "\u201C\u6807\u672C\u5385\u7684\u95E8\u4F1A\u8BA4\u4F60\u4E86\u3002\u64A4\u9500\u4EE5\u540E\uFF0C\u4ED6\u4F1A\u56DE\u6765\u3002\u4ED6\u6BCF\u6B21\u542C\u89C1\u90A3\u6247\u95E8\u54CD\uFF0C\u90FD\u4F1A\u56DE\u6765\u3002\u201D", "\u201C\u4F60\u8D70\u4F60\u7684\u3002\u6211\u5728\u8FD9\u91CC\u770B\u7740\u3002\u201D"],
  revoke: ["\u201C\u4EB2\u5C5E\uFF1A\u5DF2\u786E\u8BA4\u3002\u201D", "\u201C\u6837\u672C\uFF1A\u5DF2\u786E\u8BA4\u3002\u201D", "\u201C\u8FD0\u8F93\uFF1A\u8BF7\u7B7E\u540D\u3002\u201D", "\u201C04 \u53F7\u9879\u76EE\u7EC8\u6B62\u3002\u7F16\u53F7 01 \u81F3 41\uFF0C\u540C\u610F\u4E66\u5931\u6548\u3002\u201D", "\u201C\u64A4\u79BB\u901A\u9053\u5DF2\u5F00\u653E\u3002\u201D", "\u56DB\u5341\u4E00\u76CF\u706F\uFF0C\u4E00\u76CF\u4E00\u76CF\u5730\u706D\u4E86\u3002"],
  test: ["\u95E8\u5728\u8EAB\u540E\u5173\u4E0A\u4E86\u3002", "\u5BF9\u9762\u7684\u5899\u4E0A\u6709\u4EBA\u6572\u95E8\u3002", "\u4E09\u4E0B\u3002\u505C\u4E00\u4E0B\u3002\u4E24\u4E0B\u3002", "\u73BB\u7483\u540E\u9762\uFF0C\u827E\u7433\u628A\u624B\u6309\u5728\u7A97\u4E0A\u3002\u5979\u6CA1\u6709\u6572\u3002"],
  test_half: ["\u706F\u5168\u706D\u4E86\u3002", "\u827E\u7433\u7684\u58F0\u97F3\uFF1A\u201C\u4ED6\u6015\u9ED1\u3002\u5C0F\u65F6\u5019\u5C31\u6015\u3002\u201D", "\u201C\u8DDF\u7740\u51B7\u7684\u5730\u65B9\u8D70\u3002\u51BB\u4F4F\u7684\u65F6\u5019\uFF0C\u4ED6\u4E0D\u75BC\u3002\u201D"],
  test_end: ["\u5B83\u5012\u5728\u6B63\u4E2D\u95F4\u3002\u4F24\u53E3\u8FD8\u5728\u52A8\uFF0C\u5F88\u6162\u3002", "\u201C\u6837\u672C\u5DF2\u65E0\u4E3B\u3002\u56DB\u5341\u4E94\u79D2\u540E\u6267\u884C\u5C01\u5B58\u6CE8\u6C34\u3002\u201D", "\u201C\u8DD1\u5427\uFF0C\u9A6C\u6D1B\u3002\u201D\u5979\u8BF4\uFF0C\u201C\u8FD9\u4E00\u6B21\uFF0C\u522B\u628A\u6B4C\u5F00\u5927\u3002\u201D"],
  lift: ["\u5BF9\u8BB2\u673A\u91CC\uFF0C\u5979\u5728\u6570\u6570\u3002", "\u201C\u4ED6\u5C0F\u65F6\u5019\u6015\u5750\u7535\u68AF\u3002\u6211\u4EEC\u6BCF\u6B21\u90FD\u6570\uFF0C\u6570\u5230\u9876\u5C31\u5230\u4E86\u3002\u201D", "\u201C\u4E00\uFF0C\u4E8C\uFF0C\u4E09\u2026\u2026\u201D", "\u6570\u5230\u4E8C\u5341\u4E00\uFF0C\u6C34\u58F0\u76D6\u8FC7\u4E86\u4E00\u5207\u3002", "\u7535\u68AF\u5230\u9876\u7684\u65F6\u5019\uFF0C\u4F60\u542C\u89C1\u6709\u4EBA\u5728\u4F60\u7684\u58F0\u97F3\u91CC\u6570\u5B8C\u4E86\u6700\u540E\u51E0\u4E2A\u6570\u3002"],
  pier: ["\u201C\u770B\u89C1\u4F60\u4E86\uFF01\u5FEB\u4E0A\u8239\uFF0C\u6211\u4EEC\u9A6C\u4E0A\u89E3\u7F06\uFF01\u201D", "\u811A\u4E0B\u7684\u7801\u5934\u9F13\u4E86\u8D77\u6765\u3002\u6728\u677F\u4E00\u5757\u4E00\u5757\u5730\u5F39\u5F00\u3002", "\u5B83\u4ECE\u6D77\u91CC\u722C\u4E0A\u6765\u3002\u5B83\u53C8\u957F\u5927\u4E86\u3002", "\u5B83\u5148\u770B\u4E86\u770B\u8239\uFF0C\u53C8\u770B\u4E86\u770B\u6D77\u3002"],
  serum: ["\u5B83\u7684\u4F24\u53E3\u4E0D\u518D\u5408\u62E2\u3002\u8840\u662F\u7EA2\u7684\uFF0C\u548C\u4EBA\u4E00\u6837\u3002"],
  knock: ["\u5B83\u8DEA\u5728\u680F\u6746\u8FB9\u4E0A\uFF0C\u62AC\u8D77\u90A3\u53EA\u8FD8\u50CF\u4EBA\u7684\u624B\u3002", "\u680F\u6746\u54CD\u4E86\u4E09\u4E0B\u3002\u505C\u4E00\u4E0B\u3002\u4E24\u4E0B\u3002"],
  end_a: ["\u4F60\u5728\u680F\u6746\u4E0A\u6572\u4E86\u4E24\u4E0B\u3002", "\u5B83\u628A\u624B\u653E\u4E0B\u4E86\u3002", "\u5B83\u5728\u7801\u5934\u8FB9\u4E0A\u5750\u4E86\u4E0B\u6765\uFF0C\u8138\u671D\u7740\u6D77\u3002\u5929\u6B63\u597D\u4EAE\u4E86\u3002", "\u7F06\u7EF3\u677E\u5F00\u7684\u65F6\u5019\uFF0C\u5B83\u6CA1\u6709\u52A8\u3002\u8239\u5F00\u51FA\u53BB\u5F88\u8FDC\uFF0C\u8FD8\u80FD\u770B\u89C1\u5B83\u5750\u5728\u90A3\u91CC\u3002"],
  end_b: ["\u4F60\u8DF3\u4E0A\u4E86\u8239\u3002\u6CA1\u6709\u56DE\u5934\u3002", "\u8EAB\u540E\uFF0C\u680F\u6746\u53C8\u54CD\u4E86\u4E09\u4E0B\u3002\u505C\u4E00\u4E0B\u3002\u4E24\u4E0B\u3002", "\u8239\u5F00\u51FA\u53BB\u5F88\u8FDC\uFF0C\u58F0\u97F3\u8FD8\u8DDF\u7740\u3002\u6C34\u91CC\u6709\u4EC0\u4E48\u4E1C\u897F\uFF0C\u4E00\u76F4\u6E38\u5230\u5929\u4EAE\u3002"]
};

// ../../../../../home/user/machine_vision-test/game/web/src/acts.js
var D2 = Math.PI / 180;
var dist = (p, x, z) => Math.hypot(p.x - x, p.z - z);
var proto = (e) => Object.getPrototypeOf(e);
var metal = (c, r = 0.45, m = 0.8, e) => new MeshStandardMaterial({ color: c, roughness: r, metalness: m, emissive: e ?? "#000" });
var mesh = (geo, mat, x = 0, y = 0, z = 0) => {
  const m = new Mesh(geo, mat);
  m.position.set(x, y, z);
  m.castShadow = true;
  return m;
};
var first = (g, f) => !g.flag(f) && (g.setFlag(f), true);
async function grant(g, id, n = 1) {
  await g.ui.pickup(id, n);
  if (g.fits(id, n)) return g.give(id, n);
  g.setFlag("got_" + id);
  g.put(g.s.box, id, n, 0, false);
  await g.ui.say(["\u8EAB\u4E0A\u653E\u4E0D\u4E0B\u4E86\u3002\u4F60\u628A\u5B83\u653E\u8FDB\u4E86\u9053\u5177\u7BB1\u91CC\u3002"]);
}
var knock = (g) => {
  for (const w of [0, 0.32, 0.64, 1.7, 2.02]) g.audio.knock(w);
};
var boss = (g) => g.enemies.find((e) => e.id === "boss" && !e.dead);
function hold(g, e, hit, keep) {
  e.held = true;
  e.update = (dt) => {
    if (e.dead) {
      release(e);
      return proto(e).update.call(e, dt);
    }
    keep?.(dt);
  };
  e.wake = () => {
  };
  e.hurt = hit;
}
function release(e) {
  delete e.update;
  delete e.wake;
  delete e.hurt;
  e.held = false;
}
var tint = (e, c, k) => e.rig.root.traverse((o) => {
  if (!o.isMesh || !o.material?.color) return;
  if (c) {
    o.userData.was ??= o.material;
    o.material = o.userData.was.clone();
    o.material.color.lerp(new Color(c), k);
    o.material.roughness = 0.35;
  } else if (o.userData.was) {
    o.material = o.userData.was;
    delete o.userData.was;
  }
});
var lie = (e) => {
  e.set("down");
  e.t = 1.2;
  for (let i = 0; i < 20; i++) {
    e.t = 1.2;
    e.pose(0.05);
  }
};
var WEIGHTS = [["weightFish", "w_fish"], ["weightLamp", "w_lamp"], ["weightAnchor", "w_anchor"]];
var PAN = [0.95, 1.12, 2.2];
var NET = { x: 0.2, z: -0.4, r: 1.7, up: 4.3, down: 0.55, dmg: 320, wait: 20 };
var SHUTTERS = [[-6.37, -2.64, -22.5], [6.37, -2.64, 22.5]];
var PILLARS = [[0, 1], [0, 1, 2], [1, 2, 3], [2, 3]];
var BEDS = [[4.75, 8.9], [1.25, 4.75], [-2.25, 1.25], [-6.3, -2.25]];
var SLEEPS = { g1: 0, g2: 1, g3: 2, g4: 2, g5: 3 };
var VENTS = [[-3.2, -3.2], [3.2, -3.2], [-3.2, 3.2], [3.2, 3.2]];
var ACTS = {
  tramhill: { hooks: { onEnter: async (g) => {
    if (first(g, "sawTram")) await g.ui.say(CUTS.tram);
  } } },
  police: {
    build(k, s) {
      this.pan = new Group();
      k.scene.add(this.pan);
      for (const [i, [, f]] of WEIGHTS.entries()) if (s?.flags?.[f] || s?.flags?.scale) this.addWeight(i);
    },
    hooks: {
      addWeight(i) {
        const c = metal("#8a6a34", 0.4, 0.9), m = i === 0 ? mesh(new SphereGeometry(0.1, 14, 10), c) : i === 1 ? mesh(new CylinderGeometry(0.06, 0.08, 0.2, 12), c) : mesh(new TorusGeometry(0.08, 0.025, 8, 18), c);
        if (!i) m.scale.set(1.5, 0.8, 0.6);
        m.position.set(PAN[0] + (i - 1) * 0.24, PAN[1] + 0.1, PAN[2]);
        this.pan.add(m);
      },
      calm: (g) => g.flag("bell") ? "inside" : "safe",
      onStep: async (g) => {
        if (g.lock || g.flag("sawBronze") || dist(g.player.pos, 0, -6.4) > 1.5) return;
        g.setFlag("sawBronze");
        g.lock++;
        try {
          knock(g);
          await g.wait(2.4);
          await g.ui.say(CUTS.bronze);
        } finally {
          g.lock--;
        }
      }
    },
    type: (g) => g.flag("bell") ? g.ui.say(["\u6253\u5B57\u673A\u7FFB\u5728\u5730\u4E0A\uFF0C\u8272\u5E26\u7F20\u6210\u4E00\u56E2\u3002", "\u697C\u4E0A\u8FD8\u6709\u522B\u7684\u623F\u95F4\u3002"]) : g.typewriter(),
    async keypad(g) {
      if (g.flag("shutter")) return g.ui.say(["\u7EFF\u706F\u4EAE\u7740\u3002\u5377\u5E18\u5DF2\u7ECF\u5347\u8D77\u6765\u4E86\u3002"]);
      await g.ui.say(this.t);
      const c = await g.ui.code("\u8F93\u5165\u56DB\u4F4D\u5BC6\u7801", 4);
      if (c == null) return;
      if (c !== "0417") {
        g.audio.play("deny");
        return g.ui.say(["\u7EA2\u706F\u95EA\u4E86\u4E24\u4E0B\u3002\u5BC6\u7801\u4E0D\u5BF9\u3002"]);
      }
      g.setFlag("shutter");
      g.audio.play("power");
      g.shake(0.3);
      await g.ui.say(["\u7EFF\u706F\u4EAE\u4E86\u3002", "\u5377\u5E18\u5C16\u53EB\u7740\u5F80\u4E0A\u5347\uFF0C\u5347\u5230\u4E00\u4EBA\u9AD8\u7684\u5730\u65B9\u505C\u4F4F\u4E86\u3002"]);
    },
    async scale(g) {
      if (g.flag("scale")) return g.ui.say(["\u4E24\u53EA\u79E4\u76D8\u4E00\u6837\u9AD8\u4E86\u3002"]);
      await g.ui.say(this.t);
      const on = () => WEIGHTS.map(([, f]) => g.flag(f)), have = () => WEIGHTS.map(([id]) => g.has(id));
      if (!have().some(Boolean)) return;
      while (!g.flag("scale")) {
        const i = await g.ui.scale(on(), have());
        if (i < 0) return;
        g.take(WEIGHTS[i][0]);
        g.setFlag(WEIGHTS[i][1]);
        g.world.def.addWeight(i);
        g.audio.play("slam");
        g.audio.play("chain");
        if (!on().every(Boolean)) {
          await g.ui.say(CUTS.scale_one);
          if (!have().some(Boolean)) return;
          continue;
        }
        g.shake(0.5);
        g.audio.play("power");
        g.setFlag("scale");
        await g.ui.say(CUTS.scale);
        g.spawn("b1");
        g.audio.play("groan");
      }
    }
  },
  clockroom: { async clock(g) {
    if (g.flag("bell")) return g.ui.say(["\u5B88\u706F\u4EBA\u7AD9\u5728\u5C0F\u6728\u95E8\u5916\u9762\uFF0C\u624B\u91CC\u7A7A\u4E86\u3002"]);
    await g.ui.say(this.t);
    if (!g.flag("wound")) {
      if (!g.has("clockKey")) return;
      if (await g.ui.choice("\u63D2\u8FDB\u4E0A\u5F26\u94A5\u5319\uFF0C\u4E0A\u5F26\uFF1F", ["\u4E0A\u5F26", "\u7B97\u4E86"]) !== 0) return;
      g.take("clockKey");
      g.setFlag("wound");
      g.audio.play("chain");
    }
    const h = await g.ui.clock();
    if (h == null) return;
    for (let i = 0; i < h; i++) g.audio.toll(i * 0.55);
    await g.wait(Math.min(6, h * 0.55));
    if (h !== 11) return g.ui.say([{ 8: "\u949F\u54CD\u4E86\u516B\u4E0B\u3002\u6253\u9C7C\u7684\u8F6C\u51FA\u6765\uFF0C\u624B\u91CC\u662F\u7A7A\u7684\uFF0C\u53C8\u8F6C\u4E86\u56DE\u53BB\u3002", 5: "\u949F\u54CD\u4E86\u4E94\u4E0B\u3002\u8D77\u951A\u7684\u8F6C\u51FA\u6765\uFF0C\u624B\u91CC\u662F\u7A7A\u7684\uFF0C\u53C8\u8F6C\u4E86\u56DE\u53BB\u3002" }[h] ?? "\u949F\u54CD\u4E86\u51E0\u4E0B\uFF0C\u53C8\u505C\u4E86\u3002\u6CA1\u6709\u4EBA\u5076\u51FA\u6765\u3002"]);
    g.setFlag("bell");
    g.shake(0.4);
    await g.ui.say(CUTS.bell);
    await grant(g, "weightLamp");
  } },
  pyard: {
    build(k, s) {
      this.caged = false;
      const net = this.net = new Group(), drum = metal("#39533f", 0.6, 0.5), brass = metal("#8a6a34", 0.4, 0.9), rope = metal("#5a4a34", 0.95, 0);
      for (const [x, z, y] of [[-0.35, -0.2, 0], [0.35, -0.15, 0], [0, 0.35, 0], [0.05, 0, 0.62]]) {
        const d = mesh(new CylinderGeometry(0.29, 0.29, 0.85, 14), drum, x, y, z);
        d.rotation.set(1.2, x * 3, 0.3);
        net.add(d);
      }
      for (let i = 0; i < 6; i++) {
        const r = mesh(new TorusGeometry(0.82, 0.018, 5, 26), rope, 0, 0.15, 0);
        r.rotation.y = i * Math.PI / 6;
        net.add(r);
      }
      const shank = mesh(new CylinderGeometry(0.035, 0.035, 0.5, 8), brass, 0, -0.72, 0.2), arm = mesh(new TorusGeometry(0.16, 0.035, 8, 16, Math.PI), brass, 0, -0.82, 0.2);
      arm.rotation.z = Math.PI;
      if (!s?.flags?.got_weightAnchor) net.add(shank, arm);
      this.shank = [shank, arm];
      const line = mesh(new CylinderGeometry(0.02, 0.02, 8, 6), rope, 0, 4.8, 0);
      net.add(line);
      this.want = this.netY = s?.flags?.rider ? NET.down : NET.up;
      net.position.set(NET.x, this.netY, NET.z);
      this.netV = 0;
      this.lantern = k.lamp(NET.x, NET.up - 1.1, NET.z, "#ffb050", 46, { dist: 13, shadow: true, spot: [NET.x, 0, NET.z], angle: 1.35 });
      this.glow = k.lamp(NET.x, NET.up - 1.2, NET.z, "#ffb050", 14, { dist: 10 });
      k.scene.add(net);
      if (s?.flags?.rider) this.cage(k.w);
    },
    tick(w, dt, t) {
      if (!this.net) return;
      const down = this.want < this.netY;
      if (down) {
        this.netV += 22 * dt;
        this.netY = Math.max(this.want, this.netY - this.netV * dt);
        if (this.netY === this.want && this.landed) {
          this.landed();
          this.landed = null;
        }
      } else {
        this.netV = 0;
        this.netY = Math.min(this.want, this.netY + dt * 0.22);
      }
      const s = this.netY > 1 ? 1 : 0.1;
      this.net.position.y = this.netY;
      this.net.rotation.set(Math.sin(t * 0.9) * 0.03 * s, 0, Math.sin(t * 1.3) * 0.05 * s);
      const k = this.dark ? 0 : 1;
      this.lantern.intensity = k * (40 + 6 * Math.sin(t * 7.3));
      this.glow.intensity = k * 12;
      w.gain(this.dark ? 0.5 : 1);
    },
    hooks: {
      cage(w) {
        if (!this.caged) w.kit.solid(NET.x, NET.z, 1.3, 1.3, 1.2);
        this.caged = true;
      },
      arrange(g) {
        this.dark = !!boss(g) && boss(g).hp < 600;
      },
      onStep: async (g) => {
        const P = g.player.pos, e = boss(g), R = g.world.def;
        if (e) {
          if (e.pos.x > 6.3 && e.pos.z < -0.3) {
            e.pos.z = -0.3;
          }
          if (!R.dark && e.hp < (e.spec.hp ?? e.def.hp) * 0.5) {
            R.dark = true;
            g.audio.play("burst");
            g.ui.hint("\u9A6C\u706F\u706D\u4E86");
          }
        }
        if (g.lock || g.flag("rider") || g.flag("riderUp") || P.z < -0.6 || P.y > 0.2) return;
        g.setFlag("riderUp");
        g.lock++;
        try {
          g.audio.play("slam");
          g.shake(0.6);
          await g.ui.say(CUTS.rider);
        } finally {
          g.lock--;
        }
        g.spawn("boss");
        g.audio.ambience("boss");
        g.audio.play("roar");
      },
      onKill: async (g, e) => {
        if (e.id !== "boss") return;
        const R = g.world.def;
        g.setFlag("rider");
        g.audio.ambience("inside");
        await g.wait(2.4);
        R.want = NET.down;
        R.landed = () => {
          g.audio.play("slam");
          g.shake(0.5);
          R.cage(g.world);
          g.world.buildNav();
        };
        g.lock++;
        try {
          await g.ui.say([...CUTS.rider_end, "\u7EDE\u76D8\u677E\u4E86\u3002\u8D27\u7F51\u81EA\u5DF1\u843D\u5230\u5730\u4E0A\u3002"]);
        } finally {
          g.lock--;
        }
      }
    },
    async lever(g) {
      if (g.flag("rider")) return g.ui.say(["\u7EDE\u76D8\u677E\u4E86\u3002\u8D27\u7F51\u505C\u5728\u5730\u4E0A\uFF0C\u4E0D\u4F1A\u518D\u5347\u8D77\u6765\u3002"]);
      if (!g.flag("riderUp")) return g.ui.say(this.t);
      if (g.volt > 0) {
        g.audio.play("deny");
        return g.ui.hint("\u7EDE\u76D8\u8FD8\u5728\u5F80\u56DE\u5377");
      }
      const R = g.world.def;
      g.volt = NET.wait;
      g.audio.play("chain");
      R.want = NET.down;
      R.landed = () => {
        g.audio.play("slam");
        g.shake(0.8);
        g.setTimer(0.8, () => {
          if (!g.flag("rider")) R.want = NET.up;
        });
        const e = boss(g), P = g.player;
        if (e && dist(e.pos, NET.x, NET.z) < NET.r) {
          const d = dist(e.pos, NET.x, NET.z) || 1;
          e.hurt(NET.dmg, { zone: "body", dir: { x: (e.pos.x - NET.x) / d, z: (e.pos.z - NET.z) / d }, weapon: "blast", poise: 400, dist: d });
        }
        if (dist(P.pos, NET.x, NET.z) < 1.1) P.damage(34);
      };
    },
    async anchor(g) {
      if (g.flag("got_weightAnchor")) return g.ui.say(["\u7A7A\u4E86\u7684\u8D27\u7F51\u3002"]);
      await g.ui.say(this.t);
      await grant(g, "weightAnchor");
      g.world.def.shank.forEach((m) => m.removeFromParent());
    }
  },
  chapel: { hooks: { onStep: (g) => {
    if (g.flag("busWoke") || g.player.pos.x < 6.6) return;
    g.setFlag("busWoke");
    g.audio.play("scream");
    g.spawn("e4");
  } } },
  atrium: {
    hooks: { calm: (g) => g.flag("matron") ? "inside" : "lullaby", onEnter: async (g) => {
      if (first(g, "sawAtrium")) await g.ui.say(CUTS.atrium);
    } },
    type: (g) => g.flag("matron") ? g.ui.say(["\u5E8A\u5728\u54CD\u3002\u6CA1\u6709\u65F6\u95F4\u5750\u4E0B\u6765\u5199\u5B57\u4E86\u3002"]) : g.typewriter()
  },
  kids: {
    hooks: { calm: (g) => g.flag("matron") ? "inside" : "lullaby" },
    async xylo(g) {
      if (g.flag("xylo")) return g.ui.say(["\u7434\u5E95\u7684\u5939\u5C42\u5F00\u7740\u3002\u91CC\u9762\u7A7A\u4E86\u3002"]);
      await g.ui.say(this.t);
      const v = await g.ui.xylo();
      if (v == null) return;
      if (v !== "BGYR") {
        g.audio.play("deny");
        return g.ui.say(["\u7434\u58F0\u505C\u4E86\u3002\u4EC0\u4E48\u4E5F\u6CA1\u6709\u53D1\u751F\u3002"]);
      }
      g.setFlag("xylo");
      await g.wait(1);
      await g.ui.say(CUTS.xylo.slice(0, 3));
      g.audio.play("unlock");
      await grant(g, "theatreKey");
      await g.ui.say(CUTS.xylo.slice(3));
      g.audio.play("groan");
      g.spawn("e1");
      g.spawn("e2");
    }
  },
  viaduct: { hooks: { onEnter: async (g) => {
    if (first(g, "sawViaduct")) {
      g.audio.play("slam");
      await g.ui.say(CUTS.viaduct);
    }
  }, onTake: (g, o) => {
    if (o.id === "vi_key") {
      g.audio.play("scream");
      g.spawn("e4");
    }
  } } },
  intake: { async gate(g) {
    if (g.flag("band")) return g.ui.say(["\u201C\u8FD0\u8F93\u7EC4\u3002\u8BF7\u901A\u884C\u3002\u201D"]);
    await g.ui.say(this.t);
    g.audio.play("power");
    g.setFlag("band");
    await g.ui.say(CUTS.band);
  } },
  shaft: {
    build(k, s) {
      this.shutters = [];
      if (s?.flags?.ring) return;
      const m = metal("#b8bcb6", 0.5, 0.4), strip = metal("#101412", 0.4, 0.1, "#ff9a30");
      for (const [x, z, a] of SHUTTERS) {
        const g = new Group(), p = mesh(new BoxGeometry(3.05, 2.6, 0.16), m, 0, 1.3, 0);
        p.receiveShadow = true;
        g.add(p);
        for (const y of [0.5, 1.1, 1.7, 2.3]) g.add(mesh(new BoxGeometry(3, 0.03, 0.19), metal("#5c625e", 0.6, 0.5), 0, y, 0));
        g.add(mesh(new BoxGeometry(2.2, 0.05, 0.2), strip, 0, 1.4, 0));
        g.position.set(x, 0, z);
        g.rotation.y = a * D2;
        k.scene.add(g);
        const n = k.w.cols.length;
        k.solid(x, z, 3.1, 0.2, 3, a * D2);
        this.shutters.push({ g, col: k.w.cols[n], y: 0 });
      }
    },
    tick(w, dt) {
      for (const q of this.shutters ?? []) if (q.open && q.y < 2.62) {
        q.y += dt * 1.1;
        q.g.position.y = q.y;
      }
      w.gain(w.g?.s.evac > 0 ? 0.8 : 1);
    },
    hooks: {
      split: { flag: "ring", side: (x, z) => z < -2.64 ? "N" : "S" },
      onStep: async (g) => {
        if (g.lock || g.flag("irene") || g.s.evac || dist(g.player.pos, 2.6, 6.9) > 2.1) return;
        g.setFlag("irene");
        g.lock++;
        try {
          g.audio.play("radio");
          await g.ui.say(CUTS.irene_a);
        } finally {
          g.lock--;
        }
      }
    },
    async ring(g) {
      if (g.flag("ring")) return g.ui.say(["\u9694\u65AD\u5347\u8D77\u6765\u4E86\u3002\u73AF\u5ECA\u8FDE\u6210\u4E86\u4E00\u5708\u3002"]);
      await g.ui.say(this.t);
      if (await g.ui.choice("\u62C9\u4E0B\u5F00\u5173\uFF1F", ["\u62C9\u4E0B", "\u7B97\u4E86"]) !== 0) return;
      g.setFlag("ring");
      const w = g.world;
      g.audio.play("chain");
      g.audio.play("power");
      await g.cine("shaft5", 2.5, () => {
        for (const q of w.def.shutters) {
          q.open = true;
          w.cols.splice(w.cols.indexOf(q.col), 1);
        }
        w.buildNav();
      });
    },
    async intercom(g) {
      if (first(g, "irene")) {
        g.audio.play("radio");
        return g.ui.say(CUTS.irene_a);
      }
      return g.ui.say([...this.t.slice(0, 1), "\u6CA1\u6709\u4EBA\u8BF4\u8BDD\uFF0C\u53EA\u6709\u547C\u5438\u58F0\u3002"]);
    }
  },
  lounge: { async sign(g) {
    if (g.flag("subject")) return g.ui.say(["\u7B2C 42 \u53F7\u3002\u58A8\u6C34\u5DF2\u7ECF\u5E72\u4E86\u3002"]);
    await g.ui.say(this.t);
    await g.readFile("consent");
    g.addFile("consent");
    if (await g.ui.choice("\u5728\u201C\u672C\u4EBA\u7B7E\u540D\u201D\u4E00\u680F\u7B7E\u5B57\uFF1F", ["\u7B7E\u5B57", "\u4E0D\u7B7E"]) !== 0) return;
    g.audio.play("type");
    g.setFlag("subject");
    await g.ui.say(CUTS.sign);
  } },
  cold: {
    hooks: {
      /** Frost holds them until the wing is warm; one blow and they are in pieces. */
      arrange(g) {
        if (g.flag("thaw")) {
          g.setFlag("warm");
          return;
        }
        for (const e of g.enemies) if (!e.dead && !e.awake) {
          tint(e, "#cfe6ff", 0.62);
          e.mode = "idle";
          hold(g, e, (n, h) => {
            release(e);
            tint(e);
            e.hp = 1;
            g.audio.play("ice");
            g.fx.blood(e.pos.clone().setY(e.pos.y + 1), h.dir, 26, "#c8dcea");
            proto(e).hurt.call(e, 99, { ...h, zone: "body" });
          });
        }
      },
      wakeAll(g) {
        if (g.flag("warm")) return;
        g.setFlag("warm");
        g.audio.play("ice");
        for (const e of g.enemies) if (e.held) {
          release(e);
          tint(e);
          e.wake();
        }
      },
      onStep: (g) => {
        if (g.flag("thaw") && !g.flag("warm") && g.t > (g.thawAt ?? 0)) g.world.def.wakeAll(g);
      }
    },
    async dial(g) {
      if (g.flag("thaw")) return g.ui.say(["\u6307\u9488\u505C\u5728\u96F6\u4E0A\u3002\u5730\u4E0A\u7684\u51B0\u5F00\u59CB\u5316\u4E86\u3002"]);
      await g.ui.say(this.t);
      const v = await g.ui.dial();
      if (!v) return;
      g.setFlag("thaw");
      g.audio.play("power");
      g.thawAt = g.t + 20;
      if (v === 2) {
        g.world.def.wakeAll(g);
        return g.ui.say(["\u51FA\u98CE\u53E3\u5439\u51FA\u70ED\u6C14\u3002", "\u8D70\u5ECA\u91CC\uFF0C\u51B0\u4E00\u5757\u4E00\u5757\u5730\u6389\u5728\u5730\u4E0A\u3002"]);
      }
      return g.ui.say(["\u98CE\u505C\u4E86\u3002\u95E8\u7F1D\u91CC\u7684\u51B0\u5F00\u59CB\u6EF4\u6C34\u3002", "\u8D70\u5ECA\u91CC\uFF0C\u6709\u4EBA\u7684\u776B\u6BDB\u52A8\u4E86\u4E00\u4E0B\u3002"]);
    }
  },
  grow: {
    build(k) {
      this.suns = BEDS.map(([a, b]) => k.lamp(0, 3.4, (a + b) / 2, "#d8b0ff", 0, { dist: 9 }));
    },
    tick(w, dt) {
      const s = w.g?.s.grow ?? [0, 1, 0, 0];
      this.lit ??= [...s];
      this.lit = this.lit.map((v, i) => v + Math.max(-dt * 3, Math.min(dt * 3, s[i] - v)));
      this.suns.forEach((l, i) => l.intensity = 34 * this.lit[i]);
      w.beds(BEDS, this.lit);
    },
    hooks: {
      /** The donors sleep while the lamps above them burn. */
      arrange(g) {
        this.lit = null;
        for (const e of g.enemies) if (!e.dead && !(e.awake && !(g.s.grow ?? [0, 1, 0, 0])[SLEEPS[e.id]])) this.sleep(g, e);
      },
      sleep(g, e) {
        e.awake = false;
        lie(e);
        const i = SLEEPS[e.id], up = () => {
          release(e);
          e.set("down");
          e.t = 2.4;
          e.awake = true;
          g.audio.play("groan");
        };
        hold(g, e, (n, h) => {
          release(e);
          e.awake = true;
          e.set("down");
          proto(e).hurt.call(e, n, h);
        }, () => {
          if (!(g.s.grow ?? [0, 1, 0, 0])[i] && dist(g.player.pos, e.pos.x, e.pos.z) < 3) up();
        });
      }
    },
    ...Object.fromEntries(["swA", "swB", "swC", "swD"].map((id, i) => [id, async (g) => {
      if (g.flag("lights")) return g.ui.say(["\u56DB\u4E2A\u533A\u90FD\u4EAE\u7740\u3002\u4ED6\u4EEC\u7761\u5F97\u5F88\u6C89\u3002"]);
      const s = g.s.grow ??= [0, 1, 0, 0];
      if (!await g.ui.lamps(i, s, PILLARS[i])) return;
      for (const j of PILLARS[i]) s[j] ^= 1;
      g.audio.play("power");
      for (const e of g.enemies) if (!e.dead && !e.held && s[SLEEPS[e.id]]) g.world.def.sleep(g, e);
      if (s.every(Boolean)) {
        g.setFlag("lights");
        g.audio.play("unlock");
        await g.ui.say(["\u56DB\u4E2A\u533A\u90FD\u4EAE\u4E86\u3002", "\u5317\u8FB9\u5E73\u53F0\u4E0A\uFF0C\u95E8\u9501\u54CD\u4E86\u4E00\u58F0\u3002"]);
      }
    }]))
  },
  control: {
    async console(g) {
      if (g.flag("warden")) return g.ui.say(["\u201C04 \u53F7\u9879\u76EE\uFF1A\u8BF7\u5728\u6807\u672C\u5385\u7EC8\u7AEF\u5B8C\u6210\u4E09\u65B9\u786E\u8BA4\u3002\u201D"]);
      if (!g.flag("login")) {
        await g.ui.say(this.t);
        const c = await g.ui.code("\u201C\u8BF7\u8F93\u5165\u6388\u6743\u5BC6\u7801\u201D", 4);
        if (c == null) return;
        if (c !== "1004") {
          g.audio.play("deny");
          return g.ui.say(["\u201C\u5BC6\u7801\u9519\u8BEF\u3002\u6700\u8FD1\u4E00\u6B21\u4FEE\u6539\uFF1A\u827E\u7433\xB7\u6C83\u65AF\u3002\u201D"]);
        }
        g.setFlag("login");
        g.audio.play("power");
        if (first(g, "irene2")) await ACTS.control.meet(g);
        await g.ui.say(CUTS.login);
      }
      if (g.has("form")) return ACTS.control.pass(g);
      return g.ui.say(["\u201C\u64A4\u9500\u64CD\u4F5C\uFF1A\u9700\u8981\u7EB8\u8D28\u7533\u8BF7\u3002\u201D"]);
    },
    meet: (g) => g.cine("control2", 0, () => g.ui.say(CUTS.irene_b)),
    pass: async (g) => {
      await g.cine("control2", 0, () => g.ui.say(CUTS.irene_c.slice(0, 3)));
      g.take("form");
      await grant(g, "signedForm");
      g.setFlag("warden");
      g.audio.play("power");
      await g.ui.say(CUTS.irene_c.slice(3));
    },
    async slot(g) {
      if (g.flag("warden")) return g.ui.say(["\u5979\u95ED\u7740\u773C\u775B\uFF0C\u624B\u653E\u5728\u8BDD\u7B52\u4E0A\u3002", "\u201C\u4F60\u8D70\u4F60\u7684\u3002\u201D"]);
      if (first(g, "irene2")) return ACTS.control.meet(g);
      if (g.flag("login") && g.has("form")) return ACTS.control.pass(g);
      return g.ui.say([...this.t, g.flag("login") ? "\u5979\u5728\u7B49\u90A3\u5F20\u7533\u8BF7\u3002" : "\u5979\u671D\u4E3B\u63A7\u53F0\u62AC\u4E86\u62AC\u4E0B\u5DF4\u3002"]);
    }
  },
  lab: {
    hooks: { calm: (g) => g.s.evac > 0 ? "boss" : "inside" },
    tick(w) {
      w.gain(w.g?.s.evac > 0 ? 0.8 : 1);
    },
    async revoke(g) {
      if (g.flag("revoked")) return g.ui.say(["\u5C4F\u5E55\u662F\u9ED1\u7684\u3002", "\u56DB\u5341\u4E00\u76CF\u706F\u90FD\u706D\u4E86\u3002"]);
      await g.ui.say(this.t);
      const miss = [!g.has("signedForm") && "\u4EB2\u5C5E", !g.has("vial") && "\u6837\u672C"].filter(Boolean);
      if (miss.length) {
        g.audio.play("deny");
        return g.ui.say([`\u201C${miss.join("\u3001")}\uFF1A\u672A\u786E\u8BA4\u3002\u201D`]);
      }
      await g.ui.say(CUTS.revoke.slice(0, 3));
      if (await g.ui.choice("\u5728\u201C\u8FD0\u8F93\u201D\u4E00\u680F\u7B7E\u540D\uFF1F", ["\u7B7E\u4E0B\u5168\u540D", "\u7B97\u4E86"]) !== 0) return;
      g.take("signedForm");
      g.take("vial");
      g.setFlag("revoked");
      g.audio.play("type");
      await g.ui.say(CUTS.revoke.slice(3));
      g.audio.play("unlock");
      knock(g);
    }
  },
  testroom: {
    build(k) {
      this.pipes = VENTS.map(([x, z]) => k.lamp(x, 0.5, z, "#58b8ff", 5, { dist: 5 }));
      this.jet = null;
      this.dark = false;
    },
    tick(w, dt, t) {
      const j = this.jet;
      if (j && (j.t -= dt) < 0) this.jet = null;
      this.pipes.forEach((l, i) => l.intensity = j?.i === i ? 40 + 20 * Math.random() : this.dark ? 14 : 5);
      w.gain(this.dark ? 0.32 : 1);
      if (!w.g) return;
      if (j && (this.puff = (this.puff ?? 0) - dt) < 0) {
        this.puff = 0.03;
        const a = Math.random() * 6.28, r = Math.random() * 1.1;
        w.g.fx.sprite(new Vector3(VENTS[j.i][0] + Math.cos(a) * r, 0.1, VENTS[j.i][1] + Math.sin(a) * r), { c: "#d8eeff", s: 0.5, life: 0.9, a: 0.5, grow: 1.8, v: new Vector3(0, 3.4, 0) });
      }
    },
    hooks: {
      sealed: (g) => g.flag("testUp") && !g.flag("evac") ? ["\u95E8\u9501\u7740\u3002\u95E8\u5708\u4E00\u76F4\u5728\u95EA\u3002"] : null,
      onStep: async (g) => {
        const R = g.world.def, e = boss(g), P = g.player.pos;
        if (e) {
          e.regen = e.held ? 0 : 14;
          const j = R.jet;
          if (j && !e.held && dist(e.pos, ...VENTS[j.i]) < 1.5) {
            const until = g.t + 4;
            tint(e, "#bfe0ff", 0.5);
            g.audio.play("ice");
            hold(g, e, (n, h) => proto(e).hurt.call(e, n * 2, { ...h, poise: 0 }), () => {
              e.calm = 0;
              if (g.t > until) {
                release(e);
                tint(e);
                e.set("chase");
              }
            });
          }
          if (!R.dark && e.hp < 550) {
            R.dark = true;
            g.world.pin = "testroom3";
            g.world.updateCamera(P, true);
            g.audio.play("power");
            g.lock++;
            try {
              await g.ui.say(CUTS.test_half);
            } finally {
              g.lock--;
            }
          }
        }
        if (g.lock || g.flag("testUp") || P.z > 2.6) return;
        g.setFlag("testUp");
        g.lock++;
        try {
          g.audio.play("labshut");
          knock(g);
          await g.wait(2.2);
          await g.ui.say(CUTS.test);
        } finally {
          g.lock--;
        }
        g.spawn("boss");
        g.audio.ambience("boss");
        g.audio.play("roar");
        g.shake(0.6);
      },
      onKill: async (g, e) => {
        if (e.id !== "boss") return;
        tint(e);
        const R = g.world.def;
        R.dark = false;
        g.world.pin = null;
        g.lock++;
        try {
          await g.wait(2.2);
          await g.ui.say(CUTS.test_end);
        } finally {
          g.lock--;
        }
        for (const f of ["evac", "spec", "ring", "door_la2"]) g.setFlag(f);
        g.s.evac = 45;
        g.audio.play("alarm");
      }
    },
    ...Object.fromEntries([["btnN", 0, -6.3], ["btnE", 6.3, 0], ["btnW", -6.3, 0]].map(([id, x, z]) => [id, async function(g) {
      if (g.volt > 0) {
        g.audio.play("deny");
        return g.ui.hint("\u51B7\u5374\u5242\u8FD8\u6CA1\u6709\u5145\u6EE1");
      }
      const e = boss(g);
      if (!e) return g.ui.say(this.t ?? ["\u7D27\u6025\u51B7\u5374\u6309\u94AE\u3002\u73BB\u7483\u7F69\u53EF\u4EE5\u6309\u788E\u3002"]);
      const near = VENTS.map((v, i2) => [Math.hypot(v[0] - x, v[1] - z), i2]).sort((a, b) => a[0] - b[0]).slice(0, 2).map((q) => q[1]), i = near.sort((a, b) => dist(e.pos, ...VENTS[a]) - dist(e.pos, ...VENTS[b]))[0];
      g.volt = 25;
      g.world.def.jet = { i, t: 2 };
      g.audio.play("gas");
    }]))
  },
  /** The last pier: hooks only, the room itself is in rooms_deep.js. */
  pier: {
    onEnter: async (g) => {
      g.s.evac = 0;
      if (g.flag("evac") && first(g, "sawLift")) {
        g.audio.play("radio");
        await g.ui.say(CUTS.lift);
      }
    },
    onStep: async (g) => {
      if (g.flag("final") || g.player.pos.x < -4.6) return;
      g.setFlag("final");
      g.lock++;
      try {
        g.audio.play("radio");
        await g.ui.say(CUTS.pier.slice(0, 1));
        g.audio.play("roar");
        g.audio.play("slam");
        g.shake(1);
        await g.ui.say(CUTS.pier.slice(1));
      } finally {
        g.lock--;
      }
      g.spawn("boss");
      g.audio.ambience("boss");
      const e = g.enemies.find((q) => q.id === "boss");
      if (g.has("serum") && await g.ui.choice("\u628A\u8840\u6E05\u88C5\u8FDB\u5DE6\u8F6E\uFF0C\u6253\u8FDB\u5B83\u7684\u8EAB\u4F53\uFF1F", ["\u6253\u8FDB\u53BB", "\u7B97\u4E86"]) === 0) {
        g.take("serum");
        g.setFlag("dosed");
        e.hp *= 0.62;
        e.regen = 0;
        e.set("stagger");
        g.audio.shot("magnum");
        g.audio.play("roar");
        await g.ui.say(CUTS.serum);
      }
    },
    onKill: async (g, e) => {
      if (e.id !== "boss") return;
      for (const q of g.enemies) if (!q.dead) q.kill({ dir: { x: 0, z: 1 } });
      g.audio.ambience("street");
      g.lock++;
      let go = false;
      try {
        await g.wait(2.6);
        knock(g);
        await g.ui.say(CUTS.knock);
        if (g.s.files.includes("vossPass")) {
          if (await g.ui.choice("\u680F\u6746\u8FD8\u5728\u8F7B\u8F7B\u5730\u9707\u3002", ["\u6572\u4E24\u4E0B", "\u4E0A\u8239"]) === 0) {
            g.audio.knock(0);
            g.audio.knock(0.32);
            g.setFlag("answered");
            await g.wait(0.8);
            await g.ui.say(CUTS.end_a.slice(0, 2));
          } else go = true;
        }
        g.setFlag("free");
      } finally {
        g.lock--;
      }
      if (go) return g.ending();
    }
  }
};

// ../../../../../home/user/machine_vision-test/game/web/src/rooms_deep.js
var ROW = ["A \u6392\uFF08\u4E0A\u5C42\uFF09", "B \u6392\uFF08\u4E2D\u5C42\uFF09", "C \u6392\uFF08\u4E0B\u5C42\uFF09"];
var DEEP = {
  ward: {
    name: "C \u9694\u79BB\u75C5\u533A",
    calm: (g) => g.flag("matron") ? "inside" : "lullaby",
    area: 2,
    amb: "inside",
    surface: "stone",
    map: [9.4, 2, 3.8, 1.6],
    bounds: [-6.8, -3.4, 6.8, 3.4],
    cams: [{ plate: "ward1", zone: [-6.8, -3.4, 0.7, 3.4] }, { plate: "ward2", zone: [-0.6, -3.4, 6.8, 3.4] }, { plate: "ward3" }],
    catchers: [[-6.8, -3.4, 6.8, 3.4, 6e-3]],
    build(k) {
      const bed = (x, z) => k.solid(x, z, 0.98, 2.05, 0.7);
      for (const x of [-5.4, -3.3, -1.5, 3, 4.9]) bed(x, -2.2);
      bed(-4.6, 2.25);
      bed(-2.3, 2.25);
      solids(k, [[1, 2.05, 1.95, 0.75, 1], [4.2, 2.3, 2.95, 0.9, 1.1], [2.4, 2.55, 0.6, 0.6, 0.8], [5.6, -0.1, 0.75, 0.75, 0.9], [1.9, -0.6, 0.8, 0.6, 0.5], [1.75, -1.35, 1.2, 0.3, 0.25, -20 * D], [6.25, -2.95, 0.6, 0.4, 1.3]]);
      k.ambient("#76867a", "#2a2e2a", 0.72);
      tube(k, -4.8, 0.3, 2.7, 20);
      tube(k, 1.4, 0.3, 2.7, 24);
      tube(k, 4.6, 0.3, 2.7, 13, { flicker: true });
      k.lamp(2.2, 2.4, -3, "#ff2418", 8, { dist: 6 });
      k.lamp(4.2, 1.5, 1.5, "#60ffc0", 4, { dist: 4 });
      k.lamp(-1.6, 2.4, 0.4, "#b8d0c8", 5, { dist: 6 });
      k.lamp(-6.2, 2.4, 2.4, "#88a8ff", 8, { dist: 7 });
    },
    doors: [{ id: "wa1", at: [-6.55, 0], style: "metal", to: { room: "hstair", pos: [-1, 1.4], yaw: 0.6 } }, { id: "wa2", at: [6.55, 1.2], style: "metal", to: { room: "pharm", pos: [-2.4, 1.3], yaw: H } }, { id: "wa3", at: [0.8, -3.15], r: 0.8, style: "metal", key: "theatreKey", lockMsg: "\u624B\u672F\u5BA4\u3002\u95E8\u9501\u7740\u3002\u91CC\u9762\u6709\u4EBA\u5728\u54FC\u6447\u7BEE\u66F2\u3002", useMsg: "\u7528\u624B\u672F\u5BA4\u7684\u94A5\u5319\u6253\u5F00\u4E86\u95E8\u9501\u3002", to: { room: "theatre", pos: [0, 3.9], yaw: PI } }],
    items: [{ id: "wa_key", item: "recordsKey", pos: [3.5, 1.085, 2.1], at: [3.5, 1.55], ry: 0.3, scale: 1.5 }, { id: "wa_red", item: "herbR", pos: [-6.4, 0, -3], at: [-6.2, -2.4] }, { id: "wa_shell", item: "shells", n: 8, pos: [-3.3, 0.49, -1.6], at: [-3.3, -0.9] }, { id: "wa_ribbon", item: "ribbon", n: 1, pos: [5.3, 1.08, 2.3], at: [5.3, 1.6], scale: 1.6 }],
    spots: [look("tape", 4.5, 1.55, 0.4, "\u5F55\u97F3\u673A\u91CC\u7684\u5E26\u5B50\u8FD8\u5728\u8F6C\u3002\u4E00\u4E2A\u5973\u4EBA\u5728\u54FC\u6447\u7BEE\u66F2\u3002", "\u7B2C\u4E09\u53E5\u542C\u7740\u8033\u719F\uFF0C\u50CF\u662F\u628A\u7B2C\u4E00\u53E5\u5012\u8FC7\u6765\u5531\u3002"), look("mon", 4, 1.6, 0.35, "\u76D1\u62A4\u4EEA\u4E0A\u8FD8\u6709\u5FC3\u8DF3\u3002", "\u53EF\u662F\u5BFC\u7EBF\u53E6\u4E00\u5934\uFF0C\u4EC0\u4E48\u4E5F\u6CA1\u6709\u8FDE\u3002"), look("bed1", -5.4, -0.95, 0.5, "\u75C5\u4EBA\u7684\u624B\u8155\u7ED1\u5728\u5E8A\u680F\u4E0A\u3002\u5E8A\u5934\u5361\u5199\u7740\uFF1A\u201C\u5DF2\u8F6C\u9662\u201D\u3002", "\u8F6C\u9662\u65E5\u671F\u662F\u4E0B\u4E2A\u661F\u671F\u4E8C\u3002"), look("wall", -3.2, 0.6, 0.5, "\u5899\u4E0A\u523B\u7740\u8BA1\u6570\u7684\u9053\u5B50\u3002\u6BCF\u4E94\u9053\u4E00\u7EC4\uFF0C\u4E00\u5171\u56DB\u5341\u4E00\u7EC4\u3002"), look("bed3", 3, -0.95, 0.5, "\u5979\u8737\u5728\u5E8A\u4E0A\uFF0C\u8138\u671D\u7740\u5899\u3002", "\u540E\u9888\u4E0A\u6709\u4E00\u6392\u6574\u9F50\u7684\u9488\u5B54\u3002"), look("hazmat", -2.3, 1, 0.5, "\u7A7F\u9632\u62A4\u670D\u7684\u4EBA\u8EBA\u5728\u75C5\u5E8A\u4E0A\uFF0C\u4E5F\u7CFB\u7740\u675F\u7F1A\u5E26\u3002", "\u4ED6\u4EEC\u8FDE\u81EA\u5DF1\u4EBA\u4E5F\u7559\u4E0B\u4E86\u3002"), look("quiet", -0.4, -2.7, 0.5, "\u95E8\u8FB9\u5199\u7740\uFF1A\u201C\u5B89\u9759\u3002\u5979\u5728\u542C\u3002\u201D", "\u624B\u672F\u5BA4\u7684\u95E8\u7F1D\u91CC\u900F\u51FA\u5149\u6765\u3002"), look("sit", 2.4, 1.9, 0.4, "\u503C\u73ED\u62A4\u58EB\u628A\u6240\u6709\u7684\u95E8\u5361\u90FD\u526A\u788E\u4E86\uFF0C\u9664\u4E86\u4E00\u5F20\u3002", "\u90A3\u4E00\u5F20\u5728\u62A4\u58EB\u957F\u624B\u91CC\u3002"), look("cart", 1.6, 0.1, 0.4, "\u9547\u9759\u5242\u7684\u7A7A\u74F6\u6EDA\u4E86\u4E00\u5730\u3002\u5242\u91CF\u591F\u653E\u5012\u4E00\u5339\u9A6C\u3002"), look("nurse", -5.35, 1.2, 0.4, "\u767D\u5927\u8902\u7684\u53E3\u888B\u91CC\u6709\u4E00\u53CC\u513F\u7AE5\u624B\u5957\u3002")],
    enemies: [{ id: "e1", kind: "patient", pos: [-0.5, 0.7], yaw: -H }, { id: "e2", kind: "nurse", pos: [3.4, 0.5], yaw: -H }, { id: "e3", kind: "crawler", pos: [-3.9, 0.4], yaw: H }]
  },
  pharm: {
    name: "\u914D\u836F\u5BA4",
    safe: true,
    area: 2,
    amb: "inside",
    surface: "stone",
    map: [13.4, 2.1, 1.7, 1.4],
    bounds: [-3.1, -2.6, 3.1, 2.6],
    cams: [{ plate: "pharm1", zone: [-3.1, -2.6, 3.1, 2.6] }, { plate: "pharm2" }],
    catchers: [[-3.1, -2.6, 3.1, 2.6, 6e-3]],
    build(k) {
      k.trunk(-2.55, -0.55, Math.PI / 2 - 0.08);
      solids(k, [[0.1, -0.35, 2.7, 1, 1], [-1, -2.42, 4, 0.4, 2.3], [2.92, -0.8, 0.4, 3.5, 2.3], [2.8, 1.85, 0.7, 1, 1.9], [2.15, 1.95, 0.7, 0.9, 0.9], [-1.75, 2.2, 0.6, 0.6, 0.8], [0.95, 2.2, 0.6, 0.6, 0.6], [1.4, 1.95, 0.4, 0.4, 0.4], [-2.8, 2.3, 0.35, 0.35, 1.3]]);
      k.ambient("#80907f", "#2e302a", 0.75);
      tube(k, -0.4, -0.2, 2.7, 26);
      tube(k, 1.6, 1.9, 2.7, 10);
      k.lamp(0.5, 1.3, -0.7, "#60ffc8", 4, { dist: 4 });
      k.lamp(-2.4, 2.4, 2, "#88a8ff", 8, { dist: 6 });
      k.lamp(2.4, 1.6, 1.8, "#c8e4ff", 5, { dist: 4 });
    },
    doors: [{ id: "ph1", at: [-2.85, 1.4], style: "metal", to: { room: "ward", pos: [6, 1.2], yaw: -H } }],
    items: [{ id: "ph_note", file: "formula", pos: [-0.35, 0.94, -0.05], at: [-0.35, 0.45], ry: -0.3 }, { id: "ph_spray", item: "spray", pos: [1.6, 0, 0.92], at: [1.6, 0.9] }, { id: "ph_blue", item: "herbB", pos: [-2.8, 0, -1.8], at: [-2.6, -1.6] }],
    spots: [
      type([-1.95, -0.25], 0.5),
      chest([-1.95, -0.95], 0.5),
      { id: "mix", at: [0.45, 0.4], r: 0.7, run: async (g) => {
        if (g.flag("serum")) return g.ui.say(["\u4E09\u53EA\u91CF\u74F6\u90FD\u7A7A\u4E86\u3002"]);
        await g.ui.say(["\u4E09\u53EA\u91CF\u74F6\uFF1A\u516B\u4EFD\u3001\u4E94\u4EFD\u3001\u4E24\u4EFD\u3002", "\u53EA\u6709\u516B\u4EFD\u7684\u74F6\u5B50\u91CC\u88C5\u7740\u539F\u6DB2\u3002\u74F6\u8EAB\u4E0A\u6CA1\u6709\u522B\u7684\u523B\u5EA6\u3002"]);
        if (await g.ui.choice("\u52A8\u624B\u914D\u836F\uFF1F", ["\u52A8\u624B", "\u7B97\u4E86"]) !== 0) return;
        if (!await g.ui.flasks([8, 5, 2], [8, 0, 0], (v) => v[1] === 1)) return;
        g.audio.play("power");
        await g.ui.say(["\u628A\u5269\u4E0B\u7684\u4E00\u4EFD\u5012\u8FDB\u79BB\u5FC3\u673A\u3002", "\u673A\u5668\u55E1\u55E1\u5730\u8F6C\u4E86\u4E00\u5206\u949F\uFF0C\u5410\u51FA\u4E00\u652F\u4E73\u767D\u8272\u7684\u9488\u5242\u3002"]);
        if (!await g.ui.pickup("serum", 1) || !await g.give("serum", 1)) return;
        g.setFlag("serum");
      } },
      look("shelf", -1.2, -1.6, 0.6, "\u67B6\u5B50\u4E0A\u7684\u836F\u4ECE\u4E0B\u5F80\u4E0A\u88AB\u642C\u7A7A\u4E86\u3002", "\u591F\u5F97\u7740\u7684\u90FD\u62FF\u8D70\u4E86\u3002\u6700\u4E0A\u9762\u4E00\u6392\u662F\u7EF4\u751F\u7D20\uFF0C\u6CA1\u6709\u4EBA\u8981\u3002"),
      look("fridge", 1.9, 0.83, 0.5, "\u51B7\u85CF\u67DC\u8FD8\u5728\u8FD0\u8F6C\u3002\u91CC\u9762\u53EA\u5269\u4E00\u6392\u7A7A\u8BD5\u7BA1\u67B6\u3002", "\u6807\u7B7E\uFF1A\u201C04 \u2014\u2014 \u6BCF\u5468\u4E8C\u8865\u5145\u201D\u3002"),
      look("doc", -1.6, 1.6, 0.5, "\u836F\u5242\u5E08\u9760\u5728\u5899\u8FB9\u3002\u5DE6\u81C2\u4E0A\u662F\u81EA\u5DF1\u624E\u7684\u9488\u5B54\uFF0C\u4ECE\u624B\u8155\u4E00\u76F4\u6392\u5230\u80A9\u8180\u3002", "\u4ED6\u5728\u81EA\u5DF1\u8EAB\u4E0A\u8BD5\u836F\u3002\u6700\u540E\u4E00\u9488\u65C1\u8FB9\u5199\u7740\uFF1A\u201C\u6709\u6548\uFF1F\u201D"),
      look("forgive", 0.6, 1.8, 0.5, "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u539F\u8C05\u6211\u4EEC\u201D\u3002", "\u5B57\u8FF9\u5F88\u5DE5\u6574\uFF0C\u50CF\u5F00\u5904\u65B9\u4E00\u6837\u3002"),
      look("scope", 1.5, 0.5, 0.35, "\u663E\u5FAE\u955C\u4E0B\u7684\u4E1C\u897F\u8FD8\u5728\u52A8\u3002", "\u2026\u2026\u6B63\u5728\u5F80\u5149\u7684\u65B9\u5411\u52A8\u3002")
    ],
    enemies: []
  },
  morgue: {
    name: "\u505C\u5C38\u95F4",
    area: 2,
    amb: "inside",
    surface: "stone",
    map: [-2.6, 4.4, 2.4, 1.6],
    bounds: [-3.8, -3.1, 3.8, 3.1],
    cams: [{ plate: "morgue1", zone: [-3.8, -3.1, 3.8, 3.1] }, { plate: "morgue2" }],
    catchers: [[-3.8, -3.1, 3.8, 3.1, 6e-3]],
    build(k) {
      solids(k, [[-1.3, 0.1, 0.9, 2.12, 0.95, 4 * D], [1.5, 0.1, 0.9, 2.12, 0.95, -3 * D], [1.43, -2.25, 0.78, 1.85, 0.35], [-1.39, -2.85, 0.78, 0.6, 1.2], [0.35, -1.2, 0.3, 0.3, 1.6], [3.35, -0.75, 0.6, 0.8, 0.8], [3.35, -1.9, 0.7, 1.35, 0.75], [-2.45, 2.5, 1.95, 0.95, 0.4], [-0.4, 2.7, 1.9, 0.5, 0.3], [1.7, 2.75, 1.9, 0.5, 0.3], [3.4, 2.4, 0.6, 0.6, 0.8]]);
      k.ambient("#7c8a80", "#262a28", 0.74);
      tube(k, -1.3, 0.1, 2.7, 26);
      tube(k, 1.5, 0.1, 2.7, 14);
      k.lamp(-3.5, 2.4, 1.5, "#ffd890", 8, { dist: 5 });
      k.lamp(3.2, 2.5, 2.6, "#88a8ff", 8, { dist: 6 });
      k.lamp(0.6, 0.6, -2, "#b0d8ff", 4, { dist: 4 });
    },
    doors: [{ id: "mo1", at: [-3.55, 1.5], style: "stairs", to: { room: "hstair", pos: [1.2, 1.2], yaw: -H } }, { id: "mo2", at: [3.5, 0.8], style: "metal", flag: "never", lockMsg: ["\u94C1\u95E8\u710A\u6B7B\u4E86\u3002", "\u710A\u7F1D\u8FD8\u662F\u65B0\u7684\u3002"] }],
    items: [{ id: "mo_note", file: "autopsy", pos: [3.3, 0.7, -2.1], at: [2.7, -2], ry: 0.3 }, { id: "mo_44", item: "ammo44", n: 6, pos: [3.3, 0.7, -1.55], at: [2.7, -1.5] }, { id: "mo_green", item: "herbG", pos: [-3.45, 0, -0.6], at: [-3.2, -0.6] }],
    spots: [
      { id: "drawer", at: [-0.2, -2.3], r: 0.85, run: async (g) => {
        await g.ui.say(["\u4E09\u6392\u516D\u5217\u7684\u51B7\u67DC\u3002\u6807\u7B7E\u4ECE A1 \u6392\u5230 C6\uFF0C\u5927\u591A\u6570\u90FD\u5199\u7740\u201C\u65E0\u540D\u6C0F\u201D\u3002"]);
        if (!g.flag("crank")) {
          if (!g.has("crank")) return g.ui.say(["\u67DC\u95E8\u6CA1\u6709\u628A\u624B\uFF0C\u53EA\u6709\u4E00\u6392\u516D\u89D2\u5F62\u7684\u5B54\u3002", "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u6447\u628A\u5DF2\u6536\u56DE\u75C5\u6848\u5BA4\u3002\u62C9\u624B\u90FD\u62C6\u4E86\uFF0C\u514D\u5F97\u5B83\u4EEC\u81EA\u5DF1\u51FA\u6765\u3002\u201D"]);
          g.take("crank");
          g.setFlag("crank");
          g.audio.play("unlock");
          await g.ui.say(["\u6447\u628A\u63D2\u8FDB\u53BB\uFF0C\u6B63\u597D\u3002"]);
        }
        if (await g.ui.choice("\u62C9\u5F00\u4E00\u4E2A\u51B7\u67DC\uFF1F", ["\u62C9\u5F00", "\u7B97\u4E86"]) !== 0) return;
        const r = await g.ui.choice("\u54EA\u4E00\u6392\uFF1F", [...ROW, "\u7B97\u4E86"]);
        if (r > 2) return;
        const c = await g.ui.choice(`${"ABC"[r]} \u6392\uFF0C\u7B2C\u51E0\u683C\uFF1F`, ["1", "2", "3", "4", "5", "6", "\u7B97\u4E86"]);
        if (c > 5) return;
        const id = "ABC"[r] + (c + 1);
        g.audio.play("door");
        if (["B2", "C5", "A6"].includes(id)) return g.ui.say([`${id} \u672C\u6765\u5C31\u662F\u5F00\u7740\u7684\u3002\u91CC\u9762\u7A7A\u4E86\u3002`, "\u67DC\u95E8\u5185\u4FA7\u5168\u662F\u6293\u75D5\u3002"]);
        if (id === "B4") {
          if (g.flag("drawer")) return g.ui.say(["\u5979\u5B89\u9759\u5730\u8EBA\u7740\u3002\u4F60\u628A\u67DC\u95E8\u63A8\u4E86\u56DE\u53BB\u3002"]);
          await g.ui.say(["\u4E00\u4F4D\u5E74\u957F\u7684\u62A4\u58EB\u3002\u6807\u7B7E\u4E0A\u5199\u7740\uFF1A\u201C\u62A4\u58EB\u957F M\xB7\u970D\u5C14\u7279 \u968F\u8EAB\u7269\u54C1\u201D\u3002", "\u767D\u5E03\u4E0B\u9762\u6CA1\u6709\u4EBA\u3002\u53EA\u6709\u4E00\u5957\u53E0\u597D\u7684\u5236\u670D\uFF0C\u548C\u53E3\u888B\u91CC\u4E00\u628A\u6302\u7740\u5976\u5634\u7684\u94A5\u5319\u3002"]);
          if (!await g.ui.pickup("liftKey", 1) || !await g.give("liftKey", 1)) return;
          g.setFlag("drawer");
          g.audio.play("slam");
          await g.ui.say(["\u8EAB\u540E\u7684\u88F9\u5C38\u888B\u52A8\u4E86\u4E00\u4E0B\u3002"]);
          g.audio.play("groan");
          g.spawn("b1");
          return;
        }
        if (!g.flag("d_" + id) && !g.flag("morgueWoke")) {
          g.setFlag("morgueWoke");
          await g.ui.say([`${id}\u3002\u767D\u5E03\u4E0B\u9762\u7684\u811A\u8DBE\u52A8\u4E86\u4E00\u4E0B\u3002`]);
          g.audio.play("scream");
          g.spawn("b2");
          return;
        }
        g.setFlag("d_" + id);
        return g.ui.say([[`${id}\u3002\u7A7A\u7684\u3002\u6807\u7B7E\u4E0A\u5199\u7740\uFF1A\u201C\u5DF2\u8F6C\u9662\u201D\u3002`, `${id}\u3002\u4E00\u4E2A\u5F88\u7626\u7684\u7537\u4EBA\u3002\u80F8\u53E3\u7F1D\u7740\u4E00\u6392\u9ED1\u7EBF\u3002`, `${id}\u3002\u767D\u5E03\u4E0B\u9762\u662F\u53E6\u5916\u51E0\u4E2A\u4EBA\u7684\u4E00\u90E8\u5206\u3002\u4F60\u628A\u5B83\u63A8\u4E86\u56DE\u53BB\u3002`][(r * 6 + c) % 3]]);
      } },
      look("slab", -1.3, 1.5, 0.5, "\u53F0\u4E0A\u7684\u4EBA\u76D6\u7740\u767D\u5E03\u3002\u767D\u5E03\u8D34\u7740\u8138\u7684\u5730\u65B9\uFF0C\u6B63\u5728\u4E00\u8D77\u4E00\u4F0F\u3002", "\u2026\u2026\u6CA1\u6709\u3002\u770B\u9519\u4E86\u3002"),
      look("slab2", 1.5, 1.5, 0.5, "\u8FD9\u4E00\u5F20\u53F0\u5B50\u662F\u7A7A\u7684\u3002\u8840\u4E00\u76F4\u62D6\u5230\u95E8\u53E3\u3002"),
      look("drawerC5", 1.9, -1.2, 0.5, "C5 \u62C9\u5F97\u5F88\u957F\u3002\u4E0A\u9762\u7684\u4EBA\u4FA7\u8EBA\u7740\uFF0C\u50CF\u5728\u7761\u89C9\u3002"),
      look("wall", -1, 2.1, 0.4, "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u4ED6\u4EEC\u4E0D\u7761\u89C9\u201D\u3002"),
      look("drain", 0.1, 0.9, 0.35, "\u6392\u6C34\u53E3\u5835\u4F4F\u4E86\u3002\u5835\u4F4F\u5B83\u7684\u662F\u5934\u53D1\u3002")
    ],
    enemies: [{ id: "e1", kind: "patient", pos: [0.2, 1.8], yaw: PI }, { id: "b1", kind: "shambler", pos: [1.7, 1.9], yaw: PI, hidden: true }, { id: "b2", kind: "runner", pos: [-0.1, -1.9], yaw: 0, hidden: true }]
  },
  theatre: {
    name: "\u624B\u672F\u5BA4",
    area: 2,
    amb: "inside",
    surface: "stone",
    map: [9.9, 0, 2.8, 1.8],
    bounds: [-5.6, -4.6, 5.6, 4.6],
    cams: [{ plate: "theatre1", zone: [-5.6, -4.6, 0.5, 4.6] }, { plate: "theatre2", zone: [-0.5, -4.6, 5.6, 4.6] }],
    catchers: [[-5.6, -4.6, 5.6, 4.6, 6e-3]],
    build(k) {
      solids(k, [[0, -0.6, 0.85, 2, 0.95, 12 * D], [-4.95, -1.2, 0.62, 1.9, 0.95], [4.98, -0.9, 0.62, 1.9, 0.95], [-1.5, -2.6, 0.7, 0.6, 0.9], [2, 1.9, 0.9, 0.7, 0.5], [3.9, -3.9, 1, 0.7, 1], [1.4, -2.45, 0.5, 0.5, 1.3], [5.2, 0.9, 0.6, 0.6, 0.8]]);
      k.ambient("#7e9088", "#2c302e", 0.8);
      k.lamp(0, 2.65, -0.6, "#eafff0", 60, { shadow: true, spot: [0, 0, -0.5], angle: 1.35, dist: 13 });
      k.lamp(0, 3.9, 2.6, "#cfe8ee", 22, { dist: 11 });
      k.lamp(-3.8, 3.8, 2.4, "#dff4d8", 12, { dist: 8 });
      k.lamp(3.8, 3.8, 2.4, "#dff4d8", 14, { dist: 8 });
      k.lamp(0, 3.6, -4.2, "#ffc07a", 8, { dist: 7 });
      k.lamp(1.7, 2.6, 4.3, "#ff2418", 7, { dist: 6 });
    },
    props: [{ id: "ox1", kind: "oxygen", pos: [-4.85, 2.9] }, { id: "ox2", kind: "oxygen", pos: [4.8, 3] }, { id: "ox3", kind: "oxygen", pos: [4.6, -2.9] }, { id: "ox4", kind: "oxygen", pos: [-4.5, -3.6] }],
    doors: [{ id: "th1", at: [0, 4.35], r: 0.8, style: "metal", flag: "matron", lockMsg: "\u95E8\u628A\u624B\u8F6C\u4E0D\u52A8\u3002\u6709\u4EBA\u4ECE\u5916\u9762\u9501\u4E0A\u4E86\u5B83\u3002", to: { room: "ward", pos: [0.8, -2.4], yaw: 0 } }],
    items: [{ id: "th_shell", item: "shells", n: 6, pos: [-1.5, 0.8, -2.6], at: [-1.6, -2] }, { id: "th_ammo", item: "ammo9", n: 15, pos: [3.8, 0, 2.9], at: [3.7, 2.8] }, { id: "th_spray", item: "spray", pos: [-4.7, 0.92, -0.7], at: [-4.2, -0.7] }, { id: "th_note", file: "matron", pos: [1.9, 0.01, -1.4], at: [1.9, -1.4], ry: 0.5 }],
    spots: [
      { id: "table", at: [0, 0.75], r: 0.7, run: async (g) => {
        if (g.flag("matron")) return g.ui.say(["\u624B\u672F\u706F\u8FD8\u4EAE\u7740\u3002\u53F0\u5B50\u4E0A\u7A7A\u4E86\u3002"]);
        if (g.flag("matronUp")) return g.ui.say(["\u73B0\u5728\u4E0D\u662F\u770B\u8FD9\u4E2A\u7684\u65F6\u5019\u3002"]);
        await g.ui.say(["\u624B\u672F\u53F0\u4E0A\u6709\u4E00\u4E2A\u8941\u8913\u3002", "\u91CC\u9762\u88F9\u7740\u4E00\u53EA\u6D0B\u5A03\u5A03\uFF0C\u8138\u4E0A\u7F20\u6EE1\u4E86\u7EB1\u5E03\u3002", "\u4F60\u78B0\u5230\u5B83\u7684\u65F6\u5019\uFF0C\u6B4C\u58F0\u505C\u4E86\u3002"]);
        g.setFlag("matronUp");
        g.audio.play("scream");
        g.shake(0.6);
        g.spawn("boss");
        g.audio.ambience("boss");
        await g.ui.say(["\u5979\u6CA1\u6709\u773C\u775B\u3002", "\u5979\u5728\u542C\u3002"]);
      } },
      look("gallery", 2.6, -3.7, 0.7, "\u770B\u53F0\u7684\u73BB\u7483\u540E\u9762\u5750\u6EE1\u4E86\u4EBA\u3002", "\u5B66\u751F\u3001\u533B\u751F\u3001\u7A7F\u897F\u88C5\u7684\u4EBA\u3002\u6CA1\u6709\u4E00\u4E2A\u4EBA\u52A8\u3002"),
      look("sink", -4.2, -1.6, 0.5, "\u6D17\u624B\u6C60\u91CC\u6CE1\u7740\u4E00\u6392\u624B\u672F\u5668\u68B0\uFF0C\u6446\u5F97\u4E00\u4E1D\u4E0D\u82DF\u3002"),
      look("monitor", 1.2, -1.9, 0.4, "\u76D1\u62A4\u4EEA\u4E0A\u4E00\u6761\u76F4\u7EBF\u3002", "\u9694\u5F88\u4E45\uFF0C\u624D\u8DF3\u4E00\u4E0B\u3002"),
      look("exitw", -3.4, 3.9, 0.6, "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u653E\u6211\u51FA\u53BB\u201D\u3002", "\u662F\u5B69\u5B50\u7684\u9AD8\u5EA6\u3002")
    ],
    enemies: [{ id: "boss", kind: "matron", pos: [-3.6, -3.4], yaw: 0.7, hidden: true }],
    calm: (g) => g.flag("matron") ? "inside" : "lullaby",
    onEnter: async (g) => {
      if (!g.flag("matron") && !g.flag("matronUp")) {
        g.audio.play("unlock");
        await g.ui.say(["\u95E8\u5728\u8EAB\u540E\u81EA\u5DF1\u9501\u4E0A\u4E86\u3002", "\u624B\u672F\u706F\u4E0B\u9762\u6709\u4EBA\u5728\u54FC\u6B4C\u3002"]);
      }
    },
    onKill: async (g, e) => {
      if (e.id !== "boss") return;
      g.audio.ambience("inside");
      await g.wait(2.2);
      g.setFlag("matron");
      g.audio.play("unlock");
      await g.ui.say(CUTS.matron_end);
      await g.ui.pickup("staffCard", 1);
      if (!await g.give("staffCard", 1)) {
        g.s.box.push({ id: "staffCard", n: 1 });
        await g.ui.say(["\u8EAB\u4E0A\u653E\u4E0D\u4E0B\u4E86\u3002\u4F60\u628A\u5361\u653E\u8FDB\u4E86\u9053\u5177\u7BB1\u91CC\u3002"]);
      }
      await g.ui.say(["\u7EFF\u9053\u5236\u836F\uFF0CB4\u3002", "\u95E8\u9501\u5F39\u5F00\u4E86\u3002"]);
    }
  },
  tunnel: {
    name: "\u68C0\u4FEE\u96A7\u9053",
    area: 3,
    amb: "inside",
    surface: "wet",
    map: [6.8, 6.1, 4.4, 0.9],
    bounds: [-8.5, -1.7, 5.9, 1.5],
    cams: [{ plate: "tunnel1", zone: [-8.5, -1.7, 7.4, 1.5] }, { plate: "tunnel2" }],
    catchers: [[-8.5, -1.7, 7.4, 1.5, 6e-3]],
    build(k) {
      k.trunk(3.35, 1.14, Math.PI + 0.06);
      solids(k, [[-3, 0, 2, 1.05, 0.6], [-6.8, -1.2, 0.8, 0.7, 0.7], [4.75, 1.15, 0.8, 0.6, 0.6], [5.6, -1.25, 0.62, 0.62, 0.9], [1, -1.4, 0.5, 0.6, 0.8], [-5.8, 1.15, 0.5, 0.6, 0.8], [1.8, -1.25, 0.5, 0.35, 0.3], [-7.4, 1.25, 0.6, 0.4, 2], [-5, 0.9, 0.6, 0.5, 0.25]]);
      k.ambient("#687068", "#2a241a", 0.72);
      for (const x of [-7, -3, 1, 5]) k.lamp(x, 2.3, -0.5, "#ffc070", 13, { shadow: x === 1 || x === -3, spot: [x, 0, -0.2], angle: 1.35, dist: 8 });
      for (const x of [-7, -3, 1, 5]) k.lamp(x, 2.2, -0.3, "#ffc070", 4, { dist: 6 });
      k.lamp(-3.8, 0.7, 0.25, "#ff9a48", 5, { dist: 4, flicker: true });
    },
    doors: [{ id: "tu1", at: [-8.2, 0], style: "metal", to: { room: "train", pos: [4.4, -0.7], yaw: 0 } }, { id: "tu2", at: [4.2, -1.45], style: "metal", to: { room: "sewer", pos: [7.2, 3.4], yaw: -H } }, { id: "tu3", at: [-1, 1.25], style: "metal", key: "pumpKey", lockMsg: "\u6CF5\u623F\u3002\u95E8\u9501\u7740\uFF0C\u9501\u5B54\u91CC\u585E\u7740\u4E00\u56E2\u6E7F\u68C9\u82B1\u3002", to: { room: "pump", pos: [-2.3, -1.95], yaw: 0 } }],
    items: [{ id: "tu_note", file: "tunneler", pos: [0.4, 0.012, 0.7], at: [0.4, 0.6], ry: 0.8 }, { id: "tu_ammo", item: "ammo9", n: 12, pos: [-6.7, 0, 0.9], at: [-6.7, 0.7] }, { id: "tu_shell", item: "shells", n: 6, pos: [3.1, 0, 1.15], at: [3.1, 0.9] }],
    spots: [type([3.65, 0.55], 0.45), chest([3, 0.55], 0.45), look("trolley", -3, -0.85, 0.55, "\u68C0\u4FEE\u5E73\u8F66\u4E0A\u8EBA\u7740\u4E00\u4E2A\u4EBA\uFF0C\u76D6\u7740\u81EA\u5DF1\u7684\u5916\u5957\u3002", "\u6709\u4EBA\u63A8\u7740\u4ED6\u8D70\u4E86\u5F88\u8FDC\u3002\u63A8\u8F66\u7684\u4EBA\u4E0D\u89C1\u4E86\u3002"), look("sit1", 1, -0.85, 0.4, "\u7EF4\u4FEE\u5DE5\u7684\u5934\u706F\u8FD8\u4EAE\u7740\uFF0C\u7167\u7740\u5BF9\u9762\u7684\u5899\u3002", "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u5B83\u5728\u6C34\u91CC\u3002\u201D"), look("sit2", -5.8, 0.6, 0.4, "\u9632\u62A4\u670D\u91CC\u9762\u704C\u6EE1\u4E86\u6C34\u3002"), look("volt", -1.9, -1.35, 0.5, "\u914D\u7535\u7BB1\u3002\u6807\u7740\u201C\u6C89\u6DC0\u6C60 \u4E3B\u56DE\u8DEF\u201D\u3002", "\u91CC\u9762\u53EA\u6709\u4E00\u5F20\u5B57\u6761\uFF1A\u201C\u5F00\u5173\u5728\u4E0B\u9762\u3002\u5148\u628A\u5B83\u5F15\u5230\u6C34\u91CC\u3002\u201D"), look("tick", -0.8, 0.65, 0.35, "\u5929\u82B1\u677F\u4E0A\u6709\u4E2A\u901A\u98CE\u53E3\u3002", "\u6708\u5149\u7167\u8FDB\u6765\uFF0C\u521A\u597D\u7167\u51FA\u5730\u4E0A\u7684\u4E00\u53EA\u624B\u5370\u3002\u671D\u7740\u8FD9\u8FB9\u3002"), look("rat", 0.2, 1.2, 0.3, "\u8001\u9F20\u6CA1\u6709\u8DD1\u3002\u5B83\u5728\u76EF\u7740\u6C34\u6C9F\u770B\u3002")],
    enemies: [{ id: "e1", kind: "worker", pos: [-0.8, 0], yaw: -H }, { id: "e2", kind: "crawler", pos: [3, 0.2], yaw: -H }]
  },
  basin: {
    name: "\u6C89\u6DC0\u6C60",
    area: 3,
    amb: "inside",
    surface: "wet",
    map: [11.5, 3.1, 3.7, 2],
    bounds: [-8.6, -5.6, 8.6, 5.6],
    cams: [{ plate: "basin1", zone: [-8.6, -5.6, 0.7, 5.6] }, { plate: "basin2", zone: [-0.7, -5.6, 8.6, 5.6] }],
    catchers: [[-8.6, 2, 8.6, 5.6, 6e-3], [-8.6, -5.6, 8.6, -2.4, 6e-3], [-8.6, -2.4, -4.8, 2, 6e-3], [4.8, -2.4, 8.6, 2, 6e-3]],
    build(k) {
      k.solid(0, -0.2, 9.75, 4.55, 0.3);
      for (const x of [-5.6, 0, 5.6]) {
        k.solid(x, 5.35, 0.66, 0.5, 4);
        if (x) k.solid(x, -5.35, 0.66, 0.5, 4);
      }
      solids(k, [[0, -5.35, 3.3, 0.55, 2.2], [-3.3, 2.2, 2.9, 0.12, 0.9], [3.65, -2.6, 2.2, 0.12, 0.9], [-5, -1.4, 0.12, 2, 0.9], [-7.5, 4.85, 1.3, 0.9, 0.9], [6.9, 4.8, 0.62, 0.62, 0.9], [7.6, -4.7, 0.62, 0.62, 0.9], [5.6, 4.4, 0.95, 0.65, 0.6], [-3, 4.9, 0.5, 0.4, 0.3], [-7.9, -4.8, 0.9, 0.8, 0.7], [8.1, 4.9, 0.4, 0.4, 0.8], [-4.6, -4.4, 0.8, 0.8, 0.4], [7.95, 3.4, 0.6, 0.5, 0.8]]);
      k.ambient("#5e7068", "#262a1c", 0.78);
      for (const [x, z, i] of [[-6, -5.2, 18], [4.6, -5.2, 17], [-3.2, 5.2, 16], [-8.2, 1, 12], [8.2, -0.6, 13]]) k.lamp(x, 3, z, "#ffc070", i, { dist: 10 });
      k.lamp(0, 5.8, 0, "#a8d0d8", 40, { shadow: true, spot: [0, 0, 0], angle: 1.3, dist: 16 });
      k.lamp(0, 0.2, -0.2, "#60ff50", 5, { dist: 7 });
      k.lamp(-3.4, 3.4, 3.2, "#ffdcae", 34, { dist: 11 });
      k.lamp(3.6, 3.2, 3.4, "#cfe4dc", 34, { dist: 11 });
      k.lamp(0, 3.6, -4.2, "#9fc4d8", 18, { dist: 9 });
      k.lamp(8.3, 2.7, 2, "#ff2418", 8, { dist: 6 });
      this.arc = k.lamp(0, 0.4, -0.2, "#9ad8ff", 0, { dist: 14 });
    },
    tick(w, dt, t) {
      this.arc.intensity = w.live > 0 ? 40 + Math.random() * 90 : 0;
      if (w.live > 0) w.live -= dt;
    },
    doors: [{ id: "ba1", at: [8.35, 2], r: 0.8, style: "metal", to: { room: "sewer", pos: [-4.9, -4.5], yaw: 0 } }, { id: "ba2", at: [-6, -5.35], r: 0.8, style: "metal", flag: "leech", key: "staffCard", lockMsg: ["\u8D27\u8FD0\u7535\u68AF\u3002\u9762\u677F\u4E0A\u5199\u7740\uFF1A\u201C\u68C0\u6D4B\u5230\u6C60\u5185\u6709\u6D3B\u52A8\u7269\u4F53\uFF0C\u7535\u68AF\u9501\u5B9A\u3002\u201D"], keyMsg: "\u8D27\u8FD0\u7535\u68AF\u3002\u8BFB\u5361\u5668\u8981\u6C42\u5237\u7EFF\u9053\u7684\u804C\u5458\u5361\u3002", useMsg: "\u5237\u4E86\u827E\u7433\xB7\u6C83\u65AF\u7684\u804C\u5458\u5361\u3002\u7EFF\u706F\u4EAE\u4E86\uFF1A\u201CB4\u201D\u3002", to: { room: "intake", pos: [0, 7.9], yaw: PI } }],
    items: [{ id: "ba_note", file: "basin", pos: [6.3, 0.012, 3], at: [6.2, 3], ry: 0.4 }, { id: "ba_44", item: "ammo44", n: 4, pos: [4, 0, 4.7], at: [3.8, 4.4] }, { id: "ba_shell", item: "shells", n: 8, pos: [-6.9, 0, 3.9], at: [-6.7, 3.9] }, { id: "ba_green", item: "herbG", pos: [2.4, 0, -5], at: [2.4, -4.7] }, { id: "ba_red", item: "herbR", pos: [-7.9, 0, -3.8], at: [-7.7, -3.8] }, { id: "ba_spray", item: "spray", pos: [-1.2, 0, 4.9], at: [-1.2, 4.6] }],
    spots: [
      { id: "lever", at: [1.2, -4.7], r: 0.7, run: async (g) => {
        if (g.flag("leech")) return g.ui.say(["\u603B\u95F8\u5DF2\u7ECF\u8DF3\u4E86\u3002\u6C34\u9762\u4E0A\u6F02\u7740\u4E00\u5C42\u767D\u6CAB\u3002"]);
        const e = g.enemies.find((q) => q.id === "boss");
        if (!e) return g.ui.say(["\u914D\u7535\u67DC\u7684\u603B\u95F8\u3002\u51E0\u6839\u7C97\u7535\u7F06\u4ECE\u67DC\u5B50\u91CC\u4E00\u76F4\u5782\u8FDB\u6C34\u91CC\u3002", "\u6307\u793A\u706F\u662F\u7EFF\u7684\u3002\u968F\u65F6\u53EF\u4EE5\u5408\u95F8\u3002", "\u2026\u2026\u6C34\u91CC\u597D\u50CF\u6709\u4EC0\u4E48\u4E1C\u897F\u7FFB\u4E86\u4E2A\u8EAB\u3002"]);
        if ((g.volt ?? 0) > 0) {
          g.audio.play("deny");
          return g.ui.hint("\u7535\u5BB9\u8FD8\u6CA1\u6709\u5145\u6EE1");
        }
        g.volt = 16;
        g.world.live = 1.4;
        g.audio.play("power");
        g.audio.play("zap");
        g.shake(0.8);
        e.shock();
      } },
      look("cable", -0.6, -3.1, 0.6, "\u7535\u7F06\u6CE1\u5728\u6C34\u91CC\uFF0C\u80F6\u76AE\u5DF2\u7ECF\u70C2\u4E86\u3002", "\u5408\u95F8\u7684\u65F6\u5019\uFF0C\u6700\u597D\u522B\u78B0\u5230\u6C34\u3002"),
      look("pipe", -2.6, -4.6, 0.5, "\u8FDB\u6C34\u7BA1\u3002\u7BA1\u53E3\u7684\u94C1\u6805\u680F\u88AB\u4ECE\u91CC\u9762\u6491\u5F00\u4E86\u3002", "\u6491\u5F00\u5B83\u7684\u4E1C\u897F\uFF0C\u73B0\u5728\u5728\u6C60\u5B50\u91CC\u3002"),
      look("body", -6.2, 2.7, 0.5, "\u9632\u62A4\u670D\u7684\u80F8\u53E3\u5370\u7740\u7EFF\u9053\u7684\u6807\u5FD7\u3002", "\u4E0B\u534A\u8EAB\u4E0D\u89C1\u4E86\u3002"),
      look("worker", 7.4, 3.8, 0.4, "\u4ED6\u7684\u5B89\u5168\u7EF3\u8FD8\u7CFB\u5728\u680F\u6746\u4E0A\u3002\u7EF3\u5B50\u7684\u53E6\u4E00\u5934\u662F\u7A7A\u7684\u3002"),
      look("wall", -0.4, 4.7, 0.5, "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u4E0D\u4F1A\u6709\u4EBA\u6765\u4E86\u201D\u3002"),
      look("drums", -7, 4.4, 0.6, "\u7EFF\u8272\u94C1\u6876\uFF0C\u5168\u90FD\u7A7A\u4E86\u3002\u4E8C\u5341\u4E09\u53EA\u3002", "\u5168\u5012\u8FDB\u4E86\u8FD9\u4E2A\u6C60\u5B50\u3002"),
      look("swim", 4, -4.7, 0.6, "\u724C\u5B50\u4E0A\u5199\u7740\uFF1A\u201C\u6C89\u6DC0\u6C60\u3002\u7981\u6B62\u6E38\u6CF3\uFF0C\u7981\u6B62\u5438\u70DF\u3002\u201D", "\u4E0B\u9762\u662F\u4E00\u53CC\u8131\u5F97\u6574\u6574\u9F50\u9F50\u7684\u96E8\u9774\u3002")
    ],
    enemies: [{ id: "boss", kind: "leech", pos: [0, -0.2], yaw: PI, hidden: true }],
    onStep: (g) => {
      if (g.flag("leech") || g.flag("leechUp") || g.player.pos.x > 3.6) return;
      g.setFlag("leechUp");
      g.spawn("boss");
      g.audio.ambience("boss");
      g.audio.play("roar");
      g.shake(0.6);
      g.ui.hint("\u6C34\u91CC\u6709\u4E1C\u897F");
    },
    onKill: async (g, e) => {
      if (e.id !== "boss") return;
      g.audio.ambience("inside");
      await g.wait(2.4);
      g.setFlag("leech");
      g.audio.play("unlock");
      await g.ui.say(["\u5B83\u6162\u6162\u6C89\u4E86\u4E0B\u53BB\u3002", "\u6C60\u6C34\u5192\u4E86\u4E00\u4F1A\u513F\u6CE1\uFF0C\u7136\u540E\u5E73\u9759\u4E86\u3002", "\u201C\u8D27\u8FD0\u7535\u68AF\uFF1A\u5DF2\u89E3\u9501\u3002\u201D"]);
    }
  },
  pier: {
    name: "\u4E09\u53F7\u7801\u5934",
    area: 4,
    amb: "street",
    surface: "stone",
    map: [12.2, 3.4, 5, 1.7],
    bounds: [-10.8, -3.25, 9.6, 4.2],
    cams: [{ plate: "pier2", zone: [0.3, -3.3, 9.7, 4.3] }, { plate: "pier1", zone: [-10.9, -3.3, 1.4, 4.3] }],
    catchers: [[-11, -1, 10, 4.5, 6e-3], [-11, -3.5, 10, -1, 0.062]],
    floorY: (x, z) => z < -1 ? 0.058 : 0,
    build(k) {
      for (const x of [-10, -5.6, -0.2, 6.2]) k.solid(x, -3.05, 0.46, 0.46, 0.5);
      solids(k, [[5.6, -2.55, 0.25, 0.25, 3], [-2.6, -2.7, 0.25, 0.25, 3], [-6.9, -2.7, 0.25, 0.25, 3], [7.6, -2.7, 0.25, 0.25, 3], [3.4, 1.45, 0.12, 2.75, 0.9], [-3.4, 2.8, 0.12, 2.45, 0.9], [2.4, 3.9, 1.4, 0.4, 1], [-2, 0.6, 0.9, 0.7, 0.4], [4.9, 1.6, 0.9, 0.7, 0.4], [-5.4, 2.3, 0.8, 0.7, 0.4], [1.7, 1.4, 0.75, 0.75, 0.9], [-8.6, -1.6, 0.8, 0.8, 0.8], [-8, -0.75, 0.75, 0.75, 0.7], [8.9, -1.7, 0.6, 1, 0.5], [8.7, 0.9, 1.9, 1.9, 0.35], [-8.7, 3.4, 1.9, 0.6, 0.3], [-7, -2.35, 0.5, 0.5, 0.8], [3, -2.5, 0.5, 0.5, 0.8]]);
      k.ambient("#5c6c88", "#33291f", 1.05);
      k.lamp(5.6, 3.4, -2.5, "#ffb468", 44, { dist: 13 });
      k.lamp(-2.6, 3.4, -2.6, "#ffb468", 44, { dist: 13 });
      k.lamp(0.2, 5.2, -4.6, "#ffeccc", 60, { shadow: true, spot: [0.4, 0, 0.2], angle: 0.75, dist: 14 });
      k.lamp(12, 2, -11, "#ff6a28", 30, { dist: 16, flicker: true });
      k.lamp(-12, 2, -10, "#ff6a28", 26, { dist: 16, flicker: true });
      k.lamp(-9.5, 3, 0, "#8fa6d8", 10, { dist: 8 });
      this.sky = outdoors(k, 0.8, 500);
    },
    tick(w, dt) {
      this.sky(w, dt);
    },
    props: [{ id: "gs1", kind: "gas", pos: [6.6, -1.4] }, { id: "gs2", kind: "gas", pos: [-6, -0.2] }, { id: "gs3", kind: "gas", pos: [4.2, -2.4] }, { id: "gs4", kind: "gas", pos: [-3.9, -2.3] }, { id: "gs5", kind: "gas", pos: [0.4, 3.4] }],
    doors: [{ id: "pi1", at: [-10.5, -1], r: 0.8, style: "metal", flag: "never", lockMsg: ["\u5347\u964D\u673A\u505C\u5728\u4E0B\u9762\uFF0C\u4E0D\u52A8\u4E86\u3002"], to: { room: "shaft", pos: [7.2, 0], yaw: -H } }, { id: "pi2", at: [-0.42, -2.95], r: 0.8, style: "metal", flag: "free", lockMsg: "\u8DF3\u677F\u3002\u6E21\u8F6E\u7684\u6C7D\u7B1B\u54CD\u4E86\u4E00\u58F0\u3002", end: true }],
    items: [{ id: "pi_note", file: "voss", pos: [-8, 0.012, 0.6], at: [-8, 0.5], ry: 0.6 }, { id: "pi_44", item: "ammo44", n: 12, pos: [-7.3, 0.06, -1.7], at: [-7.2, -1.7] }, { id: "pi_shell", item: "shells", n: 10, pos: [8.3, 0.06, -2.4], at: [8.1, -2.3] }, { id: "pi_spray", item: "spray", pos: [-9.4, 0, 2.6], at: [-9.2, 2.5] }, { id: "pi_ammo", item: "ammo9", n: 24, pos: [6, 0, 3.4], at: [5.9, 3.3] }, { id: "pi_green", item: "herbG", pos: [-0.8, 0, 3.9], at: [-0.8, 3.6] }, { id: "pi_red", item: "herbR", pos: [8.9, 0, 3.2], at: [8.7, 3] }],
    spots: [look("sign", -6.9, -2.1, 0.65, "\u201C\u4E09\u53F7\u7801\u5934 \u970D\u6797\u6E7E\u6E21\u8F6E\u516C\u53F8\u201D\u3002", "\u65F6\u523B\u8868\u4E0A\u6700\u540E\u4E00\u73ED\u662F\uFF1A\u5929\u4EAE\u3002"), look("evac", 7.6, -2.1, 0.5, "\u201C\u64A4\u79BB\u70B9\u3002\u5987\u5973\u548C\u513F\u7AE5\u5148\u4E0A\u8239\u3002\u6BCF\u4EBA\u4E00\u4EF6\u884C\u674E\u3002\u201D", "\u201C\u88AB\u54AC\u8005\u4E0D\u5F97\u767B\u8239\u3002\u6CA1\u6709\u4F8B\u5916\u3002\u201D"), look("queue", -2, 1.4, 0.6, "\u884C\u674E\u6392\u6210\u4E00\u6761\u957F\u961F\uFF0C\u4ECE\u4ED3\u5E93\u4E00\u76F4\u6392\u5230\u8DF3\u677F\u524D\u3002", "\u4EBA\u4E0D\u5728\u4E86\u3002\u961F\u8FD8\u5728\u3002"), look("godleft", -10.2, -3, 0.7, "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u4E0A\u5E1D\u5750\u6E21\u8F6E\u8D70\u4E86\u201D\u3002"), look("dawn", -10.2, 2.4, 0.6, "\u7C89\u7B14\u5199\u7684\u5B57\uFF1A\u201C\u5929\u4EAE\u5F00\u8239\u201D\u3002", "\u4E0B\u9762\u6709\u51E0\u5341\u4E2A\u4EBA\u7684\u7B7E\u540D\u3002"), look("line", 3, 3.3, 0.5, "\u6709\u4EBA\u5728\u5730\u4E0A\u753B\u4E86\u4E00\u6761\u7EBF\uFF0C\u5199\u7740\u201C\u6D3B\u4EBA\u7AD9\u8FD9\u8FB9\u201D\u3002", "\u7EBF\u7684\u4E24\u8FB9\u90FD\u8EBA\u7740\u4EBA\u3002"), look("wheel", 1.7, 2.1, 0.4, "\u8F6E\u6905\u4E0A\u653E\u7740\u4E00\u5F20\u8239\u7968\u548C\u4E00\u53CC\u6BDB\u7EBF\u889C\u3002"), look("water", 8.2, -3, 0.4, "\u6C34\u9762\u5728\u70E7\u3002\u6F02\u7740\u7684\u6CB9\u987A\u7740\u6F6E\u6C34\u5F80\u57CE\u91CC\u6D41\u3002")],
    enemies: [{ id: "z1", kind: "shambler", pos: [4.6, 0.4], yaw: -H }, { id: "z2", kind: "cop", pos: [2.2, -1.2], yaw: -H }, { id: "boss", kind: "knocker", pos: [3.2, -0.4], yaw: -H, hidden: true }, { id: "r1", kind: "runner", pos: [9, 2.6], yaw: -H, hidden: true }, { id: "r2", kind: "runner", pos: [8.6, -0.6], yaw: -H, hidden: true }],
    ...ACTS.pier
  }
};

// ../../../../../home/user/machine_vision-test/game/web/src/rooms_side.js
var SIDE = {
  // ------------------------------------------------------------ Cannery Street
  diner: {
    name: "\u9A6C\u6D1B\u9910\u9986",
    area: 0,
    amb: "inside",
    surface: "stone",
    map: [19.4, 6, 2.9, 1.5],
    bounds: [-5, -3.5, 5, 3.5],
    cams: [cam("diner1", -5, -3.5, 1.6, 3.5), cam("diner2", 0.8, -3.5, 5, 3.5), cam("diner3")],
    catchers: [[-5, -3.5, 5, 3.5, 6e-3]],
    build(k) {
      box(k, "diner");
      k.ambient("#7a7468", "#33241a", 0.72);
      k.lamp(-1.2, 2.3, 0.4, "#ffb46a", 24, { shadow: true, spot: [-1.2, 0, 0.4], angle: 1.4, dist: 10 });
      k.lamp(-2.9, 2, -1.4, "#ffb46a", 8, { dist: 6 });
      k.lamp(2.35, 1.9, 2.5, "#ffb46a", 9, { dist: 6 });
      k.lamp(3.7, 2.8, -0.4, "#d8f0d0", 12, { shadow: true, spot: [3.7, 0, -0.4], angle: 1.4, dist: 8, flicker: true });
      k.lamp(4.3, 0.9, 2.2, "#ff5a2a", 6, { dist: 5 });
      k.lamp(-4.6, 1.9, -1.1, "#4a78ff", 9, { dist: 6 });
    },
    doors: [{ id: "di1", at: [-4.75, 1.5], style: "glass", to: { room: "street", pos: [4.85, -5.4], yaw: -H } }, { id: "di2", at: [3.9, -3.25], to: { room: "kitchen", pos: [2.5, 2.35], yaw: PI } }],
    items: [{ id: "d_key", item: "carKey", pos: [3, 4e-3, 0.75], at: [2.9, 0.7], ry: 0.8, scale: 1.6 }, { id: "d_ammo", item: "ammo9", n: 12, pos: [2.32, 0.75, 2.62], at: [2.32, 2.1] }, { id: "d_herb", item: "herbG", pos: [-4.5, 0, -0.55], at: [-4.3, -0.4] }, { id: "d_note", file: "order", pos: [0.75, 1.06, -1.42], at: [0.8, -0.8], ry: 0.3 }],
    spots: [look("cop", 3.75, 0, 0.6, "\u4E00\u540D\u5DE1\u8B66\uFF0C\u8138\u671D\u4E0B\u8DB4\u7740\u3002\u80F8\u724C\u4E0A\u5199\u7740\uFF1A\u201C\u5E03\u5170\u7279\u201D\u3002", "\u5899\u4E0A\u90A3\u4E00\u6392\u5F39\u5B54\u548C\u4EBA\u5DEE\u4E0D\u591A\u9AD8\u3002\u4ED6\u6253\u4E2D\u4E86\uFF0C\u53EF\u662F\u5B83\u4EEC\u6CA1\u6709\u505C\u3002"), look("juke", 4.2, 2.4, 0.95, "\u70B9\u5531\u673A\u8FD8\u4EAE\u7740\uFF0C\u653E\u5B8C\u4E00\u9996\u5C31\u81EA\u5DF1\u6362\u4E0B\u4E00\u9996\u3002", "\u4ECA\u665A\u70B9\u5F97\u6700\u591A\u7684\u662F\u300A\u5E26\u6211\u56DE\u6E2F\u6E7E\u300B\u3002\u4F60\u8F66\u4E0A\u7684\u7535\u53F0\uFF0C\u6BCF\u4E2A\u661F\u671F\u4E8C\u90FD\u653E\u8FD9\u4E00\u9996\u3002"), look("counter", -1.4, -0.75, 0.5, "\u67DC\u53F0\u4E0A\u6446\u7740\u516D\u53EA\u76D8\u5B50\u3002\u9E21\u86CB\u5DF2\u7ECF\u5E72\u4E86\u3002", "\u6CA1\u6709\u4EBA\u4ED8\u8D26\u3002"), look("till", 1.4, -0.9, 0.4, "\u6536\u94F6\u673A\u7684\u62BD\u5C49\u5F39\u5F00\u7740\u3002\u94B1\u4E00\u5F20\u90FD\u6CA1\u5C11\u3002"), look("booth", -2.7, 2.1, 0.5, "\u5361\u5EA7\u91CC\u7684\u725B\u5976\u676F\u5E95\u4E0B\u538B\u7740\u4E00\u5F20\u5B57\u6761\uFF1A", "\u201C\u6211\u53BB\u6253\u4E2A\u7535\u8BDD\u3002\u522B\u4E71\u8DD1\u3002\u2014\u2014\u7238\u7238\u201D"), look("mirror", -2.4, -2.3, 0.5, "\u9152\u67B6\u540E\u9762\u7684\u955C\u5B50\u788E\u4E86\u3002", "\u6BCF\u4E00\u5757\u788E\u7247\u91CC\u90FD\u6709\u4E00\u4E2A\u4F60\u3002"), look("side", 4.7, -2, 0.5, "\u4FA7\u95E8\u901A\u5F80\u9694\u58C1\u3002\u95E8\u7F1D\u91CC\u585E\u7740\u6E7F\u6BDB\u5DFE\u3002", "\u6709\u4EBA\u60F3\u628A\u70DF\u6321\u5728\u5916\u9762\uFF0C\u6216\u8005\u628A\u58F0\u97F3\u6321\u5728\u91CC\u9762\u3002"), look("dead", -1.7, 0.2, 0.45, "\u4ED6\u624B\u91CC\u8FD8\u6525\u7740\u9910\u5200\uFF0C\u5200\u5C16\u5F2F\u4E86\u3002")],
    enemies: [{ id: "e1", kind: "shambler", pos: [-2.2, -0.1], yaw: H }, { id: "e2", kind: "worker", pos: [3.9, -2.7], yaw: 0, hidden: true }],
    onTake: async (g, it) => {
      if (it.id !== "d_key" || g.flag("dinerWoke")) return;
      g.setFlag("dinerWoke");
      g.audio.play("slam");
      g.shake(0.3);
      await g.ui.say(["\u53A8\u623F\u7684\u5F39\u7C27\u95E8\u81EA\u5DF1\u5F00\u4E86\u3002"]);
      g.audio.play("groan");
      g.spawn("e2");
    }
  },
  kitchen: {
    name: "\u9910\u9986 \u540E\u53A8",
    area: 0,
    amb: "inside",
    surface: "stone",
    map: [22.6, 6, 1.9, 1.5],
    bounds: [-4, -3, 4, 3],
    cams: [cam("kitchen1", -1.1, -3, 4, 3), cam("kitchen2", -4, -0.6, 0.2, 3), cam("kitchen3", -4, -3, -1.1, -0.6)],
    catchers: [[-4, -3, 4, 3, 6e-3]],
    build(k) {
      box(k, "kitchen");
      k.ambient("#7c8478", "#2c2822", 0.72);
      tube(k, 1.2, 0.3, 2.6, 26);
      tube(k, -2.4, 1.4, 2.6, 9, { flicker: true });
      k.lamp(1.35, 1.7, -2.4, "#ffbe78", 9, { dist: 5 });
      k.lamp(-2.6, 2.2, -1.9, "#9ac8ff", 10, { dist: 5 });
    },
    doors: [{ id: "ki1", at: [2.5, 2.75], to: { room: "diner", pos: [3.9, -2.75], yaw: 0 } }],
    items: [{ id: "k_shell", item: "shells", n: 6, pos: [1.96, 0.895, -0.18], at: [2.35, -0.1] }, { id: "k_spray", item: "spray", pos: [-1.65, 4e-3, -2.6], at: [-1.75, -2.4] }, { id: "k_blue", item: "herbB", pos: [-3.45, 0, -1.55], at: [-3.2, -1.5] }, { id: "k_ammo", item: "ammo9", n: 10, pos: [3.6, 4e-3, 1.2], at: [3.4, 1.2] }],
    spots: [look("stove", 1.35, -2.1, 0.6, "\u7089\u5B50\u8FD8\u5F00\u7740\u5C0F\u706B\u3002\u9505\u91CC\u7684\u4E1C\u897F\u5DF2\u7ECF\u70E7\u6210\u4E86\u70AD\u3002", "\u2026\u2026\u95FB\u8D77\u6765\u4E0D\u50CF\u725B\u8089\u3002"), look("yard", 3.7, -2, 0.75, "\u901A\u5F80\u540E\u9662\u7684\u94C1\u95E8\u3002\u95E8\u628A\u624B\u70EB\u5F97\u6CA1\u6CD5\u78B0\u3002", "\u5916\u9762\u7740\u706B\u4E86\u3002"), look("cook", 0.15, -1.9, 0.5, "\u6D17\u7897\u5DE5\u9760\u7740\u7076\u53F0\u3002\u56F4\u88D9\u53E3\u888B\u91CC\u6709\u4E00\u5F20\u8239\u7968\u3002", "\u662F\u4ECA\u665A\u7684\u3002"), look("cold", -2.6, -2, 0.5, "\u94A9\u5B50\u4E0A\u6302\u7740\u4E09\u4E2A\u9EBB\u888B\u3002", "\u4E2D\u95F4\u90A3\u4E2A\uFF0C\u5728\u5F80\u4E0B\u6EF4\u6C34\u3002"), look("plates", 0.6, 1.2, 0.5, "\u6EE1\u5730\u90FD\u662F\u788E\u76D8\u5B50\u3002", "\u6700\u540E\u51E0\u53EA\u7801\u5F97\u597D\u597D\u7684\uFF0C\u50CF\u662F\u6709\u4EBA\u6454\u5230\u4E00\u534A\uFF0C\u5FFD\u7136\u4E0D\u751F\u6C14\u4E86\u3002"), look("shelf", -3.2, 1.2, 0.5, "\u7F50\u5934\u4E00\u4E2A\u4E0D\u5269\u3002\u67B6\u5B50\u4E0A\u8D34\u7740\uFF1A\u201C\u6BCF\u4EBA\u9650\u62FF\u4E00\u4E2A\u201D\u3002")],
    enemies: [{ id: "e1", kind: "crawler", pos: [-2.7, -1.3], yaw: 0.4 }, { id: "e2", kind: "shambler", pos: [-0.6, 1], yaw: H, mode: "eat" }]
  },
  drug: {
    name: "\u79D1\u5C14\u6587\u836F\u5E97",
    area: 0,
    amb: "inside",
    surface: "wood",
    map: [12.4, 4.5, 2.3, 1.7],
    bounds: [-4, -3.25, 4, 3.25],
    cams: [cam("drug1", -4, -3.25, 1.4, 3.25), cam("drug2", 0.4, -3.25, 4, 3.25)],
    catchers: [[-4, -3.25, 4, 3.25, 6e-3]],
    build(k) {
      box(k, "drug");
      k.ambient("#74826f", "#2c241c", 0.7);
      tube(k, -2.1, 0.2, 2.7, 22);
      tube(k, -1, -2.4, 2.7, 11);
      k.lamp(3.4, 1.9, -0.6, "#30ff80", 12, { dist: 7 });
      k.lamp(-2.15, 1.4, -1.5, "#ffd8a0", 4, { dist: 4 });
      k.lamp(2.4, 2.4, 1.6, "#cfe0d0", 9, { shadow: true, spot: [2.4, 0, 1.2], angle: 1.35, dist: 7 });
    },
    doors: [{ id: "dr1", at: [3.75, 1.6], style: "glass", to: { room: "street", pos: [-5.5, -11.13], yaw: H } }],
    items: [{ id: "dr_key", item: "key203", pos: [0.3, 0.955, -2.99], at: [0.3, -2.5], ry: 0.5, scale: 1.5 }, { id: "dr_note", file: "closed", pos: [-0.25, 1.075, -1.45], at: [-0.25, -0.95], ry: -0.25 }, { id: "dr_spray", item: "spray", pos: [-2.7, 0.955, -3], at: [-2.7, -2.4] }, { id: "dr_red", item: "herbR", pos: [-0.6, 0, 2.85], at: [-0.6, 2.7] }, { id: "dr_green", item: "herbG", pos: [-3.3, 0, -0.75], at: [-3, -0.7] }],
    spots: [look("shelves", -1.8, -2.5, 0.5, "\u836F\u74F6\u7801\u5F97\u5F88\u6574\u9F50\uFF0C\u6807\u7B7E\u5168\u90FD\u671D\u5916\u3002", "\u6B62\u75DB\u836F\u90A3\u4E00\u683C\u7A7A\u4E86\u3002\u6574\u6574\u4E00\u683C\u3002"), look("micro", -3.3, -1, 0.45, "\u67DC\u53F0\u4E0A\u6446\u7740\u663E\u5FAE\u955C\u3002\u8F7D\u73BB\u7247\u6807\u7740\u201C\u6CB3\u6C34\uFF0C\u4E09\u53F7\u6E20\uFF0C\u5468\u4E8C\u201D\u3002", "\u91CC\u9762\u7684\u4E1C\u897F\u5F88\u5C0F\uFF0C\u52A8\u5F97\u5F88\u5FEB\u3002"), look("back", 2.9, -2.9, 0.55, "\u901A\u5F80\u540E\u9762\u914D\u836F\u95F4\u7684\u95E8\u3002\u94A5\u5319\u65AD\u5728\u4E86\u9501\u5B54\u91CC\u3002"), look("queue", 0.1, 1.5, 0.45, "\u5979\u624B\u91CC\u6525\u7740\u4E00\u5F20\u5904\u65B9\uFF1A\u513F\u7AE5\u9000\u70E7\u836F\uFF0C\u4E00\u74F6\u3002", "\u836F\u5C31\u6389\u5728\u79BB\u5979\u4E24\u6B65\u8FDC\u7684\u5730\u65B9\u3002"), look("sit", -3.1, 0.75, 0.5, "\u4ED6\u5750\u5728\u5899\u8FB9\u7B49\u53EB\u53F7\u3002", "\u624B\u91CC\u7684\u53F7\u7801\u662F 88\u3002\u5899\u4E0A\u7684\u53EB\u53F7\u724C\u505C\u5728 41\u3002"), look("wall", -3.6, 0.2, 0.5, "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u4E0D\u4F1A\u6709\u4EBA\u6765\u5E2E\u5FD9\u201D\u3002"), look("rack", 1.4, 0.9, 0.6, "\u8D27\u67B6\u5012\u4E86\u3002\u5E95\u4E0B\u538B\u7740\u7684\u4EBA\u5F80\u95E8\u53E3\u4F38\u7740\u624B\u3002")],
    enemies: [{ id: "e1", kind: "nurse", pos: [2.3, -2.2], yaw: -H }, { id: "e2", kind: "shambler", pos: [-2.6, 2.2], yaw: H }]
  },
  upper: {
    name: "\u65C5\u9986 \u4E8C\u697C\u8D70\u5ECA",
    area: 0,
    amb: "inside",
    surface: "wood",
    map: [15.4, 0.2, 7, 0.95],
    bounds: [-6, -1.2, 6, 1.2],
    cams: [cam("upper1", -6, -1.2, 0.4, 1.2), cam("upper2", -0.4, -1.2, 6, 1.2), cam("upper3")],
    catchers: [[-6, -1.2, 6, 1.2, 0.01]],
    build(k) {
      box(k, "upper");
      k.ambient("#7d6a58", "#33201a", 0.76);
      k.lamp(-4.8, 2.3, 0, "#ffb870", 12, { shadow: true, spot: [-4.8, 0, 0], angle: 1.35 });
      k.lamp(-2.9, 2.6, 0.1, "#86a4ff", 14, { shadow: true, spot: [-2.9, 0, 0.1], angle: 0.8 });
      k.lamp(1, 2.3, 0, "#ffb870", 14, { shadow: true, spot: [1, 0, 0], angle: 1.35 });
      k.lamp(4.9, 1.9, 0, "#8fa6d8", 8, { dist: 5 });
      k.lamp(-5.4, 0.4, -0.8, "#ff9a48", 3, { dist: 3, flicker: true });
    },
    doors: [{ id: "up1", at: [-5.75, 0], style: "metal", to: { room: "hotel", pos: [4.6, 0.55], yaw: -H } }, { id: "up2", at: [-1.1, -0.95], key: "key203", lockMsg: ["203 \u5BA4\u3002\u95E8\u9501\u7740\u3002", "\u95E8\u4E0A\u6302\u7740\u201C\u8BF7\u52FF\u6253\u6270\u201D\uFF0C\u80CC\u9762\u5199\u7740\uFF1A\u201C\u79D1\u5C14\u6587\u836F\u5E97\uFF0CR.\u79D1\u5C14\u6587\u201D\u3002"], to: { room: "r203a", pos: [1.9, 1.95], yaw: PI } }, { id: "up3", at: [3.6, -0.95], to: { room: "r206a", pos: [1.9, 1.95], yaw: PI } }],
    items: [{ id: "up_ammo", item: "ammo9", n: 14, pos: [2.5, 0.012, -0.75], at: [2.5, -0.55] }, { id: "up_herb", item: "herbG", pos: [-4.9, 0, 0.9], at: [-4.8, 0.7] }],
    spots: [look("d201", -4, -0.75, 0.5, "201 \u5BA4\u3002\u95E8\u91CC\u6709\u6D41\u6C34\u58F0\u3002", "\u6C34\u4ECE\u95E8\u7F1D\u5E95\u4E0B\u6F2B\u51FA\u6765\uFF0C\u662F\u6E29\u7684\u3002"), look("d202", -3.8, 0.75, 0.5, "202 \u5BA4\u3002\u95E8\u4E0A\u8D34\u7740\u5B57\u6761\uFF1A\u201C\u6211\u4EEC\u53BB\u7801\u5934\u4E86\uFF0C\u522B\u7B49\u6211\u4EEC\u3002\u201D"), look("d204", 0.35, 0.8, 0.45, "204 \u5BA4\u7684\u95E8\u5F00\u4E86\u4E00\u6761\u7F1D\uFF0C\u88AB\u91CC\u9762\u7684\u5E8A\u9876\u4F4F\u4E86\u3002", "\u5E8A\u5728\u6162\u6162\u5730\u52A8\u3002"), look("d207", 3.6, 0.8, 0.5, "207 \u5BA4\u3002\u6728\u677F\u662F\u4ECE\u5916\u9762\u9489\u7684\u3002", "\u6709\u4EBA\u7528\u7C89\u7B14\u5199\u7740\uFF1A\u201C\u4E00\u5BB6\u56DB\u53E3\uFF0C\u52FF\u5F00\u3002\u201D"), look("wall", -2.4, -0.7, 0.4, "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u5B83\u4EEC\u542C\u5F97\u89C1\u201D\u3002"), look("stairs", 5, 0, 0.6, "\u697C\u68AF\u53E3\u5806\u6EE1\u4E86\u5BB6\u5177\u3002\u6574\u5C42\u697C\u7684\u8863\u67DC\u90FD\u5728\u8FD9\u513F\u4E86\u3002"), look("maid", -0.3, 0.55, 0.4, "\u5BA2\u623F\u90E8\u7684\u4EBA\u3002\u63A8\u8F66\u5012\u5728\u8D70\u5ECA\u90A3\u5934\u3002", "\u6BDB\u5DFE\u53E0\u6210\u4E86\u5929\u9E45\u7684\u6837\u5B50\u3002"), look("cand", -5.3, -0.6, 0.4, "\u7535\u68AF\u53E3\u70B9\u7740\u4E94\u652F\u8721\u70DB\u3002", "\u4ED6\u4EEC\u5728\u7B49\u7535\u68AF\u3002\u7535\u68AF\u4E00\u76F4\u6CA1\u6709\u6765\u3002")],
    enemies: [{ id: "e1", kind: "shambler", pos: [2.2, 0.1], yaw: -H }, { id: "r1", kind: "runner", pos: [4.4, 0.1], yaw: -H, hidden: true }],
    onEnter: async (g) => {
      if (!g.flag("safe") || g.flag("upWoke")) return;
      g.setFlag("upWoke");
      g.audio.play("slam");
      await g.ui.say(["207 \u5BA4\u7684\u6728\u677F\u6389\u4E86\u4E00\u5757\u3002"]);
      g.audio.play("scream");
      g.spawn("r1");
    }
  },
  r203a: {
    name: "\u65C5\u9986 203 \u5BA4",
    safe: true,
    area: 0,
    amb: "safe",
    surface: "wood",
    map: [16.6, -1.1, 2.3, 1.15],
    bounds: [-3.2, -2.5, 3.2, 2.5],
    cams: [cam("r203a1", -3.2, -2.5, 1.2, 2.5), cam("r203a2", 0.4, -2.5, 3.2, 2.5)],
    catchers: [[-3.2, -2.5, 3.2, 2.5, 0.01]],
    build(k) {
      box(k, "r203a");
      k.trunk(-0.15, 2.12, PI + 0.05);
      k.ambient("#7a7462", "#33261a", 0.76);
      k.lamp(0.4, 2.4, 0.9, "#ffc080", 22, { shadow: true, spot: [0.4, 0, 0.6], angle: 1.4, dist: 8 });
      k.lamp(-2.8, 1.7, -0.4, "#ffb870", 6, { dist: 5 });
      k.lamp(2.4, 1.6, -0.8, "#ffc88a", 6, { dist: 4 });
      k.lamp(-0.2, 2, -2.2, "#86a4ff", 10, { dist: 6 });
    },
    doors: [{ id: "ra1", at: [1.9, 2.25], to: { room: "upper", pos: [-1.1, -0.5], yaw: 0 } }],
    items: [{ id: "r3_note", file: "corvin", pos: [2.58, 0.67, -0.42], at: [2.35, 0.15], ry: 1.2 }, { id: "r3_ribbon", item: "ribbon", n: 2, pos: [0.5, 0.012, -1.9], at: [0.5, -1.7], scale: 1.8 }, { id: "r3_green", item: "herbG", pos: [1.2, 0, -2.2], at: [1.2, -2] }, { id: "r3_shell", item: "shells", n: 6, pos: [-2.9, 4e-3, 0.35], at: [-2.6, 0.4] }],
    spots: [type([-0.4, 1.5], 0.5), chest([0.15, 1.5], 0.5), look("corvin", -1.5, -1, 0.6, "\u836F\u5242\u5E08\u79D1\u5C14\u6587\u3002\u4ED6\u628A\u88AB\u5B50\u62C9\u5230\u4E86\u80F8\u53E3\uFF0C\u773C\u955C\u53E0\u597D\u653E\u5728\u6795\u8FB9\u3002", "\u5DE6\u624B\u8155\u4E0A\u7ED1\u7740\u81EA\u5DF1\u5199\u7684\u6807\u7B7E\uFF1A\u201C\u5982\u679C\u6211\u52A8\u4E86\uFF0C\u8BF7\u5F00\u67AA\u3002\u201D", "\u4ED6\u6CA1\u6709\u52A8\u3002"), look("sorry", -2.8, 0.55, 0.45, "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u5BF9\u4E0D\u8D77\u201D\u3002", "\u5199\u5B57\u7684\u624B\u5F88\u7A33\u3002"), look("photos", 2.8, -1.4, 0.65, "\u684C\u8FB9\u9489\u7740\u75C5\u5386\u7684\u590D\u5370\u4EF6\u3002\u6BCF\u4E00\u4EFD\u90FD\u6765\u81EA\u5723\u827E\u683C\u5C3C\u4E1D\uFF0C\u6BCF\u4E00\u4EFD\u90FD\u5199\u7740\u201C\u5DF2\u8F6C\u9662\u201D\u3002"), look("clock", -1.2, -1.6, 0.4, "\u5E8A\u5934\u7684\u949F\u8D70\u5F97\u5F88\u51C6\u3002", "\u836F\u74F6\u662F\u7A7A\u7684\u3002\u4ED6\u6570\u7740\u65F6\u95F4\u5403\u7684\u3002"), look("bath", 2.35, -2.1, 0.45, "\u6D74\u5BA4\u3002\u6D74\u7F38\u91CC\u5806\u6EE1\u4E86\u4E66\u548C\u4EEA\u5668\u3002")],
    enemies: []
  },
  r206a: {
    name: "\u65C5\u9986 \u7ECF\u7406\u5BA4",
    area: 0,
    amb: "inside",
    surface: "wood",
    map: [20, -1.1, 2.3, 1.15],
    bounds: [-3.2, -2.5, 3.2, 2.5],
    cams: [cam("r206a1", -3.2, -2.5, 1.2, 2.5), cam("r206a2", 0.4, -2.5, 3.2, 2.5)],
    catchers: [[-3.2, -2.5, 3.2, 2.5, 0.01]],
    build(k) {
      box(k, "r206a");
      k.ambient("#7d6a58", "#33201a", 0.76);
      k.lamp(0.6, 2.4, 0.8, "#ffba78", 22, { shadow: true, spot: [0.6, 0, 0.5], angle: 1.4, dist: 8 });
      k.lamp(-1.4, 1.3, -1.1, "#c8ffd0", 4, { dist: 4 });
      k.lamp(2.8, 1.8, 1.1, "#ffb870", 6, { dist: 5 });
      k.lamp(-0.2, 2, -2.2, "#86a4ff", 9, { dist: 6 });
    },
    doors: [{ id: "rb1", at: [1.9, 2.25], to: { room: "upper", pos: [3.6, -0.5], yaw: 0 } }],
    items: [{ id: "r6_note", file: "manager", pos: [-0.2, 0.8, -0.78], at: [-0.2, -0.3], ry: -0.2 }, { id: "r6_ammo", item: "ammo9", n: 12, pos: [-2.55, 4e-3, -0.55], at: [-2.3, -0.6] }, { id: "r6_red", item: "herbR", pos: [1.6, 0, -2.2], at: [1.6, -2] }],
    spots: [
      { id: "safe", at: [2.75, -0.75], r: 0.65, run: async (g) => {
        if (g.flag("safe")) return g.ui.say(["\u4FDD\u9669\u7BB1\u5F00\u7740\u3002\u91CC\u9762\u7A7A\u4E86\u3002"]);
        g.setFlag("sawSafe");
        await g.ui.say(["\u5899\u4E0A\u7684\u4FDD\u9669\u7BB1\u3002\u8F6C\u76D8\u8981\u62E8\u4E09\u4E2A\u6570\u3002"]);
        const c = await g.ui.code("\u4FDD\u9669\u7BB1\u5BC6\u7801\uFF08\u4E09\u4F4D\uFF09", 3);
        if (c == null) return;
        if (c !== "346") {
          g.audio.play("deny");
          return g.ui.say(["\u62C9\u4E0D\u5F00\u3002", "\u836F\u5242\u5E08\u79D1\u5C14\u6587\u597D\u50CF\u66FF\u7ECF\u7406\u8BB0\u8FC7\u5BC6\u7801\u3002\u4ED6\u4F4F\u5728 203 \u5BA4\u3002"]);
        }
        g.audio.play("unlock");
        if (!await g.ui.pickup("serviceKey", 1) || !await g.give("serviceKey", 1)) return;
        g.setFlag("safe");
        if (!await g.give("ammo44", 6)) g.s.box.push({ id: "ammo44", n: 6 });
        await g.ui.say(["\u91CC\u9762\u8FD8\u6709\u4E00\u76D2\u70B9\u56DB\u56DB\u5B50\u5F39\uFF0C\u548C\u4E00\u53E0\u6CA1\u5BC4\u51FA\u53BB\u7684\u9000\u623F\u8D26\u5355\u3002", "\u8D70\u5ECA\u91CC\u6709\u4EC0\u4E48\u4E1C\u897F\u5728\u649E\u95E8\u3002"]);
        g.audio.play("slam");
      } },
      { id: "hooks", at: [2, -2.05], r: 0.6, run: async (g) => {
        await g.ui.say(["\u94A5\u5319\u67DC\u3002\u4E8C\u697C\u90A3\u4E00\u6392\uFF0C\u6BCF\u95F4\u623F\u4E00\u53EA\u94A9\u5B50\u3002", "201\u3001202\u3001205\u3001207 \u7684\u94A5\u5319\u90FD\u6302\u7740\u3002", "203\u3001204\u3001206 \u7684\u94A9\u5B50\u662F\u7A7A\u7684\u3002"]);
      } },
      look("boss", -0.75, -0.4, 0.68, "\u7ECF\u7406\u5750\u5728\u81EA\u5DF1\u7684\u6905\u5B50\u4E0A\u3002\u684C\u4E0A\u7684\u8D26\u7B97\u5B8C\u4E86\u6700\u540E\u4E00\u7B14\u3002", "\u624B\u67AA\u6389\u5728\u811A\u8FB9\u3002"),
      look("box", -2.2, 1.7, 0.5, "\u5F55\u97F3\u673A\u91CC\u7684\u78C1\u5E26\u8F6C\u5230\u4E86\u5934\uFF0C\u53D1\u51FA\u55D2\u3001\u55D2\u7684\u58F0\u97F3\u3002"),
      look("paint", 2.7, 0.4, 0.45, "\u753B\u6302\u6B6A\u4E86\u3002\u5B83\u539F\u6765\u662F\u6302\u5728\u4FDD\u9669\u7BB1\u524D\u9762\u7684\u3002"),
      look("floor", 0.4, 0.7, 0.45, "\u5730\u4E0A\u5168\u662F\u767B\u8BB0\u5361\u3002\u6BCF\u4E00\u5F20\u7684\u201C\u9000\u623F\u65E5\u671F\u201D\u90FD\u7A7A\u7740\u3002")
    ],
    enemies: [{ id: "e1", kind: "patient", pos: [-1.6, 1.5], yaw: H }]
  },
  // ------------------------------------------------------------ Customs Avenue
  flat: {
    name: "301 \u5BA4",
    area: 1,
    amb: "inside",
    surface: "wood",
    map: [0, 8.1, 2.2, 1.7],
    bounds: [-3.4, -2.7, 3.4, 2.7],
    cams: [cam("flat1", -0.6, -2.7, 3.4, 2.7), cam("flat2", -3.4, -2.7, 0.4, 2.7)],
    catchers: [[-3.4, -2.7, 3.4, 2.7, 6e-3]],
    build(k) {
      box(k, "flat");
      k.ambient("#7a7056", "#33261a", 0.74);
      k.lamp(0.75, 2, 0.35, "#ffc080", 20, { shadow: true, spot: [0.75, 0, 0.35], angle: 1.4, dist: 8 });
      k.lamp(-2.3, 2, 0.4, "#ffc080", 9, { dist: 5 });
      k.lamp(-1.3, 2.1, 1.4, "#ffc080", 9, { dist: 6 });
      k.lamp(-1.7, 1.8, -2.4, "#86a4ff", 8, { dist: 5 });
    },
    doors: [{ id: "fl1", at: [3.15, 1.6], to: { room: "astair", pos: [-2.4, 1.9], yaw: H } }],
    items: [{ id: "fl_key", item: "chiefKey", pos: [-2.72, 0.765, 0.42], at: [-2.4, 0.85], ry: 0.7, scale: 1.5 }, { id: "fl_note", file: "captain", pos: [-2.72, 0.765, -0.35], at: [-2.3, -0.75], ry: 1.4 }, { id: "fl_44", item: "ammo44", n: 3, pos: [2.85, 4e-3, -1.35], at: [2.6, -1.4] }, { id: "fl_green", item: "herbG", pos: [-3, 0, 1.35], at: [-2.8, 1.3] }],
    spots: [look("wall", -2.9, -0.95, 0.8, "\u4E00\u6574\u9762\u5899\u90FD\u662F\u7167\u7247\u548C\u7EA2\u7EBF\u3002\u4E2D\u95F4\u662F\u4E00\u5F20\u57CE\u5E02\u5730\u56FE\u3002", "\u6240\u6709\u7684\u7EBF\u90FD\u7A7F\u8FC7\u540C\u4E00\u4E2A\u5730\u65B9\uFF1A\u4E09\u53F7\u6E20\u3002"), look("table", 0.75, 1.05, 0.52, "\u684C\u4E0A\u6446\u7740\u4E24\u526F\u9910\u5177\u3002\u53EA\u6709\u4E00\u526F\u7528\u8FC7\u3002"), look("photo", 2.45, -0.7, 0.5, "\u7167\u7247\u4E0A\uFF0C\u5C40\u957F\u6402\u7740\u4E00\u4E2A\u7A7F\u75C5\u53F7\u670D\u7684\u5C0F\u5973\u5B69\u3002", "\u80CC\u9762\u5199\u7740\uFF1A\u201C\u7B2C 5 \u53F7\u3002\u5979\u53EB\u5C0F\u6EE1\u3002\u201D"), look("bowl", 2.3, 2.2, 0.5, "\u72D7\u98DF\u76C6\u3002\u4E0A\u9762\u5199\u7740\u201C\u4E2D\u58EB\u201D\u3002", "\u76C6\u662F\u7A7A\u7684\uFF0C\u8214\u5F97\u5F88\u5E72\u51C0\u3002"), look("tape", -0.7, 0.75, 0.5, "\u5F55\u97F3\u5E26\uFF1A\u201C\u2026\u2026\u6211\u7B7E\u4E86\u5B57\u3002\u6BCF\u4E2A\u661F\u671F\u4E8C\u6211\u90FD\u7B7E\u5B57\u3002\u4ED6\u4EEC\u8BF4\u90A3\u53EA\u662F\u8FD0\u836F\u7684\u8F66\u2026\u2026\u201D"), look("uniform", 0.75, -0.95, 0.4, "\u5236\u670D\u53E0\u5728\u6905\u5B50\u4E0A\u3002\u80A9\u7AE0\u88AB\u526A\u4E86\u4E0B\u6765\u3002"), look("north", 2.2, -2.35, 0.5, "\u5367\u5BA4\u95E8\u9501\u7740\u3002\u5E8A\u5355\u4ECE\u95E8\u7F1D\u91CC\u62D6\u51FA\u6765\u4E00\u89D2\u3002"), look("win", -1.7, -2.3, 0.5, "\u7A97\u6237\u9489\u6B7B\u4E86\u3002\u4ECE\u6728\u677F\u7F1D\u91CC\u80FD\u770B\u89C1\u5206\u5C40\u5927\u5385\u7684\u706F\u3002")],
    enemies: [{ id: "d1", kind: "dog", pos: [1.8, -1.6], yaw: 0.6 }]
  },
  chief: {
    name: "\u5C40\u957F\u529E\u516C\u5BA4",
    area: 1,
    amb: "inside",
    surface: "wood",
    map: [10.8, 1.4, 2.3, 1.9],
    bounds: [-3.7, -2.9, 3.7, 2.9],
    cams: [cam("chief1", -0.8, -2.9, 3.7, 2.9), cam("chief2", -3.7, -2.9, 0.6, 2.9)],
    catchers: [[-3.7, -2.9, 3.7, 2.9, 0.01]],
    build(k) {
      box(k, "chief");
      k.ambient("#76785e", "#33241a", 0.76);
      k.lamp(0.6, 2.7, 1, "#ffc080", 26, { shadow: true, spot: [0.6, 0, 0.8], angle: 1.4, dist: 9 });
      k.lamp(-2.4, 2.5, 0.4, "#ffc080", 13, { shadow: true, spot: [-2.4, 0, 0.4], angle: 1.35, dist: 8 });
      k.lamp(0.2, 1.6, -1, "#ffd8a0", 5, { dist: 4 });
      k.lamp(1.7, 2, -2.5, "#9ab4ff", 9, { dist: 6 });
      k.lamp(-1.7, 2, -2.5, "#9ab4ff", 9, { dist: 6 });
    },
    doors: [{ id: "cf1", at: [-3.45, 1.4], r: 0.8, style: "wood", to: { room: "police", pos: [7.4, 1.5], yaw: -H } }],
    items: [{ id: "ch_wind", item: "clockKey", pos: [0.9, 0.4, 1.2], at: [0.1, 1.3], ry: 0.5, scale: 1.5 }, { id: "ch_memo", file: "evidence", pos: [0.38, 0.815, -0.78], at: [0.38, -0.25], ry: 0.3 }, { id: "ch_44", item: "ammo44", n: 3, pos: [1, 0.012, -2.3], at: [1.2, -2.1] }, { id: "ch_spray", item: "spray", pos: [2.9, 6e-3, 1.25], at: [2.7, 1.2] }, { id: "ch_shell", item: "shells", n: 4, pos: [-3.3, 6e-3, -0.9], at: [-3, -0.8] }],
    spots: [look("captain", -1.7, -0.75, 0.55, "\u5C40\u957F\u3002\u95E8\u662F\u4ECE\u91CC\u9762\u53CD\u9501\u7684\u3002", "\u4ED6\u628A\u6700\u540E\u4E00\u9897\u5B50\u5F39\u7559\u5230\u4E86\u6700\u540E\uFF0C\u53EF\u662F\u6CA1\u6709\u7528\u4E0A\u3002"), look("desk", -0.4, -0.35, 0.5, "\u684C\u4E0A\u94FA\u7740\u8F96\u533A\u5730\u56FE\u3002\u5723\u827E\u683C\u5C3C\u4E1D\u533B\u9662\u88AB\u4ED6\u53CD\u590D\u6D82\u9ED1\uFF0C\u7EB8\u90FD\u78E8\u7834\u4E86\u3002"), look("radio", 1.05, -0.35, 0.4, "\u7535\u53F0\u8C03\u5728\u5DDE\u8B66\u5BDF\u5C40\u7684\u9891\u9053\u3002", "\u5BF9\u9762\u6709\u4EBA\u5728\u8BF4\u8BDD\uFF0C\u6BCF\u4E00\u53E5\u90FD\u662F\uFF1A\u201C\u8BF7\u7B49\u5F85\u6307\u793A\u3002\u201D"), look("clock", 2.85, 2.05, 0.5, "\u843D\u5730\u949F\u3002\u8FD9\u4E00\u5EA7\u8FD8\u5728\u8D70\u3002", "\u5927\u5385\u90A3\u5EA7\u8981\u662F\u4E5F\u8D70\u7740\uFF0C\u73B0\u5728\u5927\u6982\u6CA1\u6709\u4EBA\u80FD\u8FDB\u4FA6\u63A2\u5BA4\u3002"), look("door", -3, 0.6, 0.45, "\u95E8\u7684\u5185\u4FA7\u5168\u662F\u6293\u75D5\u3002", "\u4E09\u4E0B\u4E24\u4E0B\u7684\u90A3\u79CD\u6572\u6CD5\uFF0C\u8FD9\u91CC\u6CA1\u6709\u3002\u8FD9\u91CC\u53EA\u6709\u6293\u3002"), look("shelf", 3, 0.1, 0.45, "\u5E74\u5EA6\u6700\u4F73\u5206\u5C40\u3002\u8FDE\u7EED\u4E5D\u5E74\u3002", "\u6700\u540E\u4E00\u5EA7\u5956\u676F\u662F\u7EFF\u9053\u5236\u836F\u6350\u7684\u3002"), look("board", -2.3, 2.3, 0.5, "\u9ED1\u677F\u4E0A\u5199\u7740\uFF1A\u201C\u5468\u4E8C 23:00 \u4E09\u53F7\u6E20 \u2014\u2014 \u522B\u6D3E\u4EBA\u53BB\u201D\u3002", "\u7B7E\u540D\u662F\u4ED6\u81EA\u5DF1\u7684\u3002")],
    enemies: [{ id: "e1", kind: "cop", pos: [2.3, 0.1], yaw: -H }]
  },
  // ------------------------------------------------------------ St. Agnes
  records: {
    name: "\u75C5\u6848\u5BA4",
    area: 2,
    amb: "inside",
    surface: "stone",
    map: [2.2, 2.3, 2.2, 1.7],
    bounds: [-4, -3, 4, 3],
    cams: [cam("records1", 0.2, -3, 4, 3), cam("records2", -4, -0.3, 0.6, 3), cam("records3", -4, -3, 0.6, -0.1)],
    catchers: [[-4, -3, 4, 3, 6e-3]],
    build(k) {
      box(k, "records");
      k.ambient("#7a8a78", "#2a2c28", 0.72);
      tube(k, -1.9, 0.5, 2.6, 22);
      tube(k, 1.7, 0.7, 2.6, 15);
      k.lamp(-2.85, 2.4, -1.2, "#dff4d8", 8, { dist: 5 });
      k.lamp(-1, 2.4, -1.2, "#dff4d8", 6, { dist: 5, flicker: true });
      k.lamp(2.7, 1.3, -0.6, "#60ffb0", 4, { dist: 4 });
    },
    doors: [{ id: "rc1", at: [3.75, 1.5], style: "metal", to: { room: "hospital", pos: [-1.38, -2.4], yaw: 0 } }],
    items: [{ id: "rc_file", file: "transfer", pos: [2.58, 0.775, -0.35], at: [2.55, 0.72], ry: 0.9 }, { id: "rc_crank", item: "crank", pos: [-1.95, 4e-3, -2.45], at: [-1.95, -2.25], ry: 0.7, scale: 1.4 }, { id: "rc_ammo", item: "ammo9", n: 14, pos: [-0.35, 4e-3, -2.5], at: [-0.35, -2.25] }, { id: "rc_blue", item: "herbB", pos: [3.5, 0, -2], at: [3.3, -1.9] }, { id: "rc_44", item: "ammo44", n: 4, pos: [-3.3, 4e-3, 2.65], at: [-3, 2.5] }],
    spots: [look("screen", 2.4, 0.6, 0.5, "\u7F29\u5FAE\u80F6\u7247\u673A\u505C\u5728\u540C\u4E00\u9875\uFF1A\u201C\u8F6C\u9662\u76EE\u7684\u5730\uFF1A\u2014\u2014\u201D", "\u540E\u9762\u662F\u7A7A\u7684\u3002\u56DB\u5341\u4E00\u4EFD\uFF0C\u5168\u662F\u7A7A\u7684\u3002"), look("racks", -1.95, -0.9, 0.45, "A \u5230 H\u3002\u6BCF\u4E00\u4EFD\u75C5\u5386\u90FD\u8584\u5F97\u4E0D\u50CF\u8BDD\u3002", "\u91CC\u9762\u53EA\u6709\u4E00\u5F20\u7B7E\u540D\u9875\u3002"), look("racks2", -0.35, -0.9, 0.45, "S \u5230 Z\u3002V \u90A3\u4E00\u683C\u88AB\u6574\u4E2A\u62BD\u8D70\u4E86\u3002", "\u201C\u6C83\u65AF\uFF0C\u4E39\u5C3C\u5C14\u201D\u2014\u2014\u6807\u7B7E\u8FD8\u5728\u3002"), look("medic", -1.7, 1.2, 0.5, "\u4ED6\u5012\u5728\u4E00\u5730\u7684\u75C5\u5386\u4E0A\u3002", "\u624B\u91CC\u6293\u7740\u7684\u90A3\u4EFD\u5199\u7740\u81EA\u5DF1\u7684\u540D\u5B57\u3002"), look("floors", -3.5, 1.2, 0.5, "\u697C\u5C42\u56FE\u3002\u5730\u4E0B\u4E00\u5C42\u65C1\u8FB9\u6709\u4EBA\u7528\u94C5\u7B14\u8865\u4E86\u4E00\u884C\uFF1A\u201C\u518D\u5F80\u4E0B\uFF0C\u6CF5\u623F\u3002\u901A\u4E09\u53F7\u6E20\u3002\u201D"), look("lied", 3.5, 0.6, 0.45, "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u4ED6\u4EEC\u6492\u8C0E\u201D\u3002"), look("chest", -3.1, 0.45, 0.4, "\u5DE5\u5177\u7BB1\u3002\u76D6\u5B50\u91CC\u8D34\u7740\uFF1A\u201C\u51B7\u67DC\u6447\u628A\u7528\u5B8C\u8BF7\u5F52\u4F4D\u3002\u5B83\u4F1A\u81EA\u5DF1\u6253\u5F00\u7684\u90A3\u51E0\u683C\u9664\u5916\u3002\u201D")],
    enemies: [{ id: "e1", kind: "nurse", pos: [-0.35, -1.3], yaw: 0 }, { id: "e2", kind: "crawler", pos: [0.6, 1.9], yaw: H }]
  },
  // ------------------------------------------------------------ below
  pump: {
    name: "\u6CF5\u623F",
    area: 3,
    amb: "inside",
    surface: "wet",
    map: [8.2, 7.3, 2.2, 1.4],
    bounds: [-3.8, -2.8, 3.8, 2.8],
    cams: [cam("pump1", -3.8, -2.8, 0.8, 2.8), cam("pump2", 0, -2.8, 3.8, 2.8)],
    catchers: [[-3.8, -2.8, 3.8, 2.8, 6e-3]],
    build(k) {
      box(k, "pump");
      k.ambient("#66746c", "#28241a", 0.72);
      k.lamp(-0.9, 3, 0.2, "#ffc070", 26, { shadow: true, spot: [-0.9, 0, 0.2], angle: 1.4, dist: 9 });
      k.lamp(2.2, 3, 0.2, "#ffc070", 20, { shadow: true, spot: [2.2, 0, 0.2], angle: 1.4, dist: 9 });
      k.lamp(0.2, 2.2, -2.5, "#ff2c1c", 5, { dist: 5 });
      k.lamp(-3.2, 2.6, 2.2, "#88a8ff", 7, { dist: 6 });
    },
    doors: [{ id: "pu1", at: [-2.3, -2.5], style: "metal", to: { room: "tunnel", pos: [-1, 0.85], yaw: PI } }, { id: "pu2", at: [3.5, -1.3], style: "stairs", bolt: "hatch", boltMsg: ["\u94C1\u68AF\u901A\u5230\u4E00\u4E2A\u4E95\u53E3\u3002\u95E8\u95E9\u9508\u6B7B\u4E86\uFF0C\u4F60\u7528\u80A9\u8180\u9876\u4E86\u4E09\u4E0B\uFF0C\u5B83\u624D\u8BA9\u5F00\u3002", "\u4E0A\u9762\u662F\u65C5\u9986\u5E95\u4E0B\u7684\u65E7\u8857\u3002\u4EE5\u540E\u53EF\u4EE5\u4ECE\u8FD9\u91CC\u6284\u8FD1\u8DEF\u3002"], to: { room: "under", pos: [4.7, 4.3], yaw: PI } }],
    items: [{ id: "pu_wheel", item: "valveWheel", pos: [-0.75, 0.02, 1.95], at: [-0.75, 1.75], ry: 0.4, scale: 1.1 }, { id: "pu_44", item: "ammo44", n: 3, pos: [3.3, 4e-3, 1.1], at: [3, 1] }, { id: "pu_green", item: "herbG", pos: [-3.4, 0, -2.3], at: [-3.2, -2.1] }, { id: "pu_shell", item: "shells", n: 6, pos: [0.8, 4e-3, -2.55], at: [0.8, -2.45] }],
    spots: [look("bench", -3, 1.3, 0.55, "\u5899\u4E0A\u6709\u4E09\u4E2A\u6302\u624B\u8F6E\u7684\u94A9\u5B50\u3002\u7EA2\u8272\u548C\u767D\u8272\u7684\u8FD8\u5728\u3002", "\u4E2D\u95F4\u90A3\u53EA\u7A7A\u7740\uFF0C\u4E0B\u9762\u5199\u7740\u201C\u9EC4\u2014\u2014\u501F\u7ED9\u4E09\u53F7\u6E20\uFF0C\u8BB0\u5F97\u8FD8\uFF01\u201D"), look("board", 2.1, -2.1, 0.55, "\u63A7\u5236\u677F\u3002\u4E09\u53EA\u538B\u529B\u8868\uFF0C\u4E09\u79CD\u8BF4\u6CD5\u3002", "\u7EA2\u706F\u65C1\u8FB9\u5199\u7740\uFF1A\u201C\u6C60\u5B50\u6EE1\u4E86\u3002\u5B83\u4E5F\u9971\u4E86\u3002\u201D"), look("hazmat", 0.4, 1.1, 0.45, "\u7EFF\u9053\u7684\u9632\u62A4\u670D\u3002\u4ED6\u662F\u4ECE\u6C34\u6C9F\u91CC\u722C\u4E0A\u6765\u7684\u3002", "\u624B\u5957\u4E0A\u6709\u9EC4\u8272\u7684\u6F06\u3002"), look("worker", 3, 0.35, 0.45, "\u7EF4\u4FEE\u5DE5\u5750\u7740\u7761\u7740\u4E86\u3002", "\u2026\u2026\u4E0D\u662F\u7761\u7740\u4E86\u3002"), look("water", 1.55, 0.3, 0.4, "\u683C\u6805\u4E0B\u9762\u7684\u6C34\u5728\u5F80\u4E0A\u9876\u3002\u4E00\u4E0B\uFF0C\u4E00\u4E0B\uFF0C\u50CF\u5FC3\u8DF3\u3002"), look("down", 3.4, -0.4, 0.4, "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u5B83\u5728\u4E0B\u9762\u201D\uFF0C\u7BAD\u5934\u671D\u7740\u5730\u677F\u3002")],
    enemies: [{ id: "e1", kind: "worker", pos: [2.4, 0.6], yaw: -H }, { id: "e2", kind: "crawler", pos: [-2.9, 0.2], yaw: 0 }]
  }
};

// ../../../../../home/user/machine_vision-test/game/web/src/rooms_city.js
var ORDER = "RLY";
var VALVES = { L: "\u5DE6\u8FB9\u7684\u7EA2\u8272\u9600\u95E8", Y: "\u4E2D\u95F4\u7684\u9EC4\u8272\u9600\u95E8", R: "\u53F3\u8FB9\u7684\u7EA2\u8272\u9600\u95E8" };
var valve = (c, x) => ({ id: "valve" + c, at: [x, -4], r: 0.6, run: async (g) => {
  if (g.flag("drain")) return g.ui.say(["\u95F8\u95E8\u5DF2\u7ECF\u5347\u8D77\u6765\u4E86\u3002"]);
  if (c === "Y" && !g.flag("wheel")) {
    if (!g.has("valveWheel")) return g.ui.say(["\u9EC4\u8272\u9600\u95E8\u6CA1\u6709\u624B\u8F6E\uFF0C\u53EA\u5269\u4E00\u6839\u65B9\u5F62\u7684\u8F74\u3002", "\u65C1\u8FB9\u7684\u724C\u5B50\uFF1A\u201C\u5907\u4EF6\u5728\u6CF5\u623F\u3002\u6CF5\u623F\u8D70\u68C0\u4FEE\u96A7\u9053\uFF0C\u94A5\u5319\u6302\u5728\u6E20\u8FB9\u3002\u201D"]);
    if (await g.ui.choice("\u628A\u624B\u8F6E\u88C5\u4E0A\u53BB\uFF1F", ["\u88C5\u4E0A", "\u7B97\u4E86"]) !== 0) return;
    g.take("valveWheel");
    g.setFlag("wheel");
    g.audio.play("unlock");
    await g.ui.say(["\u624B\u8F6E\u4E25\u4E1D\u5408\u7F1D\u3002"]);
  }
  if (await g.ui.choice(`\u8F6C\u52A8${VALVES[c]}\uFF1F`, ["\u8F6C\u52A8", "\u7B97\u4E86"]) !== 0) return;
  const s = (g.s.flags.valves ?? "") + c;
  g.audio.play("unlock");
  g.audio.play("door");
  if (!ORDER.startsWith(s)) {
    g.s.flags.valves = "";
    g.audio.play("deny");
    return g.ui.say(["\u6C34\u7BA1\u5267\u70C8\u5730\u6296\u4E86\u51E0\u4E0B\uFF0C\u538B\u529B\u8868\u7684\u6307\u9488\u6389\u56DE\u96F6\u3002", "\u987A\u5E8F\u4E0D\u5BF9\uFF0C\u5F97\u4ECE\u5934\u6765\u3002"]);
  }
  g.s.flags.valves = s;
  if (s !== ORDER) return g.ui.say(["\u9600\u95E8\u8F6C\u52A8\u4E86\u3002\u6C34\u58F0\u53D8\u4E86\u4E00\u70B9\u3002"]);
  g.setFlag("drain");
  g.audio.play("power");
  g.shake(0.4);
  await g.ui.say(["\u811A\u4E0B\u4F20\u6765\u6C89\u91CD\u7684\u9707\u52A8\uFF0C\u6C34\u4F4D\u5F00\u59CB\u4E0B\u964D\u3002", "\u901A\u5F80\u6C89\u6DC0\u6C60\u7684\u68C0\u4FEE\u95E8\u5F39\u5F00\u4E86\u3002"]);
} });
var CITY = {
  garage: {
    name: "\u5730\u4E0B\u505C\u8F66\u573A P2",
    area: 1,
    amb: "inside",
    surface: "stone",
    map: [0.4, 10, 4.6, 2.6],
    bounds: [-8, -5.6, 8, 5.2],
    cams: [{ plate: "garage1", zone: [-8, -5.6, 0.6, 5.2] }, { plate: "garage2", zone: [-0.4, -5.6, 8, 5.2] }, { plate: "garage3" }, { plate: "garage4" }],
    catchers: [[-8, -5.6, 8, 5.2, 6e-3]],
    build(k) {
      for (const x of [-4.6, 0, 4.6]) k.solid(x, -0.9, 0.56, 0.56, 3);
      k.solid(-3.45, -3.55, 1.85, 4.5, 1.3, 4 * D);
      k.solid(1.15, 0.35, 1.85, 4.5, 1.3, 28 * D);
      k.solid(2.45, -3.75, 1.85, 4.4, 1.3, -4 * D);
      k.solid(5.75, -3.65, 1.9, 4.3, 1.4, 4 * D);
      solids(k, [[-1.9, -2, 0.6, 0.5, 0.4], [-7.55, 1.05, 0.7, 0.6, 0.8], [-5.7, 3, 0.45, 1.4, 1, -28 * D], [-4.3, 3.9, 1.4, 0.45, 1, 15 * D], [-7.3, 4.45, 0.7, 0.9, 0.8], [7.45, 4.6, 0.7, 0.7, 0.9], [-7.3, -4.9, 0.7, 0.7, 0.5], [7.3, -5.1, 0.6, 0.6, 0.6], [4.35, 3.35, 1.7, 0.5, 0.3, 45 * D], [6.95, 2.4, 0.4, 0.4, 0.3]]);
      k.ambient("#75806f", "#2a2a24", 0.62);
      k.lamp(-5.6, 2.6, 0.9, "#d8f0c8", 26, { shadow: true, spot: [-5.6, 0, 0.9], angle: 1.4, dist: 11 });
      k.lamp(4.9, 2.6, 1.2, "#d8f0c8", 24, { shadow: true, spot: [4.9, 0, 1.2], angle: 1.4, dist: 11 });
      k.lamp(-3.4, 2.5, -3.4, "#c8e0c0", 8, { dist: 7 });
      k.lamp(-0.6, 0.9, -1.8, "#ffd29a", 7, { dist: 5 });
      k.lamp(8.4, 2.2, -3.2, "#7a9cff", 9, { dist: 7 });
      k.lamp(-0.9, 3, 0.4, "#88a8ff", 5, { dist: 6 });
    },
    doors: [
      { id: "g1", at: [-7.7, -1.2], style: "metal", to: { room: "under", pos: [7, -0.4], yaw: -H } },
      { id: "g2", at: [-5.4, -5.3], style: "metal", to: { room: "astair", pos: [-1.4, 2.4], yaw: PI } },
      { id: "g3", at: [7.7, 2.75], r: 0.8, style: "metal", flag: "never", lockMsg: ["\u7D27\u6025\u51FA\u53E3\u3002\u63A8\u5F00\u4E00\u6761\u7F1D\u5C31\u63A8\u4E0D\u52A8\u4E86\uFF0C\u5916\u9762\u5168\u662F\u584C\u4E0B\u6765\u7684\u7816\u3002", "\u95E8\u7F1D\u91CC\u4F38\u8FDB\u6765\u4E00\u53EA\u624B\u5957\uFF0C\u7A7A\u7684\u3002"] },
      { id: "g4", at: [7.6, -3.4], r: 0.8, style: "metal", key: "boltCutter", lockMsg: ["\u51FA\u8F66\u5761\u9053\u7684\u94C1\u6805\u680F\u88AB\u94C1\u94FE\u7F20\u4E86\u4E09\u5708\u3002\u6CA1\u6709\u5DE5\u5177\u5F04\u4E0D\u5F00\u3002"], useMsg: "\u7528\u65AD\u7EBF\u94B3\u526A\u65AD\u4E86\u5761\u9053\u6805\u680F\u4E0A\u7684\u94C1\u94FE\u3002", to: { room: "tramhill", pos: [-3.8, 10.4], yaw: H } }
    ],
    items: [{ id: "g_shell", item: "shells", n: 6, pos: [-6.6, 0, 1.55], at: [-6.6, 1.5] }, { id: "g_ammo", item: "ammo9", n: 10, pos: [-1.4, 0, -2.6], at: [-1.3, -2.6] }, { id: "g_herb", item: "herbG", pos: [6.7, 0, 4.7], at: [6.6, 4.4] }],
    spots: [{ id: "mom", at: [-2, -4.9], r: 0.8, run: say("\u5899\u4E0A\u7528\u7C89\u7B14\u5199\u7740\uFF1A\u201C\u5988\u5988\uFF0C\u6211\u4EEC\u53BB\u516C\u56ED\u4E86\u3002\u201D", "\u540E\u5907\u7BB1\u655E\u7740\uFF0C\u8F66\u95E8\u4E5F\u655E\u7740\u3002\u5C0F\u5B69\u7684\u978B\u6389\u4E86\u4E00\u53EA\u3002") }, { id: "red", at: [-0.4, 1.6], r: 0.7, run: say("\u8F66\u5934\u649E\u5728 B \u67F1\u4E0A\uFF0C\u5927\u706F\u8FD8\u4EAE\u7740\u3002", "\u53F8\u673A\u722C\u51FA\u6765\u4E86\u51E0\u6B65\u3002") }, { id: "burnt", at: [3.9, -2.2], r: 0.6, run: say("\u70E7\u5F97\u53EA\u5269\u8F66\u67B6\u3002\u8F66\u95E8\u662F\u4ECE\u91CC\u9762\u9501\u4E0A\u7684\u3002") }, { id: "cop", at: [-6.9, 1], r: 0.6, run: say("\u4E00\u540D\u5DE1\u8B66\uFF0C\u80CC\u9760\u7740\u5899\u3002\u811A\u8FB9\u5168\u662F\u5F39\u58F3\u3002", "\u6700\u540E\u4E00\u53D1\u4ED6\u7559\u7ED9\u4E86\u81EA\u5DF1\u3002") }, look("lift", -6.4, 4.4, 0.5, "\u5899\u4E0A\u5237\u7740\uFF1A\u201C\u88AB\u54AC\u7684\u4EBA\u8D70\u8FD9\u8FB9 \u2192\u201D\u3002\u7BAD\u5934\u6307\u7740\u7D27\u6025\u51FA\u53E3\u3002\u51FA\u53E3\u5916\u9762\u584C\u4E86\u3002"), look("van", 5.9, -1.2, 0.6, "\u201C\u5723\u827E\u683C\u5C3C\u4E1D\u793E\u533A\u9001\u9910\u201D\uFF0C2 \u53F7\u8F66\u3002\u8FD9\u662F\u4F60\u5F00\u7684\u8F66\u3002", "\u9A7E\u9A76\u5EA7\u5E95\u4E0B\u8FD8\u6709\u4F60\u7684\u4FDD\u6E29\u676F\u3002\u540E\u8F66\u53A2\u91CC\u6CA1\u6709\u996D\u76D2\uFF0C\u53EA\u6709\u4E00\u6392\u56FA\u5B9A\u5E26\u3002"), look("pillar", -0.3, 0.25, 0.5, "\u67F1\u5B50\u4E0A\u8D34\u7740\u5BFB\u72D7\u542F\u4E8B\u3002\u7167\u7247\u91CC\u7684\u72D7\u5728\u7B11\u3002"), look("ramp", 7.2, -1.9, 0.6, "\u5761\u9053\u4E0A\u6709\u5F88\u591A\u811A\u5370\uFF0C\u5168\u662F\u5F80\u5916\u8D70\u7684\u3002", "\u53EA\u6709\u4E00\u4E32\u662F\u5F80\u56DE\u8D70\u7684\uFF0C\u5149\u7740\u811A\u3002")],
    enemies: [{ id: "e1", kind: "shambler", pos: [-2.4, 2.4], yaw: -H }, { id: "e2", kind: "crawler", pos: [4.2, -2.6], yaw: 0 }, { id: "e3", kind: "dog", pos: [6.1, 0.4], yaw: PI, mode: "eat" }]
  },
  apartment: {
    name: "304 \u5BA4",
    safe: true,
    area: 1,
    amb: "inside",
    surface: "wood",
    map: [2.4, 6.3, 2.4, 1.6],
    bounds: [-4.2, -2.9, 4.2, 2.9],
    cams: [{ plate: "apartment1", zone: [-4.2, -2.9, 0.9, 2.9] }, { plate: "apartment2", zone: [0.2, -2.9, 4.2, 2.9] }],
    catchers: [[-4.2, -2.9, 4.2, 2.9, 6e-3]],
    build(k) {
      solids(k, [[-0.35, 0.35, 1.5, 0.95, 0.85], [-1.42, 0.4, 0.6, 0.55, 1.2], [-0.3, -0.5, 0.5, 0.5, 0.9], [0.85, 0.75, 0.75, 0.6, 0.5], [-3.55, -2.45, 0.9, 0.6, 1.6], [-3.62, -1.62, 0.75, 0.6, 1], [-3.75, 1.25, 0.75, 1.7, 0.8], [0.05, 2.5, 1, 0.6, 1.8], [3.86, -1, 0.68, 0.6, 0.9], [3.86, 0.55, 0.7, 2.15, 0.9], [3.75, 2.25, 0.8, 0.7, 1.6], [3.1, 2.5, 0.35, 0.6, 1.6], [2.1, 2.52, 1, 0.6, 0.5], [1.25, -2.5, 0.6, 0.55, 0.6], [1.95, -2.55, 0.5, 0.45, 0.4]]);
      k.ambient("#6f6a5c", "#2c2018", 0.6);
      k.lamp(-0.35, 2, 0.35, "#ffbe7a", 16, { shadow: true, spot: [-0.35, 0, 0.35], angle: 1.4, dist: 8 });
      k.lamp(-0.4, 1.3, 0.3, "#ff9a48", 4, { dist: 5, flicker: true });
      k.lamp(-3.2, 0.9, -1.3, "#9ab8ff", 4, { dist: 4, flicker: true });
      k.lamp(-1.9, 1.5, -1.6, "#7a9cff", 6, { dist: 5 });
      k.lamp(2.2, 2.2, 1.2, "#dfe8ff", 7, { dist: 6 });
      k.lamp(2.7, 2, -1.7, "#ffc084", 6, { dist: 5 });
    },
    doors: [{ id: "a1", at: [-1.4, 2.65], to: { room: "astair", pos: [0.15, -2.35], yaw: 0 } }],
    items: [{ id: "a_bolt", item: "boltCutter", pos: [3.82, 0.9, -0.12], at: [3.2, -0.12], ry: H, scale: 1 }, { id: "a_note", file: "mother", pos: [0.22, 0.88, 0.18], at: [0.75, -0.05], ry: 0.4 }, { id: "a_spray", item: "spray", pos: [3.8, 0.895, 0.98], at: [3.2, 0.95] }, { id: "a_ribbon", item: "ribbon", n: 2, pos: [3.62, 0.895, 1.55], at: [3.2, 1.5], scale: 1.6 }],
    spots: [
      type([3.2, 1.35], 0.5),
      chest([2.1, 1.9], 0.6),
      { id: "bath", at: [3.25, -2.45], r: 0.6, run: async (g) => g.ui.say(g.flag("mom") ? ["\u6D74\u5BA4\u91CC\u7A7A\u4E86\u3002\u95E8\u677F\u5185\u4FA7\u5168\u662F\u6293\u75D5\u3002"] : ["\u6D74\u5BA4\u95E8\u4ECE\u5916\u9762\u9489\u6B7B\u4E86\u56DB\u5757\u6728\u677F\u3002", "\u91CC\u9762\u6709\u4EBA\u5728\u54FC\u6B4C\u3002"]) },
      { id: "dad", at: [-1.6, -0.1], r: 0.5, run: say("\u4ED6\u5750\u5728\u81EA\u5DF1\u7684\u4F4D\u7F6E\u4E0A\uFF0C\u76D8\u5B50\u91CC\u7684\u4E1C\u897F\u4E00\u53E3\u6CA1\u52A8\u3002", "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u5BF9\u4E0D\u8D77\uFF0C\u5B89\u5A1C\u3002\u201D") },
      { id: "tv", at: [-2.9, -1.3], r: 0.6, run: say("\u6CA1\u6709\u4FE1\u53F7\u3002\u7535\u89C6\u4E00\u76F4\u6CA1\u6709\u4EBA\u5173\u3002") },
      { id: "kid", at: [-3, 1.9], r: 0.6, run: say("\u5B69\u5B50\u7684\u753B\u3002\u7B2C\u4E00\u5F20\u662F\u5168\u5BB6\u56DB\u4E2A\u4EBA\u3002", "\u6700\u540E\u4E00\u5F20\u4E0A\uFF0C\u5988\u5988\u6D82\u6210\u4E86\u7EA2\u8272\u3002") },
      look("plates", 0.55, 0.9, 0.65, "\u684C\u4E0A\u6446\u7740\u4E09\u53EA\u76D8\u5B50\uFF0C\u4E09\u526F\u5200\u53C9\u3002", "\u7B2C\u56DB\u628A\u6905\u5B50\u7FFB\u8FC7\u6765\uFF0C\u6263\u5728\u684C\u5B50\u5E95\u4E0B\u3002"),
      look("fridge", 3.2, 2.2, 0.72, "\u51B0\u7BB1\u4E0A\u8D34\u7740\u8BFE\u7A0B\u8868\u3002\u661F\u671F\u4E8C\u753B\u7740\u4E00\u4E2A\u7EA2\u5708\uFF1A\u201C\u5988\u5988\u590D\u67E5\u201D\u3002", "\u5723\u827E\u683C\u5C3C\u4E1D\uFF0CC \u75C5\u533A\u3002"),
      look("win", -2, -2.3, 0.5, "\u7A97\u6237\u4ECE\u91CC\u9762\u7528\u80F6\u5E26\u8D34\u4E86\u4E2A\u53C9\u3002", "\u8857\u5BF9\u9762\u4E09\u697C\uFF0C\u6709\u4E2A\u4EBA\u7AD9\u7740\u4E0D\u52A8\uFF0C\u4E00\u76F4\u671D\u8FD9\u8FB9\u770B\u3002")
    ],
    enemies: [{ id: "mom", kind: "shambler", pos: [3.25, -2.2], yaw: 0, hidden: true }],
    onTake: async (g, it) => {
      if (it.id !== "a_bolt" || g.flag("mom")) return;
      g.setFlag("mom");
      g.audio.play("slam");
      g.shake(0.4);
      await g.ui.say(["\u54FC\u6B4C\u7684\u58F0\u97F3\u505C\u4E86\u3002", "\u6728\u677F\u4ECE\u91CC\u9762\u88AB\u649E\u65AD\u4E86\u3002"]);
      g.spawn("mom");
      g.audio.play("groan");
    }
  },
  hospital: {
    name: "\u5723\u827E\u683C\u5C3C\u4E1D\u533B\u9662 \u6025\u8BCA",
    area: 2,
    amb: "inside",
    surface: "stone",
    map: [2, 4.2, 3.4, 1.9],
    bounds: [-6, -3.2, 6, 3.2],
    cams: [{ plate: "hospital1", zone: [-6, -3.2, 0.9, 3.2] }, { plate: "hospital2", zone: [-0.2, -3.2, 6, 3.2] }, { plate: "hospital3" }],
    catchers: [[-6, -3.2, 6, 3.2, 6e-3]],
    build(k) {
      solids(k, [[-4.35, -1.75, 2.75, 0.85, 1.05], [-2.75, -1.75, 0.5, 0.6, 0.8], [0.35, -2.1, 0.95, 2, 0.7], [2.35, -2.1, 0.95, 2, 0.7], [3, -2.9, 0.45, 0.45, 1.3], [5.35, -0.85, 0.5, 1.9, 1], [4.75, -2.45, 0.8, 0.6, 0.5], [-1.9, 0.15, 2, 0.9, 0.7, -16 * D], [0.67, 2.45, 2.6, 1.6, 0.3], [2.65, 2.45, 1.7, 0.9, 0.4], [-5.65, 1.1, 0.6, 1.8, 0.8], [-3.3, 1.75, 0.8, 0.7, 0.6], [4.9, 2.35, 0.8, 0.8, 0.9], [-5.6, -0.35, 0.5, 0.5, 0.5], [-0.42, -2.75, 0.3, 0.3, 1.6]]);
      k.ambient("#7c8a7c", "#2c302a", 0.7);
      k.lamp(-4.2, 2.6, 0.4, "#dff4d8", 24, { shadow: true, spot: [-4.2, 0, 0.4], angle: 1.4, dist: 9 });
      k.lamp(1.9, 2.6, 0.4, "#dff4d8", 11, { shadow: true, spot: [1.9, 0, 0.4], angle: 1.4, dist: 9 });
      k.lamp(4.6, 2.4, 0.6, "#cfe4cc", 5, { dist: 5, flicker: true });
      k.lamp(5.7, 2.3, 0.1, "#ff2a1c", 9, { dist: 6 });
      k.lamp(-4.4, 2, -2.4, "#ffc284", 6, { dist: 5 });
    },
    doors: [
      { id: "ho1", at: [-4, 2.95], r: 0.8, style: "metal", to: { room: "atrium", pos: [-5.9, 3.2], yaw: H } },
      { id: "ho3", at: [-1.38, -2.95], style: "metal", key: "recordsKey", lockMsg: "\u75C5\u6848\u5BA4\u3002\u95E8\u9501\u7740\u3002\u7A97\u53E3\u4E0A\u8D34\u7740\uFF1A\u201C\u67E5\u8BE2\u75C5\u5386\u8BF7\u5230\u4E09\u697C\u62A4\u58EB\u7AD9\u53D6\u94A5\u5319\u201D\u3002", to: { room: "records", pos: [3.3, 1.5], yaw: -H } },
      { id: "h2w", at: [5.6, 1.2], r: 0.75, style: "metal", key: "boltCutter", lockMsg: "C \u75C5\u533A\u3002\u95E8\u628A\u624B\u4E0A\u7F20\u7740\u94C1\u94FE\uFF0C\u662F\u4ECE\u5916\u9762\u9501\u7684\u3002\u95E8\u4E0A\u5199\u7740\uFF1A\u201C\u522B\u5F00\u95E8\u3002\u5B83\u4EEC\u542C\u5F97\u89C1\u3002\u201D", useMsg: "\u7528\u65AD\u7EBF\u94B3\u526A\u65AD\u4E86 C \u75C5\u533A\u95E8\u4E0A\u7684\u94C1\u94FE\u3002", onUnlock: async (g) => {
        g.setFlag("ward");
        g.audio.play("slam");
        g.shake(0.5);
        await g.ui.say(["\u94C1\u94FE\u8FD8\u6CA1\u843D\u5730\uFF0C\u95E8\u5C31\u4ECE\u91CC\u9762\u88AB\u649E\u5F00\u4E86\u3002"]);
        g.audio.play("scream");
        g.spawn("r1");
      }, to: { room: "hstair", pos: [-1.5, 2.5], yaw: PI } }
    ],
    items: [{ id: "m_red", item: "herbR", pos: [-3.75, 1.065, -1.52], at: [-3.7, -1] }, { id: "m_log", file: "triage", pos: [-4.85, 1.065, -1.55], at: [-4.8, -1] }, { id: "m_blue", item: "herbB", pos: [-5.5, 0, 2.7], at: [-5.3, 2.5] }, { id: "m_spray", item: "spray", pos: [3, 1.06, -2.85], at: [3.2, -2.3] }, { id: "m_ammo", item: "ammo9", n: 15, pos: [3.9, 0, 2.7], at: [3.9, 2.6] }],
    spots: [{ id: "medic", at: [-2.75, -1.1], r: 0.45, run: say("\u5206\u8BCA\u533B\u751F\u3002\u80F8\u724C\u88AB\u626F\u6389\u4E86\u4E00\u534A\u3002", "\u5979\u628A\u675F\u7F1A\u5E26\u7CFB\u5728\u4E86\u81EA\u5DF1\u624B\u8155\u4E0A\u3002") }, { id: "bags", at: [0.6, 1.4], r: 0.7, run: say("\u8D70\u5ECA\u5F53\u6210\u4E86\u505C\u5C38\u95F4\u3002\u6709\u4E00\u4E2A\u888B\u5B50\u7684\u62C9\u94FE\u662F\u4ECE\u91CC\u9762\u62C9\u5F00\u7684\u3002") }, { id: "bed", at: [0.35, -0.9], r: 0.5, run: say("\u75C5\u4EBA\u88AB\u7ED1\u5728\u5E8A\u4E0A\u3002\u7ED1\u5F97\u5F88\u7D27\u3002") }, look("desk", -4.6, -1, 0.45, "\u53EB\u53F7\u673A\u505C\u5728 0413\u3002\u53D6\u53F7\u7EB8\u62D6\u4E86\u4E00\u5730\u3002"), look("chairs", -5.2, 0.6, 0.5, "\u5019\u8BCA\u533A\u3002\u6BCF\u628A\u6905\u5B50\u5E95\u4E0B\u90FD\u6709\u4E00\u644A\u5E72\u6389\u7684\u8840\u3002", "\u4ED6\u4EEC\u6392\u4E86\u5F88\u4E45\u7684\u961F\u3002"), look("shutter", 4.7, -1.6, 0.5, "\u836F\u54C1\u63A8\u8F66\u88AB\u7FFB\u8FC7\u4E86\u3002\u9547\u9759\u5242\u4E00\u652F\u4E0D\u5269\u3002"), look("sign", 2.6, 1.6, 0.5, "\u5899\u4E0A\u7684\u6307\u793A\u724C\uFF1A\u201CC \u75C5\u533A / \u624B\u672F\u5BA4 / \u505C\u5C38\u95F4 \u2192\u201D", "\u6709\u4EBA\u5728\u201C\u505C\u5C38\u95F4\u201D\u4E0B\u9762\u753B\u4E86\u4E24\u6761\u7EBF\u3002")],
    enemies: [{ id: "e1", kind: "shambler", pos: [-0.6, 1.1], yaw: -H }, { id: "e2", kind: "bloater", pos: [3.6, 0.3], yaw: PI }, { id: "r1", kind: "runner", pos: [5.2, 1.2], yaw: -H, hidden: true }]
  },
  park: {
    name: "\u5965\u5C14\u5FB7\u516C\u56ED",
    area: 3,
    amb: "street",
    surface: "stone",
    map: [2.3, 1.6, 3.8, 2.5],
    bounds: [-6.7, -7.6, 8.5, 4.4],
    cams: [{ plate: "park1", zone: [-6.7, -7.6, 1.6, 4.4] }, { plate: "park2", zone: [0.6, -7.6, 8.5, 4.4] }, { plate: "park3" }],
    catchers: [[-6.7, -7.6, 8.5, 4.4, 0.02]],
    build(k) {
      for (const a of [0, 45, 90, 135]) k.solid(0, -0.9, 3.2, 1.3, 0.45, a * D);
      k.solid(0, -0.9, 0.7, 0.7, 2.6);
      for (let i = 0; i < 9; i++) if (i !== 2) k.solid(-5.9 + i % 5 * 1.32, -4.2 - (i / 5 | 0) * 2.35, 0.8, 1.7, 0.3);
      else k.solid(-3.26, -4.3, 0.8, 1.5, 0.2);
      solids(k, [[1.15, -5, 1.2, 1.6, 0.6], [1.8, -4.3, 0.6, 0.7, 0.8], [3.1, -5.8, 1.9, 1.9, 0.4], [-6.35, 0.35, 0.25, 0.25, 3], [3.6, 2.6, 0.25, 0.25, 3], [3.4, -3.6, 0.25, 0.25, 3], [-3.6, 3, 1.9, 0.7, 0.9, -4 * D], [3.05, 1.35, 1.9, 0.7, 0.9, 30 * D], [-2.35, 3.1, 0.5, 0.5, 0.8], [0.8, 4.4, 1.4, 0.4, 1], [2.7, 4.6, 1.4, 0.4, 1], [6.6, -0.6, 3.4, 1.3, 2, 18 * D], [6.9, -6.4, 2.9, 3.2, 1, -8 * D], [-7, -2, 0.9, 0.6, 3]]);
      k.ambient("#5a6a88", "#33261c", 0.95);
      k.lamp(-6.35, 2.9, 0.35, "#ffb060", 34, { dist: 12 });
      k.lamp(0, 0.6, 1.1, "#ff8a38", 6, { dist: 4, flicker: true });
      k.lamp(5.3, 3.1, -4.2, "#ffc890", 14, { dist: 7 });
      k.lamp(-9, 5, -9, "#ff6a28", 40, { dist: 18 });
      k.lamp(6.7, 2.4, -3.6, "#dfe8ff", 5, { dist: 5 });
      k.lamp(0.5, 7, 2, "#8fa6d8", 34, { shadow: true, spot: [0.5, 0, -1.5], angle: 1.1, dist: 16 });
    },
    doors: [{ id: "p1", at: [-6.4, 1.4], r: 0.8, style: "metal", to: { room: "viaduct", pos: [4.4, 6.4], yaw: -H } }, { id: "p3", at: [-0.9, 4.15], r: 0.7, style: "metal", bolt: "parkgate", boltMsg: ["\u95E8\u95E9\u51BB\u5F97\u53D1\u9ECF\u3002\u4F60\u7528\u4E24\u53EA\u624B\u624D\u62D4\u5F00\u3002", "\u5916\u9762\u662F\u6D77\u5173\u5E7F\u573A\u3002\u6B63\u95E8\u8FD8\u5F00\u7740\uFF1A\u60F3\u56DE\u533B\u9662\uFF0C\u53EF\u4EE5\u518D\u8D70\u4E00\u904D\u6D77\u5173\u5BAB\u3002"], to: { room: "plaza", pos: [12.2, 0.1], yaw: -H } }, { id: "p2", at: [6.55, -4.4], r: 0.8, style: "metal", to: { room: "subway", pos: [-9.4, 2.1], yaw: H } }],
    items: [{ id: "p_note", file: "digger", pos: [2, 0.02, -3.6], at: [2, -3.4], ry: 0.5 }, { id: "p_herb", item: "herbG", pos: [-1.6, 0.02, 2.2], at: [-1.6, 2.1] }, { id: "p_red", item: "herbR", pos: [5.3, 0.02, 1.5], at: [5.2, 1.4] }, { id: "p_shell", item: "shells", n: 8, pos: [4.2, 0.02, -1.6], at: [4.2, -1.6] }],
    spots: [{ id: "grave", at: [-3.26, -3.1], r: 0.7, run: say("\u8FD9\u4E2A\u5751\u662F\u4ECE\u91CC\u9762\u5228\u5F00\u7684\u3002", "\u5341\u5B57\u67B6\u4E0A\u5199\u7740\uFF1A\u201C\u6C64\u59C6\u201D\u3002") }, { id: "names", at: [0, 1], r: 0.8, run: say("\u55B7\u6CC9\u8FB9\u4E0A\u6446\u6EE1\u4E86\u7167\u7247\u548C\u8721\u70DB\u3002", "\u8FD8\u6709\u51E0\u652F\u662F\u521A\u521A\u70B9\u4E0A\u7684\u3002") }, { id: "bench", at: [-3.7, 2.3], r: 0.6, run: say("\u5979\u5750\u5728\u8FD9\u91CC\uFF0C\u9762\u671D\u90A3\u6392\u575F\u3002", "\u624B\u91CC\u6525\u7740\u4E00\u5F20\u5B57\u6761\uFF1A\u201C\u5988\u5988\uFF0C\u6211\u4EEC\u5728\u516C\u56ED\u7B49\u4F60\u3002\u201D") }, { id: "line", at: [1.2, 3.8], r: 0.5, run: say("\u9694\u79BB\u7EBF\u3002\u724C\u5B50\u4E0A\u5199\u7740\u201C\u7981\u6B62\u901A\u884C\u201D\uFF0C\u5B57\u671D\u7740\u91CC\u9762\u3002") }, look("statue", 1.6, -3.4, 0.5, "\u6316\u6398\u673A\u7684\u94F2\u6597\u91CC\u5168\u662F\u6CE5\uFF0C\u548C\u51E0\u53EA\u978B\u3002"), look("gate", -1.8, 3.9, 0.45, "\u94C1\u95E8\u5185\u4FA7\u6302\u6EE1\u4E86\u4E1D\u5E26\u3002\u6BCF\u4E00\u6761\u4E0A\u90FD\u5199\u7740\u4E00\u4E2A\u540D\u5B57\u3002", "\u95E8\u95E9\u5728\u8FD9\u4E00\u8FB9\u3002"), look("truck", 5, -0.2, 0.7, "\u5E02\u653F\u5361\u8F66\u3002\u8F66\u6597\u7684\u5E06\u5E03\u4E0B\u9762\u4F38\u51FA\u6765\u4E00\u53EA\u624B\u3002", "\u624B\u8155\u4E0A\u6709\u533B\u9662\u7684\u8155\u5E26\u3002"), look("stairs", 5.6, -5.3, 0.85, "\u5730\u94C1\u5165\u53E3\u7684\u706F\u8FD8\u4EAE\u7740\u3002", "\u4E0B\u9762\u4F20\u6765\u5F88\u8F7B\u7684\u5E7F\u64AD\u58F0\u3002")],
    enemies: [{ id: "e1", kind: "shambler", pos: [-3, -1.9], yaw: 0 }, { id: "e2", kind: "worker", pos: [2.6, -2.4], yaw: -H }, { id: "d1", kind: "dog", pos: [5.2, -2.4], yaw: 0, mode: "eat" }, { id: "d2", kind: "dog", pos: [6, 3.4], yaw: PI }]
  },
  subway: {
    name: "\u574E\u7EB3\u91CC\u8857\u7AD9",
    safe: true,
    area: 3,
    amb: "inside",
    surface: "stone",
    map: [2.3, 4.4, 4.8, 1.4],
    bounds: [-10.4, -2.45, 10.4, 3.95],
    cams: [{ plate: "subway1", zone: [-10.4, -2.45, 1.2, 3.95] }, { plate: "subway2", zone: [0.2, -2.45, 10.4, 3.95] }, { plate: "subway3" }, { plate: "subway4" }],
    catchers: [[-10.4, -2.45, 10.4, 3.95, 6e-3]],
    build(k) {
      for (const x of [-7, -2.4, 2.4, 7]) k.solid(x, -0.75, 0.56, 0.48, 4);
      solids(k, [[4.2, 3.3, 2.2, 0.8, 0.8], [2.25, 3.5, 0.8, 0.7, 1], [-1.75, 3.5, 1.1, 0.7, 0.5], [2.9, 1.5, 0.7, 0.6, 0.4], [6.1, 1, 0.6, 0.6, 0.4], [6.9, 2.8, 0.7, 0.8, 0.9], [6.2, 3.55, 0.5, 0.5, 0.8], [8.3, 3.55, 2.2, 0.6, 0.8], [-0.2, 2.6, 1.6, 0.6, 0.5], [0.35, 3.5, 0.6, 0.7, 0.8], [-3.35, 3.05, 0.65, 0.3, 1.7, 38 * D], [-5.7, 2.75, 3.2, 1.5, 0.3], [-6.95, -0.1, 0.6, 0.6, 0.8]]);
      k.ambient("#74807c", "#2a2c2a", 0.7);
      k.lamp(-5, 3.4, 1.3, "#d4ecd2", 34, { shadow: true, spot: [-5, 0, 1.3], angle: 1.4, dist: 11 });
      k.lamp(4.6, 3.4, 1.3, "#d4ecd2", 34, { shadow: true, spot: [4.6, 0, 1.3], angle: 1.4, dist: 11 });
      k.lamp(8.8, 3.2, 1.3, "#c8e0c8", 7, { dist: 7, flicker: true });
      k.lamp(-9.8, 3, -0.75, "#ff2c1c", 8, { dist: 7 });
      k.lamp(-9.8, 2.6, 2.1, "#7a9cff", 8, { dist: 6 });
      for (const x of [-7, 0, 6]) k.lamp(x, 1.7, -3.2, "#cfeac8", 5, { dist: 5 });
    },
    doors: [{ id: "u1", at: [-10.1, 2.1], style: "metal", to: { room: "park", pos: [6.35, -3.4], yaw: 0 } }, { id: "u2", at: [1.4, -2.25], style: "metal", to: { room: "train", pos: [0, 0.75], yaw: PI } }],
    items: [{ id: "u_note", file: "station", pos: [-3.9, 0.01, 1.2], at: [-3.9, 1.2], ry: 0.7 }, { id: "u_44", item: "ammo44", n: 3, pos: [-6.3, 0, 0.35], at: [-6.2, 0.4] }, { id: "u_ribbon", item: "ribbon", n: 2, pos: [1.2, 0, 3.1], at: [1.3, 2.9], scale: 2 }, { id: "u_herb", item: "herbG", pos: [9.7, 0, -1.6], at: [9.5, -1.5] }],
    spots: [type([2.25, 2.95], 0.55), chest([-1.75, 2.95], 0.6), { id: "sign", at: [-4.2, 1.9], r: 0.45, run: say("\u7EA2\u7EBF\u5DE6\u8FB9\u662F\u88AB\u54AC\u8FC7\u7684\u4EBA\u3002\u5C38\u888B\u6574\u6574\u9F50\u9F50\u3002", "\u7EA2\u7EBF\u53F3\u8FB9\u7684\u4EBA\u5728\u7B49\u6700\u540E\u4E00\u73ED\u8F66\u3002") }, { id: "wall", at: [6.6, 2], r: 0.5, run: say("\u5899\u4E0A\u8D34\u7740\u5BFB\u4EBA\u7167\u7247\u3002\u5927\u591A\u6570\u4EBA\u5C31\u8EBA\u5728\u8FD9\u4E2A\u7AD9\u53F0\u4E0A\u3002") }, { id: "train", at: [-3.3, -2.2], r: 0.7, run: say("\u8F66\u7A97\u5185\u4FA7\u5168\u662F\u624B\u5370\u3002", "\u8F66\u95E8\u662F\u4ECE\u5916\u9762\u9501\u4E0A\u7684\u3002") }, look("bags2", -5.7, 1.7, 0.5, "\u5C38\u888B\u4E0A\u6309\u987A\u5E8F\u5199\u7740\u53F7\u7801\uFF1A1 \u5230 31\u3002", "\u6CA1\u6709 17 \u53F7\u3002"), look("phone", 9.4, 2.4, 0.6, "\u516C\u7528\u7535\u8BDD\u7684\u542C\u7B52\u5782\u7740\uFF0C\u8FD8\u5728\u54CD\u5FD9\u97F3\u3002", "\u7535\u8BDD\u7C3F\u7FFB\u5230\u201C\u6E21\u8F6E\u516C\u53F8\u201D\u90A3\u4E00\u9875\uFF0C\u88AB\u6495\u6389\u4E86\u3002"), look("kiosk", 4.2, 2.6, 0.5, "\u62A5\u520A\u4EAD\u3002\u6700\u540E\u4E00\u671F\u665A\u62A5\u7684\u5934\u6761\uFF1A\u201C\u5E02\u957F\uFF1A\u6CA1\u6709\u7406\u7531\u6050\u614C\u201D\u3002"), look("bench", 8.3, 2.9, 0.45, "\u4E00\u5BB6\u4E09\u53E3\u9760\u5728\u4E00\u8D77\u3002", "\u770B\u8D77\u6765\u5F88\u5B89\u8BE6\u3002\u836F\u74F6\u8FD8\u653E\u5728\u811A\u8FB9\u3002")],
    enemies: [{ id: "e1", kind: "shambler", pos: [-1.2, 1.2], yaw: 0.8 }, { id: "e2", kind: "shambler", pos: [7.8, 0.4], yaw: -H }, { id: "e3", kind: "crawler", pos: [-7.8, 1.2], yaw: H }]
  },
  train: {
    name: "\u672B\u73ED\u5217\u8F66",
    area: 3,
    amb: "inside",
    surface: "stone",
    map: [2.9, 6.1, 3.6, 0.9],
    bounds: [-7.2, -1.3, 7.2, 1.3],
    cams: [{ plate: "train1", zone: [-7.2, -1.3, 1.4, 1.3] }, { plate: "train2", zone: [0.6, -1.3, 7.2, 1.3] }],
    catchers: [[-7.2, -1.3, 7.2, 1.3, 6e-3]],
    build(k) {
      for (const [a, b] of [[-7.4, -5.06], [-3.74, -0.66], [0.66, 3.74], [5.06, 7.4]]) for (const z of [-1.15, 1.15]) k.solid((a + b) / 2, z, b - a, 0.46, 0.5);
      solids(k, [[-5.6, 0, 1.1, 2.6, 1]]);
      k.ambient("#7a8070", "#30241c", 0.68);
      k.lamp(-5.5, 2, 0, "#d8f4d8", 10, { dist: 6 });
      k.lamp(4.3, 2.05, 0, "#d8f4d8", 12, { shadow: true, spot: [4.3, 0, 0], angle: 1.4, dist: 7 });
      k.lamp(-4, 2.05, 0, "#d8f4d8", 10, { shadow: true, spot: [-4, 0, 0], angle: 1.4, dist: 7, flicker: true });
      k.lamp(0.1, 2, 0, "#ff3a28", 3.5, { dist: 5 });
      k.lamp(-6.8, 2, 0, "#ff2a1c", 8, { dist: 5 });
      k.lamp(6.8, 2, 0, "#ff2a1c", 1.5, { dist: 4 });
    },
    doors: [{ id: "v1", at: [0, 1.15], style: "metal", to: { room: "subway", pos: [1.4, -1.7], yaw: 0 } }, { id: "v2", at: [4.4, -1.15], style: "metal", to: { room: "tunnel", pos: [-7.5, 0.5], yaw: H } }],
    items: [{ id: "v_note", file: "driver", pos: [-3.6, 0.01, 0.35], at: [-3.6, 0.3], ry: 1 }, { id: "v_shell", item: "shells", n: 6, pos: [-4.5, 0, -0.75], at: [-4.4, -0.6] }, { id: "v_red", item: "herbR", pos: [6.8, 0, 0.35], at: [6.6, 0.3] }],
    spots: [{ id: "pile", at: [-4.8, 0], r: 0.5, run: say("\u4ED6\u4EEC\u7528\u884C\u674E\u548C\u5750\u57AB\u5806\u4E86\u4E00\u5835\u5899\u3002", "\u5899\u8FD9\u8FB9\u6CA1\u6709\u6D3B\u4EBA\u3002\u5899\u90A3\u8FB9\u4E5F\u6CA1\u6709\u3002") }, { id: "sit", at: [2.05, -0.8], r: 0.52, run: say("\u5979\u8FD8\u62B1\u7740\u5305\u3002\u5305\u91CC\u662F\u4E24\u5F20\u53BB\u6E21\u8F6E\u7801\u5934\u7684\u7968\u3002") }, look("map", -1.9, -0.8, 0.52, "\u7EBF\u8DEF\u56FE\u3002\u7EC8\u70B9\u7AD9\u201C\u6E21\u8F6E\u7801\u5934\u201D\u88AB\u4EBA\u7528\u53E3\u7EA2\u5708\u4E86\u8D77\u6765\u3002"), look("cab", 6.7, -0.4, 0.45, "\u9A7E\u9A76\u5BA4\u7684\u95E8\u9501\u7740\u3002\u4EEA\u8868\u4E0A\u7684\u901F\u5EA6\u662F\u96F6\u3002", "\u53F8\u673A\u628A\u5236\u670D\u5916\u5957\u53E0\u597D\uFF0C\u653E\u5728\u4E86\u5EA7\u4F4D\u4E0A\u3002"), look("claw", -2.6, 0.75, 0.4, "\u5EA7\u6905\u4E0A\u7684\u6293\u75D5\u4ECE\u8F66\u53A2\u8FD9\u4E00\u5934\uFF0C\u4E00\u76F4\u62D6\u5230\u53E6\u4E00\u5934\u3002")],
    enemies: [{ id: "e1", kind: "runner", pos: [-3.2, 0], yaw: H, mode: "eat" }, { id: "e2", kind: "shambler", pos: [3.6, 0.1], yaw: -H }]
  },
  sewer: {
    name: "\u6C61\u6C34\u5904\u7406\u5382 \u4E09\u53F7\u6E20",
    area: 3,
    amb: "inside",
    surface: "wet",
    map: [11.5, 5.4, 3.7, 1.9],
    bounds: [-8.4, -5.3, 8.4, 5.3],
    cams: [{ plate: "sewer1", zone: [-8.4, -5.3, 1, 5.3] }, { plate: "sewer2", zone: [0, -5.3, 8.4, 5.3] }],
    catchers: [[-8.4, 1.6, 8.4, 5.3, 6e-3], [-8.4, -5.3, 8.4, -2.2, 6e-3], [1.45, -2.2, 2.75, 1.6, 0.08]],
    floorY: (x, z) => z < 1.65 && z > -2.25 ? 0.075 : 0,
    build(k) {
      k.solid(-3.53, -0.3, 9.95, 3.65, 0.3);
      k.solid(5.63, -0.3, 5.75, 3.65, 0.3);
      for (const x of [-5.8, -0.6, 5.6]) k.solid(x, -5.2, 0.6, 0.5, 4);
      k.solid(-0.6, 5.2, 0.6, 0.5, 4);
      solids(k, [[5.6, -4.95, 3.5, 0.95, 1.3], [-5.3, 4.5, 2, 1.4, 0.9], [-6.4, 3.75, 0.62, 0.62, 0.9], [-3.55, 3.7, 0.95, 0.65, 0.6], [-2.35, 2.55, 0.95, 0.65, 0.6], [2.7, 3.15, 0.8, 0.7, 0.3], [3.7, 4.9, 0.7, 0.8, 0.8], [2.7, 4.8, 0.5, 0.4, 0.3], [7.9, 4.9, 0.5, 0.5, 1], [7.55, -4.6, 0.7, 1, 0.8], [-7.9, 4.4, 0.8, 1.6, 0.7], [-7.4, -4.8, 0.8, 0.8, 0.8], [-1.4, -4.5, 0.7, 0.7, 0.3], [8.25, 3.4, 0.2, 0.6, 3]]);
      k.ambient("#5c6a66", "#2a2618", 0.7);
      for (const [x, y, z, i] of [[-6.8, 2.1, -4.9, 13], [0.6, 2.1, -4.9, 13], [-2.2, 2.3, 4.9, 12], [4.6, 2.3, 4.9, 11]]) k.lamp(x, y, z, "#ffc070", i, { dist: 8 });
      k.lamp(2.7, 4.2, 3, "#88a8ff", 22, { shadow: true, spot: [2.6, 0, 3], angle: 0.9, dist: 9 });
      k.lamp(-2.8, 0.6, 2.2, "#80ff30", 5, { dist: 5 });
      k.lamp(-4.9, 2.5, -5, "#ff2c1c", 5, { dist: 5 });
      k.lamp(0, 4.1, 0, "#a8c8d0", 12, { shadow: true, spot: [0, 0, 0], angle: 1.35, dist: 12 });
      k.lamp(-8, 1.5, -0.3, "#6a90e0", 8, { dist: 6 });
    },
    doors: [{ id: "w1", at: [7.9, 3.4], r: 0.8, style: "metal", to: { room: "tunnel", pos: [4.2, -0.8], yaw: 0 } }, { id: "w2", at: [-4.9, -5.05], style: "metal", flag: "drain", lockMsg: "\u901A\u5F80\u6C89\u6DC0\u6C60\u7684\u68C0\u4FEE\u95E8\u3002\u724C\u5B50\u4E0A\u5199\u7740\uFF1A\u201C\u6C34\u4F4D\u8FC7\u9AD8\uFF0C\u81EA\u52A8\u5C01\u95ED\u3002\u201D", to: { room: "basin", pos: [7.6, 2], yaw: -H } }],
    items: [{ id: "w_note", file: "plant", pos: [-0.2, 0.01, 2.6], at: [-0.2, 2.6], ry: 0.6 }, { id: "w_shell", item: "shells", n: 6, pos: [4.6, 0, 4.7], at: [4.6, 4.4] }, { id: "w_44", item: "ammo44", n: 3, pos: [-6.6, 0, -4.3], at: [-6.6, -4.2] }, { id: "w_blue", item: "herbB", pos: [-3.2, 0, -4.9], at: [-3.2, -4.6] }, { id: "w_green", item: "herbG", pos: [-2.8, 0, -4.9], at: [-2.7, -4.6] }, { id: "w_key", item: "pumpKey", pos: [-1.35, 4e-3, 3.9], at: [-1.35, 3.7], ry: 0.6, scale: 1.6 }],
    spots: [valve("L", 4.2), valve("Y", 5.6), valve("R", 7), look("drums", -4.5, 3.3, 0.5, "\u7EFF\u8272\u94C1\u6876\uFF0C\u5370\u7740\u201C\u7EFF\u9053\u5236\u836F\u201D\u3002\u6709\u51E0\u53EA\u5DF2\u7ECF\u70C2\u7A7F\u4E86\u3002", "\u8FD9\u91CC\u7684\u7AD9\u53F0\u4F60\u8BA4\u8BC6\u3002\u4F60\u6BCF\u4E2A\u661F\u671F\u4E8C\u628A\u8F66\u505C\u5728\u4E0A\u9762\uFF0C\u4ECE\u6765\u6CA1\u6709\u4E0B\u6765\u8FC7\u3002"), { id: "hazmat", at: [-0.6, 3.7], r: 0.5, run: say("\u9632\u62A4\u670D\u4ECE\u91CC\u9762\u88AB\u6495\u5F00\u4E86\u3002") }, look("rail", -2, 2.2, 0.5, "\u6E20\u91CC\u7684\u6C34\u662F\u7EFF\u7684\u3002\u6C34\u9762\u4E0A\u6F02\u7740\u4E00\u5F20\u7B11\u8138\u56FE\u6848\u7684\u6C14\u7403\u3002"), look("panel", 5.6, -3.4, 0.35, "\u4E09\u53EA\u9600\u95E8\u4E0A\u90FD\u6302\u7740\u5C0F\u724C\u5B50\u3002\u5B57\u88AB\u6C34\u6CE1\u82B1\u4E86\uFF0C\u53EA\u770B\u5F97\u51FA\u201C\u987A\u5E8F\u201D\u4E24\u4E2A\u5B57\u3002"), look("ladder", 7.4, -4, 0.5, "\u68AF\u5B50\u901A\u5411\u4E0A\u9762\u7684\u4E95\u76D6\u3002", "\u4E95\u76D6\u88AB\u4E00\u8F86\u8F66\u538B\u7740\u3002\u63A8\u4E0D\u52A8\u3002"), look("board", -7.3, 3.6, 0.5, "\u8003\u52E4\u677F\u3002\u201C\u8DDD\u79BB\u4E0A\u6B21\u4E8B\u6545\uFF1A0 \u5929\u201D\u3002")],
    enemies: [{ id: "e1", kind: "worker", pos: [1, 4], yaw: H }, { id: "e2", kind: "bloater", pos: [-3.6, -3.4], yaw: H }, { id: "e3", kind: "crawler", pos: [-6.6, 2.6], yaw: H }]
  },
  ...CIVIC,
  ...DEEP,
  ...SIDE
};

// ../../../../../home/user/machine_vision-test/game/web/src/rooms_lower.js
var LOWER = {
  under: {
    name: "\u65E7\u57CE\u5730\u4E0B\u8857",
    area: 0,
    amb: "under",
    surface: "stone",
    map: [24.3, 2.7, 5.2, 2.2],
    bounds: [-8, -1.7, 8, 5.2],
    outline: [[-8, -1.7, 8, 1.7], [3, 1.7, 6.4, 5.2]],
    cams: [cam("under1", -8, -1.7, 2.6, 1.7), cam("under2", 2.6, -1.7, 8, 5.2)],
    floorY: () => 0,
    build(k) {
      box(k, "under");
      k.ambient("#6a6a86", "#2a2420", 0.8);
      for (const x of [-5, 0, 5]) k.lamp(x, 3.1, -0.4, "#9a7cff", 9, { dist: 6 });
      k.lamp(-4.8, 1.6, -1.4, "#ffd8c0", 12, { dist: 6 });
      k.lamp(0.6, 2.5, 1.2, "#ffb060", 22, { shadow: true, spot: [0.6, 0, -0.2], angle: 1.35, dist: 10 });
      k.lamp(4.7, 2.5, 3.6, "#ffb060", 20, { dist: 8 });
    },
    doors: [
      { id: "un1", at: [-7.7, 0], style: "metal", to: { room: "hotel", pos: [4.7, -1.2], yaw: -H } },
      { id: "un2", at: [7.7, -0.4], style: "metal", to: { room: "garage", pos: [-7.1, -1.2], yaw: H } },
      { id: "un3", at: [4.7, 5], style: "stairs", flag: "hatch", lockMsg: ["\u4E95\u76D6\u4ECE\u4E0B\u9762\u95E9\u7740\u3002\u80FD\u542C\u89C1\u6C34\u58F0\u3002"], to: { room: "pump", pos: [3, -1.3], yaw: -H } }
    ],
    items: [
      { id: "un_ammo", item: "ammo9", n: 10, pos: [-2.6, 0.02, 1.2], at: [-2.6, 1.1] },
      { id: "un_herb", item: "herbG", pos: [5.9, 0.02, 2.6], at: [5.8, 2.6] },
      { id: "un_note", file: "tour", pos: [-6.6, 0.02, 1.2], at: [-6.6, 1.1], ry: 0.4 }
    ],
    spots: [
      look("glass", 0.4, 0.2, 0.6, "\u73BB\u7483\u7816\u5916\u9762\u5C31\u662F\u8857\u9053\u3002\u6709\u4EBA\u4ECE\u4E0A\u9762\u8D70\u8FC7\u53BB\u3002\u811A\u6B65\u62D6\u7740\u3002"),
      look("barber", -4.6, -1.2, 0.6, "\u7406\u53D1\u5E97\u7684\u6905\u5B50\u671D\u7740\u955C\u5B50\u3002\u955C\u5B50\u91CC\u53EA\u6709\u4F60\u3002"),
      look("arch", 1.6, 1.3, 0.5, "\u8FD9\u4E9B\u7816\u62F1\u6491\u7740\u6574\u6761\u8857\u3002\u6709\u4E00\u6839\u4E0A\u753B\u7740\u6C34\u4F4D\u7EBF\uFF0C\u6BD4\u4F60\u9AD8\u3002")
    ],
    enemies: [{ id: "e1", kind: "crawler", pos: [2.2, -0.6], yaw: -H }, { id: "e2", kind: "shambler", pos: [4.8, 3.2], yaw: 0, mode: "eat" }]
  },
  tramhill: {
    name: "\u7535\u8F66\u5761",
    area: 1,
    amb: "street",
    surface: "wet",
    map: [5.2, 9, 1.8, 3.8],
    bounds: [-4.8, -14, 8.6, 12.5],
    outline: [[-4.8, -14, 4.8, 12.5], [4.8, -3.2, 8.6, 0.6]],
    cams: [cam("tramhill1", -4.8, 1.5, 4.8, 12.5), cam("tramhill2", -4.8, -14, 8.6, 2.2)],
    floorY: (x, z) => Math.min(2.4, Math.max(0, (12.5 - z) * 0.09)),
    build(k, s) {
      box(k, "tramhill");
      k.ambient("#66788f", "#3a2e26", 1.1);
      k.lamp(-3.8, 5, 8, "#ff9c4a", 50, { dist: 14 });
      k.lamp(3.8, 6, -6, "#ff9c4a", 46, { dist: 14 });
      k.lamp(0.9, 2.4, -1.5, "#dcecff", 26, { dist: 9 });
      k.lamp(6.6, 2.6, -1.5, "#ffb870", 10, { dist: 9 });
      this.sky = outdoors(k, 0.9);
      ACTS.tramhill?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      this.sky(w, dt);
      ACTS.tramhill?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "tr1", at: [-4.5, 10.4], style: "metal", to: { room: "garage", pos: [6.9, -1.3], yaw: 0 } },
      { id: "tr2", at: [0, -13.6], style: "walk", to: { room: "plaza", pos: [-9, 8.7], yaw: PI } }
    ],
    items: [
      { id: "tr_ammo", item: "ammo9", n: 12, pos: [7.9, 0.95, -0.4], at: [7.6, -0.4] },
      { id: "tr_shell", item: "shells", n: 4, pos: [3.6, 0.4, 7], at: [2.1, 6] },
      { id: "tr_herb", item: "herbG", pos: [5.4, 1.1, -2.8], at: [5.4, -2.8] }
    ],
    spots: [
      look("tram", -1.6, -4.4, 0.8, "7 \u8DEF\u7535\u8F66\u3002\u8F66\u95E8\u662F\u4ECE\u91CC\u9762\u64AC\u5F00\u7684\u3002", "\u6295\u5E01\u7BB1\u4E0A\u8D34\u7740\u4E00\u5F20\u7EB8\uFF1A\u201C\u4ECA\u665A\u4E0D\u6536\u94B1\u3002\u201D"),
      look("glove", 1.6, 3.2, 0.7, "\u9A7E\u9A76\u624B\u67C4\u4E0A\u5957\u7740\u4E00\u53EA\u624B\u5957\u3002", "\u624B\u5957\u91CC\u8FD8\u6709\u4E1C\u897F\u3002"),
      look("sheet", 6.6, -0.9, 0.7, "\u5E8A\u5355\u540E\u9762\u5750\u7740\u4E00\u5BB6\u56DB\u53E3\u3002\u91CE\u9910\u7BEE\u91CC\u662F\u9000\u70E7\u836F\u7684\u7A7A\u76D2\u5B50\u3002", "\u4ED6\u4EEC\u628A\u6700\u5C0F\u7684\u90A3\u4E2A\u653E\u5728\u4E2D\u95F4\u3002"),
      look("clock", 0, -12.2, 0.8, "\u949F\u505C\u5728\u56DB\u70B9\u5341\u4E03\u5206\u3002", "\u9AD8\u67B6\u6865\u662F\u90A3\u4E2A\u65F6\u5019\u70B8\u7684\u3002\u6628\u5929\u51CC\u6668\u3002"),
      look("sea", 2.8, 11.4, 0.8, "\u4E09\u53F7\u7801\u5934\u5C31\u5728\u90A3\u8FB9\uFF0C\u76F4\u7EBF\u4E0D\u5230\u4E09\u767E\u7C73\u3002", "\u4E2D\u95F4\u9694\u7740\u6574\u6761\u584C\u4E0B\u6765\u7684\u9AD8\u67B6\u6865\u3002"),
      look("tailor", -4.2, -1.2, 0.6, "\u88C1\u7F1D\u94FA\u7684\u6A71\u7A97\u788E\u4E86\u3002\u4EBA\u53F0\u7A7F\u7740\u4E00\u4EF6\u6CA1\u505A\u5B8C\u7684\u5A5A\u7EB1\u3002", "\u522B\u9488\u8FD8\u522B\u5728\u8170\u4E0A\u3002"),
      look("notice", -4.2, -10.6, 0.6, "\u8D34\u5728\u706F\u67F1\u4E0A\u7684\u901A\u544A\uFF1A\u201C\u64A4\u79BB\u4EBA\u5458\u8BF7\u524D\u5F80\u6D77\u5173\u5E7F\u573A\u767B\u8BB0\u3002\u201D", "\u201C\u767B\u8BB0\u201D\u4E24\u4E2A\u5B57\u88AB\u4EBA\u5212\u6389\uFF0C\u6539\u6210\u4E86\u201C\u6392\u961F\u201D\u3002")
    ],
    enemies: [{ id: "e1", kind: "shambler", pos: [-2.9, 1], yaw: 0 }, { id: "e2", kind: "shambler", pos: [3.9, 3.6], yaw: -H }, { id: "e3", kind: "crawler", pos: [-3.2, -5.4], yaw: 0 }, { id: "d1", kind: "dog", pos: [-1.5, -10.5], yaw: 0, when: "bell" }, { id: "d2", kind: "dog", pos: [2.6, -11.5], yaw: 0, when: "bell" }],
    ...ACTS.tramhill?.hooks
  },
  plaza: {
    name: "\u6D77\u5173\u5E7F\u573A",
    area: 1,
    amb: "street",
    surface: "wet",
    map: [5.2, 6.4, 6.4, 2.4],
    bounds: [-13, -9.8, 13, 10],
    outline: [[-13, -6.5, 13, 10], [-5, -9.8, 5, -6.5]],
    cams: [cam("plaza1", -13, 2.8, 2, 10), cam("plaza1", -5, -9.8, 5, -6.5), cam("plaza2", -13, -6.5, 2, 2.8), cam("plaza3", 2, -9.8, 13, 10)],
    floorY: (x, z) => z > -6.5 || Math.abs(x) > 5 ? 0 : Math.min(0.9, (-6.5 - z) * 0.6),
    build(k, s) {
      box(k, "plaza");
      k.ambient("#66788f", "#33302c", 1.15);
      k.lamp(-3, 4, -7, "#4a78ff", 16, { dist: 9 });
      k.lamp(3, 4, -7, "#4a78ff", 16, { dist: 9 });
      k.lamp(0, 5, -7.6, "#ffb870", 30, { dist: 12 });
      k.lamp(-7, 5, 4, "#ff9c4a", 46, { dist: 15 });
      k.lamp(8, 4, 6, "#ff9c4a", 36, { dist: 14 });
      k.lamp(9, 3, -4, "#dcecff", 14, { dist: 9 });
      this.sky = outdoors(k, 0.9);
      ACTS.plaza?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      this.sky(w, dt);
      ACTS.plaza?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "pl1", at: [-9, 9.6], style: "walk", to: { room: "tramhill", pos: [0, -12.9], yaw: 0 } },
      { id: "pl2", at: [0, -9.5], style: "double", to: { room: "police", pos: [0, 6.1], yaw: PI } },
      { id: "pl3", at: [12.65, 1], style: "metal", flag: "parkgate", lockMsg: ["\u516C\u56ED\u7684\u94C1\u95E8\uFF0C\u4ECE\u91CC\u9762\u95E9\u7740\u3002"], to: { room: "park", pos: [-0.9, 3.5], yaw: PI } }
    ],
    items: [
      { id: "pl_ammo", item: "ammo9", n: 10, pos: [-4.5, 0.78, -2.2], at: [-4.5, -1.4] },
      { id: "pl_shell", item: "shells", n: 4, pos: [10.6, 0, 8.4], at: [10.6, 8.4] },
      { id: "pl_herb", item: "herbG", pos: [4.7, 0.9, -7.2], at: [4.2, -7.2] },
      { id: "pl_list", file: "register", pos: [-7, 0.78, -2.1], at: [-7, -1.4], ry: 0.4 }
    ],
    spots: [
      look("statue", 0, 2.9, 0.7, "\u300A\u9886\u822A\u5458\u300B\uFF0C1898\u3002\u4ED6\u7684\u624B\u6307\u7740\u6E2F\u53E3\u3002", "\u6709\u4EBA\u628A\u4E00\u53EA\u5B69\u5B50\u7684\u624B\u5957\u6302\u5728\u4E86\u4ED6\u7684\u624B\u6307\u4E0A\u3002"),
      look("queue", -10.6, 3.4, 0.8, "\u884C\u674E\u4E00\u4EF6\u6328\u4E00\u4EF6\uFF0C\u4ECE\u684C\u5B50\u4E00\u76F4\u6392\u5230\u5761\u53E3\u3002", "\u4E3B\u4EBA\u4EEC\u5927\u6982\u60F3\u7740\uFF0C\u4EBA\u53EF\u4EE5\u8D70\u5F00\u4E00\u4F1A\u513F\uFF0C\u961F\u4E0D\u80FD\u4E22\u3002"),
      look("coach", 5.6, 3.4, 0.8, "\u64A4\u79BB\u5927\u5DF4\u3002\u6321\u98CE\u73BB\u7483\u4E0A\u4ECE\u91CC\u9762\u5199\u7740\uFF1A\u201C\u8FD8\u6709\u4EBA\u3002\u201D", "\u5B57\u662F\u53CD\u7684\u3002\u5199\u7684\u4EBA\u6CA1\u60F3\u8FC7\u8FD9\u4E00\u70B9\u3002"),
      look("parkgate", 11.5, -0.5, 0.7, "\u516C\u56ED\u7684\u94C1\u95E8\uFF0C\u4ECE\u91CC\u9762\u95E9\u7740\u3002", "\u5BF9\u9762\u5C71\u5761\u4E0A\uFF0C\u5723\u827E\u683C\u5C3C\u4E1D\u533B\u9662\u7684\u7EA2\u5341\u5B57\u8FD8\u4EAE\u7740\u3002"),
      look("stable", -12.2, -5.4, 0.8, "\u9A91\u8B66\u9662\u7684\u5927\u95E8\uFF0C\u4ECE\u91CC\u9762\u95E9\u7740\u3002", "\u6709\u9A6C\u8E44\u58F0\u3002\u53EA\u6709\u4E00\u5339\u3002\u5B83\u5728\u7ED5\u5708\u3002"),
      look("plate", 3.4, -7.6, 0.6, "\u5899\u4E0A\u7684\u94DC\u724C\uFF1A\u201C\u970D\u6797\u6E7E\u6D77\u5173\uFF0C1898\u3002\u51E1\u8FDB\u51FA\u6B64\u6E2F\u8005\uFF0C\u5728\u6B64\u7533\u62A5\u3002\u201D", "\u4E0B\u9762\u8D34\u7740\u4E00\u5F20\u7EB8\uFF1A\u201C\u6D77\u6E2F\u5206\u5C40\u201D\u3002")
    ],
    enemies: [{ id: "e1", kind: "cop", pos: [-5.6, -4.2], yaw: 0 }, { id: "e2", kind: "shambler", pos: [-8.4, -0.6], yaw: H, mode: "eat" }, { id: "e3", kind: "nurse", pos: [9.6, -5], yaw: -H }, { id: "e4", kind: "runner", pos: [5.2, 8.4], yaw: -H, when: "bell" }],
    ...ACTS.plaza?.hooks
  },
  police: {
    name: "\u6D77\u6E2F\u5206\u5C40 \u5927\u5385",
    safe: true,
    area: 1,
    amb: "safe",
    surface: "stone",
    map: [7.2, 2.6, 3.4, 3.6],
    bounds: [-8.6, -7, 8.6, 6.9],
    outline: [[-5.9, -5.3, 5.9, 6.9], [-1.9, -6.9, 1.9, -4.6], [1.9, -6.9, 6.1, -5.5], [-6.1, -6.9, -1.9, -5.5], [6.1, -6.9, 8.5, 5.4], [-8.5, -6.9, -6.1, 5.4]],
    cams: [cam("police1", -5.9, -1.6, 5.9, 6.9), cam("police1", 1.9, -5.4, 5.9, -1.6), cam("police2", -1.9, -6.9, 1.9, -1.6), cam("police2", 1.9, -6.9, 6.1, -5.4), cam("police3", -5.9, -1.6, -2.2, 3), cam("police3", -5.9, -5.4, -1.9, -1.6), cam("police4", 6.1, -6.9, 8.5, 5.4), cam("police5", -8.5, -6.9, -1.9, 5.4)],
    floorY: (x, z, a = Math.abs(x)) => a > 6 ? 4.2 : a > 2 ? z < -5.4 ? 2.1 + (a - 2) * 0.525 : 0 : z < -4.6 ? 2.1 : z <= -1.6 ? (-1.6 - z) * 0.7 : 0,
    build(k, s) {
      box(k, "police");
      k.ambient("#8a8068", "#3a2a1a", 0.85);
      k.lamp(0, 6.5, 2.2, "#a8bcff", 60, { shadow: true, spot: [0, 0, 2.2], angle: 1.35, dist: 12 });
      k.lamp(-4, 3, 3.4, "#ffb870", 24, { dist: 9 });
      k.lamp(4, 3, 3.4, "#ffb870", 22, { dist: 9 });
      k.lamp(0, 5, -5.8, "#ffb870", 22, { dist: 9 });
      k.lamp(7.3, 6.6, 1, "#ffb870", 20, { dist: 9 });
      k.lamp(-7.3, 6.6, 1, "#ffb870", 18, { dist: 9 });
      k.lamp(7.3, 6.6, -5, "#ffb870", 14, { dist: 9 });
      k.lamp(-7.3, 6.6, -5, "#ffb870", 12, { dist: 9 });
      ACTS.police?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.police?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "po1", at: [0, 6.65], r: 0.9, style: "double", to: { room: "plaza", pos: [0, -8.8], yaw: 0 } },
      { id: "po2", at: [-5.65, 0.5], style: "metal", flag: "shutter", lockMsg: ["\u901A\u5F80\u4FA6\u63A2\u5BA4\u7684\u94A2\u5377\u5E18\u3002\u53EA\u964D\u5230\u4E00\u534A\u5C31\u5361\u4F4F\u4E86\uFF0C\u73B0\u5728\u662F\u9501\u6B7B\u7684\u3002"], to: { room: "squad", pos: [5.3, 2.4], yaw: -H } },
      { id: "po3", at: [5.65, 0.5], style: "double", to: { room: "longroom", pos: [-8.1, 0], yaw: H } },
      { id: "po4", at: [0, -6.65], r: 0.85, style: "double", flag: "scale", lockMsg: ["\u94DC\u95E8\u3002\u4E09\u9053\u6A2A\u95E9\uFF0C\u95E9\u5C3E\u8FDE\u7740\u94C1\u94FE\uFF0C\u94C1\u94FE\u6CBF\u7740\u5899\u4E00\u76F4\u901A\u5230\u5927\u5385\u4E2D\u95F4\u90A3\u5EA7\u79E4\u3002", "\u9760\u529B\u6C14\u662F\u63A8\u4E0D\u52A8\u7684\u3002"], to: { room: "underpass", pos: [0, 11.5], yaw: PI } },
      { id: "po5", at: [8.3, 1.5], style: "wood", key: "chiefKey", lockMsg: ["\u5C40\u957F\u529E\u516C\u5BA4\u3002\u95E8\u4ECE\u91CC\u9762\u53CD\u9501\u4E86\u3002", "\u6572\u95E8\u6CA1\u6709\u56DE\u5E94\u3002\u2026\u2026\u8FC7\u4E86\u51E0\u79D2\uFF0C\u91CC\u9762\u4E5F\u6572\u4E86\u4E00\u4E0B\u3002"], to: { room: "chief", pos: [-3, 1.4], yaw: H } },
      { id: "po6", at: [7.3, -6.65], style: "wood", key: "clockKey", lockMsg: ["\u949F\u5BA4\u3002\u9501\u5B54\u5F88\u5927\uFF0C\u662F\u4E0A\u53D1\u6761\u7528\u7684\u90A3\u79CD\u65B9\u5B54\u94A5\u5319\u3002", "\u95E8\u540E\u9762\u6CA1\u6709\u8D70\u52A8\u7684\u58F0\u97F3\u3002\u949F\u505C\u4E86\u3002"], to: { room: "clockroom", pos: [2.7, -1.2], yaw: -H } },
      { id: "po7", at: [-8.3, 1.5], style: "wood", flag: "bell", lockMsg: ["\u897F\u4FA7\u4E8C\u697C\u8D70\u5ECA\u3002\u95E8\u88AB\u67DC\u5B50\u4ECE\u53E6\u4E00\u8FB9\u9876\u7740\u3002", "\u67DC\u5B50\u540E\u9762\u6709\u4E1C\u897F\u5728\u632A\u3002\u5F88\u6162\uFF0C\u9774\u5B50\u58F0\u3002"], to: { room: "pupper", pos: [5.9, 0], yaw: -H } }
    ],
    items: [
      { id: "po_duty", file: "duty", pos: [-4.4, 1.12, 4.2], at: [-4.4, 3.4], ry: 0.4 },
      { id: "po_ribbon", item: "ribbon", n: 2, pos: [-3.4, 1.12, 4.3], at: [-3.4, 3.4] },
      { id: "po_ammo", item: "ammo9", n: 10, pos: [4.9, 0, -3.9], at: [4.9, -3.9] },
      { id: "po_blue", item: "herbB", pos: [-5.4, 0, -4.6], at: [-5.4, -4.6] },
      { id: "po_green", item: "herbG", pos: [8, 4.2, 4.6], at: [8, 4.6] },
      { id: "po_shell", item: "shells", n: 4, pos: [-8, 4.2, -4], at: [-8, -4] }
    ],
    spots: [
      { id: "type", at: [-2.9, 3.4], r: 0.5, run: ACTS.police.type },
      chest([-5, 3.3], 0.5),
      { id: "keypad", at: [-5.45, 1.75], r: 0.6, t: ["\u5377\u5E18\u7684\u5BC6\u7801\u76D8\u3002\u6307\u793A\u706F\u662F\u7EA2\u7684\u3002"], run: ACTS.police.keypad },
      { id: "scale", at: [0, 3.4], r: 0.8, t: ["\u4E00\u5EA7\u4E09\u7C73\u9AD8\u7684\u94DC\u79E4\u3002\u5E95\u5EA7\u4E0A\u523B\u7740\uFF1A\u201C\u516C\u5E73\u201D\u3002", "\u53F3\u8FB9\u7684\u79E4\u76D8\u4E0A\u6709\u4E09\u4E2A\u51F9\u69FD\uFF1A\u4E00\u6761\u9C7C\uFF0C\u4E00\u76CF\u706F\uFF0C\u4E00\u53EA\u951A\u3002", "\u5DE6\u76D8\u7684\u94C1\u94FE\u7A7F\u8FC7\u5899\uFF0C\u4E00\u76F4\u8FDE\u5230\u697C\u68AF\u4E0A\u90A3\u6247\u94DC\u95E8\u3002"], run: ACTS.police.scale },
      look("clock", 0, -3.9, 0.7, "\u5927\u5385\u7684\u949F\u505C\u4E86\u3002", "\u77ED\u9488\u521A\u8FC7\u56DB\u70B9\uFF0C\u957F\u9488\u505C\u5728\u4E09\u70B9\u548C\u56DB\u70B9\u4E4B\u95F4\u2014\u2014\u5341\u4E03\u5206\u3002"),
      look("missing", 4.9, 2.9, 0.6, "\u5899\u4E0A\u8D34\u7740\u5BFB\u4EBA\u7167\u7247\u3002\u4E00\u5171\u516D\u5F20\uFF0C\u6392\u6210\u4E24\u6392\u3002", "\u6709\u4E24\u5F20\u5370\u7740\u540C\u4E00\u884C\u5B57\uFF1A\u201C\u6700\u540E\u51FA\u73B0\u5730\u70B9\uFF1A\u5723\u827E\u683C\u5C3C\u4E1D\u533B\u9662\u201D\u3002"),
      look("roster", -1.6, 4.9, 0.5, "\u503C\u73ED\u8868\uFF1A\u201C\u5341\u6708\u5341\u4E8C\u65E5\u591C\u73ED\u3002\u970D\u5C14\u2014\u2014\u524D\u53F0\u3002\u5965\u5C14\u8482\u65AF\u2014\u2014\u62D8\u7559\u5BA4\u3002\u5E03\u5170\u7279\u2014\u201417 \u53F7\u8F66\u3002\u7C73\u7F57\u2014\u2014\u8BC1\u7269\u3002\u79D1\u74E6\u5947\u2014\u2014\u533B\u9662\u3002\u201D", "\u6700\u4E0B\u9762\u7528\u7EA2\u5B57\u5199\u7740\uFF1A\u201C\u6CA1\u6709\u4EBA\u6765\u6362\u73ED\u3002\u201D"),
      look("hall", -4.9, 5.2, 0.5, "\u970D\u5C14\u8B66\u5B98\u3002\u5979\u5B88\u5728\u524D\u53F0\uFF0C\u5B88\u5230\u6700\u540E\u3002", "\u8BDD\u7B52\u8FD8\u5939\u5728\u80A9\u8180\u4E0A\u3002"),
      look("beds", 3.2, 4.4, 0.6, "\u5730\u4E0A\u94FA\u7740\u4E09\u5F20\u5E8A\u57AB\u3002\u8FD9\u91CC\u6536\u7559\u8FC7\u4E00\u5BB6\u4EBA\u3002", "\u5C0F\u9EC4\u9E2D\u653E\u5728\u6795\u5934\u8FB9\u4E0A\uFF0C\u773C\u775B\u671D\u7740\u95E8\u3002"),
      look("dome", 2.6, 0.6, 0.6, "\u7A79\u9876\u7834\u4E86\u4E00\u5757\u3002\u96E8\u76F4\u63A5\u843D\u5728\u5927\u7406\u77F3\u4E0A\u3002", "\u6D1E\u7684\u8FB9\u7F18\u6709\u6293\u75D5\u3002\u5B83\u4E0D\u662F\u584C\u7684\uFF0C\u662F\u88AB\u6252\u5F00\u7684\u3002"),
      look("bench", 1.6, 5.5, 0.5, "\u957F\u6905\u539F\u6765\u9876\u5728\u5927\u95E8\u540E\u9762\u3002\u6709\u4EBA\u4ECE\u91CC\u9762\u628A\u5B83\u4EEC\u642C\u5F00\u4E86\u3002", "\u6709\u4EBA\u89C9\u5F97\u5916\u9762\u6BD4\u91CC\u9762\u5B89\u5168\u3002"),
      look("rail", 6.9, 3.6, 0.6, "\u680F\u6746\u4E0A\u523B\u7740\u8239\u540D\uFF0C\u6BCF\u4E00\u8258\u90FD\u4EA4\u8FC7\u7A0E\u3002", "\u6700\u65B0\u7684\u4E00\u884C\u662F\u7528\u94A5\u5319\u5212\u7684\uFF1A\u201C\u7EFF\u9053\uFF0C\u6BCF\u5468\u4E8C\uFF0C\u514D\u68C0\u3002\u201D")
    ],
    enemies: [{ id: "r1", kind: "riot", pos: [-7.3, 2.2], yaw: 0, when: "bell" }, { id: "r2", kind: "riot", pos: [3.2, -0.4], yaw: 0, when: "bell" }, { id: "b1", kind: "cop", pos: [-3.4, 2.6], yaw: 0, when: "scale" }],
    ...ACTS.police?.hooks
  }
};

// ../../../../../home/user/machine_vision-test/game/web/src/rooms_palace.js
var PALACE = {
  longroom: {
    name: "\u62A5\u5173\u5385",
    area: 1,
    amb: "inside",
    surface: "stone",
    map: [10.8, 3.6, 3.8, 1.9],
    bounds: [-8.9, -7.2, 8.9, 4.4],
    outline: [[-8.9, -4.4, 8.9, 4.4], [6.2, -7.2, 8.8, -4.4]],
    cams: [cam("longroom1", -8.9, -4.4, 2.6, 4.4), cam("longroom2", 2.6, -7.2, 8.9, 4.4)],
    build(k, s) {
      box(k, "longroom");
      k.ambient("#7e8478", "#33281c", 0.8);
      k.lamp(-4, 5.6, 1, "#cfe4ff", 40, { shadow: true, spot: [-4, 0, 1], angle: 1.35, dist: 12 });
      k.lamp(4, 5.6, 1, "#cfe4ff", 40, { shadow: true, spot: [4, 0, 1], angle: 1.35, dist: 12 });
      k.lamp(-1.2, 1.6, -1.6, "#ffd890", 10, { dist: 6 });
      k.lamp(7.5, 2.4, -6, "#ffb870", 8, { dist: 9 });
      ACTS.longroom?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.longroom?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "lo1", at: [-8.65, 0], style: "double", to: { room: "police", pos: [5, 0.5], yaw: -H } },
      { id: "lo2", at: [7.5, -6.95], style: "stairs", flag: "cellar", lockMsg: ["\u901A\u5F80\u5730\u4E0B\u4FDD\u7A0E\u4ED3\u7684\u94C1\u6805\u95E8\u3002\u95E9\u5728\u91CC\u9762\u3002", "\u5E95\u4E0B\u6709\u6C34\u58F0\u3002\u8FD8\u6709\u4E00\u80A1\u9A6C\u8DEF\u4E0A\u7EDD\u4E0D\u4F1A\u6709\u7684\u751C\u5473\u3002"], to: { room: "bonded", pos: [5.8, -1], yaw: -H } }
    ],
    items: [
      { id: "lo_plaque", file: "figures", pos: [1.4, 0.92, 2], at: [1.4, 2.95], ry: 0.4 },
      { id: "lo_passes", file: "passes", pos: [-1.6, 1.3, -4], at: [-1.6, -3.3], ry: 0.4 },
      { id: "lo_44", item: "ammo44", n: 3, pos: [4.6, 0.78, -3.9], at: [4.6, -3.2] },
      { id: "lo_red", item: "herbR", pos: [-8.3, 0, -4], at: [-8.3, -4] },
      { id: "lo_ammo", item: "ammo9", n: 10, pos: [-5, 1.05, -1.6], at: [-5, -2.6] }
    ],
    spots: [
      look("ship", 2.6, -0.4, 0.6, "\u8239\u6A21\u7684\u94ED\u724C\uFF1A\u201C\u5723\u827E\u5C14\u6469\u53F7\uFF0C1911\u3002\u81F3\u4ECA\u4ECD\u5728\u670D\u5F79\u3002\u201D", "\u540A\u7EF3\u65AD\u4E86\u4E00\u6839\u3002\u8239\u5934\u671D\u4E0B\uFF0C\u50CF\u5DF2\u7ECF\u6C89\u4E86\u3002"),
      look("window", -1.2, -0.7, 0.6, "M \u7A97\u53E3\u3002\u53EA\u6709\u8FD9\u628A\u6905\u5B50\u662F\u5012\u7684\u3002", "\u73BB\u7483\u4E0A\u8D34\u7740\u4E00\u5F20\u4FBF\u6761\uFF1A\u201C\u5468\u4E8C\u591C\u73ED\u8F66\uFF0C\u514D\u68C0\uFF0C\u76F4\u63A5\u76D6\u7AE0\u3002\u201D"),
      look("coatman", -4.2, 3.1, 0.6, "\u4ED6\u7684\u8868\u683C\u586B\u5230\u201C\u8D27\u7269\u6027\u8D28\u201D\u3002", "\u7B14\u505C\u5728\u90A3\u91CC\u3002\u4ED6\u5927\u6982\u4E5F\u4E0D\u77E5\u9053\u81EA\u5DF1\u5728\u8FD0\u4EC0\u4E48\u3002"),
      look("compass", 0, 0.6, 0.5, "\u5730\u4E0A\u5D4C\u7740\u7F57\u76D8\u3002\u5317\u9488\u6307\u7740\u5D16\u58C1\u3002", "\u6D77\u5173\u5BAB\u80CC\u9760\u7740\u5C71\uFF0C\u6B63\u95E8\u5F00\u5728\u4E0B\u57CE\uFF0C\u540E\u95E8\u5F00\u5728\u4E0A\u57CE\u3002"),
      look("boxes", -4.6, -3.3, 0.6, "\u56DB\u767E\u591A\u4E2A\u4FE1\u683C\u3002\u5927\u591A\u6570\u585E\u7740\u50AC\u7F34\u5355\u3002", "\u6709\u4E00\u683C\u8D34\u7740\u4F60\u7684\u59D3\u3002"),
      look("rates", 8.2, 0.6, 0.6, "\u7A0E\u7387\u8868\uFF1A\u9C7C\u6309\u7BB1\uFF0C\u9152\u6309\u6876\uFF0C\u673A\u5668\u6309\u91CD\u91CF\u3002", "\u6700\u4E0B\u9762\u8865\u4E86\u4E00\u884C\uFF1A\u201C\u533B\u7597\u5E9F\u7269\uFF1A\u4E0D\u8BA1\u3002\u201D"),
      look("grille", 7.4, -4.9, 0.6, "\u94C1\u6805\u95E8\u540E\u9762\u662F\u5411\u4E0B\u7684\u77F3\u9636\u3002", "\u7B2C\u4E09\u7EA7\u53F0\u9636\u4EE5\u4E0B\u5168\u662F\u6C34\u5370\u3002\u6F6E\u6C34\u4F1A\u8FDB\u6765\u3002")
    ],
    enemies: [{ id: "e1", kind: "shambler", pos: [-6, -3], yaw: H }, { id: "e2", kind: "shambler", pos: [4.4, 1], yaw: -H }, { id: "e3", kind: "crawler", pos: [-1, 1], yaw: 0 }, { id: "r1", kind: "riot", pos: [-2, 3.4], yaw: -H, when: "bell" }],
    ...ACTS.longroom?.hooks
  },
  clockroom: {
    name: "\u949F\u5BA4",
    area: 1,
    amb: "inside",
    surface: "wood",
    map: [7.8, 0.9, 2.2, 1.4],
    bounds: [-3.5, -2.5, 3.5, 2.5],
    cams: [cam("clockroom1", -3.4, -2.4, 3.4, 2.4), cam("clockroom2", -3.4, 1, 3.4, 2.4)],
    floorY: (x, z) => z >= 1 ? 0.5 : z >= 0.5 && Math.abs(x) <= 0.6 ? 0.25 : 0,
    build(k, s) {
      box(k, "clockroom");
      k.ambient("#7c705a", "#2e2418", 0.8);
      k.lamp(0, 1.8, 2.3, "#ffe2b0", 34, { dist: 9 });
      k.lamp(2.6, 1.8, -1.9, "#ff9a48", 9, { dist: 5 });
      k.lamp(0, 3.8, -0.4, "#ffc684", 14, { shadow: true, spot: [0, 0, -0.4], angle: 1.35, dist: 12 });
      ACTS.clockroom?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.clockroom?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "cl1", at: [3.15, -1.2], style: "wood", to: { room: "police", pos: [7.3, -5.9], yaw: 0 } }
    ],
    items: [
      { id: "cl_note", file: "keeper", pos: [2.6, 0.82, -2.1], at: [2.6, -1.6], ry: 0.4 },
      { id: "cl_spray", item: "spray", pos: [-1.6, 0, -2.2], at: [-1.6, -2.2] },
      { id: "cl_ribbon", item: "ribbon", n: 1, pos: [3, 0.82, -2.1], at: [2.9, -1.6] }
    ],
    spots: [
      { id: "clock", at: [0, 1.5], r: 0.7, t: ["\u949F\u9762\u7684\u80CC\u9762\u3002\u6570\u5B57\u90FD\u662F\u53CD\u7684\u3002", "\u65B9\u5B54\u91CC\u80FD\u63D2\u8FDB\u4E0A\u5F26\u94A5\u5319\u3002\u62E8\u5230\u54EA\u4E2A\u6574\u70B9\uFF0C\u4EBA\u5076\u5C31\u6309\u54EA\u4E2A\u6574\u70B9\u8D70\u3002"], run: ACTS.clockroom.clock },
      look("jam", 0.9, -1.7, 0.6, "\u64D2\u7EB5\u53C9\u91CC\u5361\u7740\u534A\u622A\u624B\u6307\u3002", "\u56DB\u70B9\u5341\u4E03\u5206\uFF0C\u949F\u5320\u60F3\u7528\u624B\u628A\u5B83\u6276\u7A33\u3002"),
      look("figures", -1.8, 1.5, 0.5, "\u4E09\u4E2A\u94C1\u76AE\u4EBA\u3002\u6253\u9C7C\u7684\u624B\u91CC\u7A7A\u7740\uFF0C\u8D77\u951A\u7684\u624B\u91CC\u4E5F\u7A7A\u7740\u3002", "\u53EA\u6709\u5B88\u706F\u4EBA\u8FD8\u6367\u7740\u4ED6\u7684\u706F\u3002\u8F68\u9053\u628A\u4ED6\u9501\u5728\u95E8\u540E\u9762\u3002"),
      look("bed", -1.7, -0.9, 0.6, "\u949F\u5320\u7684\u94FA\u76D6\u3002\u65C1\u8FB9\u7684\u5899\u4E0A\u5212\u7740\u5341\u4E00\u9053\u3002", "\u4ED6\u5728\u8FD9\u91CC\u4F4F\u4E86\u5341\u4E00\u5E74\uFF0C\u4E0D\u662F\u5341\u4E00\u5929\u3002"),
      look("well", -2.6, -1.1, 0.5, "\u6446\u9524\u4E95\u4E00\u76F4\u901A\u5230\u4E00\u697C\u3002", "\u4E95\u58C1\u4E0A\u6709\u65B0\u7684\u6293\u75D5\u3002\u6709\u4E1C\u897F\u722C\u5230\u4E00\u534A\uFF0C\u53C8\u9000\u56DE\u53BB\u4E86\u3002"),
      look("through", 2.4, 1.5, 0.5, "\u9694\u7740\u73BB\u7483\u770B\u4E0B\u53BB\uFF0C\u5927\u5385\u5F88\u5C0F\u3002", "\u521A\u624D\u4F60\u7AD9\u5728\u79E4\u65C1\u8FB9\u7684\u65F6\u5019\uFF0C\u4ECE\u8FD9\u91CC\u80FD\u770B\u5F97\u4E00\u6E05\u4E8C\u695A\u3002")
    ],
    enemies: [],
    ...ACTS.clockroom?.hooks
  },
  pupper: {
    name: "\u897F\u4FA7\u4E8C\u697C\u8D70\u5ECA",
    area: 1,
    amb: "inside",
    surface: "wood",
    map: [3.4, 0.5, 3.4, 1.3],
    bounds: [-6.8, -1.2, 6.8, 6.4],
    outline: [[-6.8, -1.2, 6.8, 1.2], [-6.8, 1.2, -4.6, 6.4]],
    cams: [cam("pupper1", -1, -1.2, 6.8, 1.2), cam("pupper2", -6.8, -1.2, -1, 6.4)],
    build(k, s) {
      box(k, "pupper");
      k.ambient("#6c7468", "#2a2620", 0.78);
      k.lamp(4, 2.4, 0.9, "#ffc684", 14, { dist: 8 });
      k.lamp(-1.5, 2.4, 1, "#ffc684", 18, { dist: 9 });
      k.lamp(-5.7, 2.4, 4.6, "#ffc684", 16, { dist: 8 });
      ACTS.pupper?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.pupper?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "pp1", at: [6.55, 0], style: "wood", flag: "bell", lockMsg: ["\u95E8\u88AB\u67DC\u5B50\u9876\u7740\u3002\u5F97\u7B49\u91CC\u9762\u7684\u4E1C\u897F\u81EA\u5DF1\u8D70\u5F00\u3002"], to: { room: "police", pos: [-7.4, 1.5], yaw: H } },
      { id: "pp2", at: [1.6, -0.95], style: "wood", to: { room: "pbreak", pos: [0.6, 1.2], yaw: PI } },
      { id: "pp3", at: [-5.7, 6.15], style: "metal", to: { room: "pyard", pos: [8, -6], yaw: -H } }
    ],
    items: [
      { id: "pp_shell", item: "shells", n: 4, pos: [-2, 0.95, -0.95], at: [-2, -0.35] },
      { id: "pp_note", file: "mounted", pos: [3.4, 1, 0.95], at: [3.4, 0.35], ry: 0.4 }
    ],
    spots: [
      look("lockers", 5.4, -0.4, 0.5, "\u67DC\u5B50\u4E0A\u7684\u64E6\u75D5\u662F\u65B0\u7684\u3002\u5B83\u63A8\u4E86\u597D\u51E0\u4E2A\u5C0F\u65F6\u3002", "\u5B83\u5927\u6982\u53EA\u662F\u60F3\u4E0B\u73ED\u3002"),
      look("shields", -0.6, -0.35, 0.5, "\u5668\u6750\u67B6\u3002\u76FE\u724C\u8FD8\u5269\u56DB\u9762\u3002", "\u5C11\u7684\u90A3\u4E00\u683C\u5199\u7740\uFF1A\u201C\u5965\u5C14\u8482\u65AF\u201D\u3002"),
      look("roll", 0.4, 0.8, 0.5, "\u70B9\u540D\u9ED1\u677F\u3002\u540D\u5B57\u4E00\u4E2A\u4E00\u4E2A\u5212\u6389\u3002", "\u6700\u540E\u4E00\u4E2A\u6CA1\u6709\u5212\uFF0C\u5199\u4E86\u4E09\u904D\uFF1A\u201C\u970D\u5C14 \u970D\u5C14 \u970D\u5C14\u201D\u3002"),
      look("yard", -1.6, 0.85, 0.7, "\u7A97\u5916\u662F\u9A91\u8B66\u9662\u3002\u4E00\u76CF\u9A6C\u706F\u5728\u540A\u673A\u4E0A\u6643\u3002", "\u6709\u4E2A\u5F71\u5B50\u5728\u7ED5\u5708\u3002\u5B83\u6BD4\u9A6C\u9AD8\u3002"),
      look("crack", -4.9, 4.8, 0.6, "\u73BB\u7483\u4E0A\u7684\u88C2\u7EB9\u6709\u4E00\u4E2A\u9A6C\u5934\u90A3\u4E48\u5927\u3002", "\u662F\u4ECE\u5916\u9762\u649E\u7684\u3002\u8FD9\u91CC\u662F\u4E8C\u697C\u3002")
    ],
    enemies: [{ id: "e1", kind: "cop", pos: [-2.6, 0.3], yaw: H }, { id: "e2", kind: "riot", pos: [-5.7, 3.8], yaw: 0 }],
    ...ACTS.pupper?.hooks
  },
  pbreak: {
    name: "\u503C\u73ED\u4F11\u606F\u5BA4",
    safe: true,
    area: 1,
    amb: "safe",
    surface: "wood",
    map: [4.4, -1.1, 1.5, 1.3],
    bounds: [-2.6, -2, 2.6, 2],
    cams: [cam("pbreak1", -2.6, -2, 2.6, 2)],
    build(k, s) {
      box(k, "pbreak");
      k.ambient("#8d8878", "#4a3420", 0.85);
      k.lamp(0.2, 2.3, -0.4, "#ffc98c", 18, { shadow: true, spot: [0.2, 0, -0.4], angle: 1.35, dist: 12 });
      k.lamp(2.2, 1, 0, "#ff5a2a", 6, { dist: 4 });
      ACTS.pbreak?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.pbreak?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "pb1", at: [0.6, 1.85], style: "wood", to: { room: "pupper", pos: [1.6, -0.4], yaw: 0 } }
    ],
    items: [
      { id: "pb_ribbon", item: "ribbon", n: 2, pos: [0.2, 0.76, -1.4], at: [0.2, -0.8] },
      { id: "pb_spray", item: "spray", pos: [2.3, 0.92, -0.6], at: [1.7, -0.6] },
      { id: "pb_green", item: "herbG", pos: [-2.2, 0, 1.6], at: [-2, 1.5] },
      { id: "pb_ammo", item: "ammo9", n: 14, pos: [2.3, 0.92, -1.1], at: [1.7, -1.1] }
    ],
    spots: [
      type([-0.9, 1.3], 0.5),
      chest([-1.5, 1.2], 0.5),
      look("cards", 0.7, -0.8, 0.5, "\u56DB\u526F\u724C\uFF0C\u6253\u5230\u4E00\u534A\u3002", "\u6709\u4E00\u526F\u6263\u5728\u684C\u4E0A\u3002\u7FFB\u8FC7\u6765\u662F\u4E00\u624B\u597D\u724C\u3002"),
      look("photo", 1.6, -0.2, 0.5, "\u516D\u540D\u9A91\u8B66\uFF0C\u516D\u5339\u9A6C\u3002\u53EA\u6709\u4E00\u5339\u9A6C\u5199\u7740\u540D\u5B57\uFF1A\u201C\u5C06\u519B\u201D\u3002", "\u9A91\u5B83\u7684\u4EBA\u6CA1\u6709\u5199\u3002\u5927\u5BB6\u90FD\u8BA4\u8BC6\u3002"),
      look("bunk", -1.3, -0.6, 0.5, "\u88AB\u5B50\u53E0\u5F97\u65B9\u65B9\u6B63\u6B63\u3002\u6795\u5934\u5E95\u4E0B\u538B\u7740\u4E00\u5F20\u8239\u7968\u3002", "\u662F\u4ECA\u665A\u7684\uFF0C\u513F\u7AE5\u7968\u3002"),
      look("stove", 2, 0.2, 0.4, "\u5496\u5561\u65E9\u5C31\u716E\u5E72\u4E86\u3002\u58F6\u5E95\u8FD8\u5728\u54CD\u3002"),
      look("coat", 1.4, 1.4, 0.4, "\u96E8\u8863\u53E3\u888B\u91CC\u6709\u534A\u5757\u65B9\u7CD6\u3002", "\u662F\u7ED9\u9A6C\u7684\u3002")
    ],
    enemies: [],
    ...ACTS.pbreak?.hooks
  },
  pyard: {
    name: "\u9A91\u8B66\u9662",
    area: 1,
    amb: "inside",
    surface: "stone",
    map: [0.2, 2.6, 2.6, 2.8],
    bounds: [-6.4, -6.9, 8.9, 6.9],
    outline: [[-6.4, -6.9, 6.5, 6.9], [6.5, -0.9, 8.9, 6.9], [6.6, -6.9, 8.9, -0.9]],
    cams: [cam("pyard1", 2, -6.9, 8.9, 6.9), cam("pyard2", -6.4, 0.2, 2, 6.9), cam("pyard3", -6.4, -6.9, 2, 0.2)],
    floorY: (x, z) => x <= 6.6 || z > -0.9 ? 0 : z < -5.2 ? 3 : (-0.9 - z) / 4.3 * 3,
    build(k, s) {
      box(k, "pyard");
      k.ambient("#5e6e88", "#2e2a26", 1);
      k.lamp(7.6, 6, -4, "#ffb870", 16, { dist: 9 });
      k.lamp(-5.6, 2.6, 2, "#ff9a48", 12, { dist: 9 });
      k.lamp(5.4, 3.4, 5.4, "#cfe4ff", 14, { dist: 9 });
      this.sky = outdoors(k, 0.8);
      ACTS.pyard?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      this.sky(w, dt);
      ACTS.pyard?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "ya1", at: [8.65, -6], style: "metal", to: { room: "pupper", pos: [-5.7, 5.4], yaw: PI } },
      { id: "ya2", at: [8.65, 4.6], style: "metal", flag: "rider", lockMsg: ["\u8BC1\u7269\u5E93\u7684\u540E\u95E8\u3002\u9A6C\u7684\u8840\u628A\u95E8\u7F1D\u7CCA\u4F4F\u4E86\u3002", "\u8EAB\u540E\u7684\u8E44\u58F0\u505C\u4E86\u4E00\u4E0B\uFF0C\u53C8\u54CD\u8D77\u6765\u3002"], to: { room: "evidence", pos: [-2.1, 1.2], yaw: H } },
      { id: "ya3", at: [-5.2, -6.2], style: "stairs", flag: "rider", lockMsg: ["\u540A\u8D27\u4E95\u7684\u94C1\u76D6\u677F\uFF0C\u4E0A\u9762\u538B\u7740\u6574\u6574\u4E00\u7F51\u94C1\u6876\u3002", "\u5F97\u5148\u628A\u5B83\u540A\u5F00\u3002"], to: { room: "bonded", pos: [-5.9, 0], yaw: H } }
    ],
    items: [
      { id: "ya_shell", item: "shells", n: 6, pos: [7.4, 0, 6.2], at: [7.4, 6.2] },
      { id: "ya_44", item: "ammo44", n: 3, pos: [-5.6, 0, 5.8], at: [-5.6, 5.8] },
      { id: "ya_spray", item: "spray", pos: [5.2, 0, -6.3], at: [5.2, -6.3] },
      { id: "ya_green", item: "herbG", pos: [-5.8, 0, -3.9], at: [-5.8, -3.9] }
    ],
    spots: [
      { id: "lever", at: [0.2, -6.2], r: 0.7, t: ["\u540A\u673A\u7684\u62C9\u6746\u3002\u724C\u5B50\u4E0A\u5199\u7740\uFF1A\u201C\u653E\u8D27\u4E4B\u524D\u5148\u558A\u4E00\u58F0\u3002\u201D"], run: ACTS.pyard.lever },
      { id: "anchor", at: [0.2, -0.4], r: 1, when: "rider", t: ["\u914D\u91CD\u662F\u4E00\u679A\u94DC\u951A\u3002\u951A\u6746\u4E0A\u523B\u7740\uFF1A\u201C\u6D77\u5173\u5B98\u781D\uFF0C1898\u201D\u3002"], run: ACTS.pyard.anchor },
      look("stalls", -5.7, 2.6, 0.7, "\u4E94\u95F4\u9A6C\u53A9\u7684\u95E8\u662F\u4EBA\u6253\u5F00\u7684\u3002", "\u7B2C\u516D\u95F4\u4E0D\u662F\u3002"),
      look("trough", -2.6, 4.5, 0.7, "\u6C34\u662F\u7EA2\u7684\u3002", "\u5B83\u8FD8\u8BB0\u5F97\u8981\u6765\u8FD9\u91CC\u559D\u6C34\u3002"),
      look("gate", 0, 6.3, 0.7, "\u9662\u95E8\u4ECE\u91CC\u9762\u95E9\u6B7B\u4E86\uFF0C\u8FD8\u5806\u4E86\u6C99\u888B\u3002", "\u4ED6\u4EEC\u4E0D\u662F\u8981\u6321\u5916\u9762\u3002"),
      look("shoes", 3.6, 3.6, 0.6, "\u77F3\u58A9\u4E0A\u5168\u662F\u534A\u6708\u5F62\u7684\u7F3A\u53E3\u3002", "\u5B83\u505C\u4E0D\u4E0B\u6765\u7684\u65F6\u5019\uFF0C\u5C31\u649E\u5728\u8FD9\u91CC\u3002"),
      look("tower", 5.4, 5.6, 0.6, "\u4ECE\u9662\u5B50\u91CC\u80FD\u770B\u89C1\u949F\u697C\u7684\u4FA7\u9762\u3002"),
      { ...look("horse", -1.4, 1.4, 0.6, "\u9A6C\u548C\u4EBA\u957F\u5728\u4E86\u4E00\u8D77\u3002\u9A6C\u956B\u91CC\u7684\u9774\u5B50\u64E6\u5F97\u5F88\u4EAE\u3002", "\u9A6C\u9B03\u4E0A\u7F16\u7740\u4E00\u6839\u513F\u7AE5\u7528\u7684\u7EA2\u5934\u7EF3\u3002"), when: "rider" }
    ],
    enemies: [{ id: "boss", kind: "rider", hp: 1200, pos: [-5.6, 0.6], yaw: H, hidden: true }],
    ...ACTS.pyard?.hooks
  },
  evidence: {
    name: "\u8BC1\u7269\u5E93",
    area: 1,
    amb: "inside",
    surface: "stone",
    map: [2.9, 4, 1.4, 1.4],
    bounds: [-2.9, -2.4, 2.9, 2.4],
    cams: [cam("evidence1", -2.9, -2.4, 2.9, 2.4)],
    build(k, s) {
      box(k, "evidence");
      k.ambient("#7c8472", "#30281e", 0.78);
      k.lamp(-1, 2.6, -0.8, "#ffe0b0", 18, { shadow: true, spot: [-1, 0, -0.8], angle: 1.35, dist: 12 });
      k.lamp(1.4, 2.6, 1.2, "#ffe0b0", 14, { shadow: true, spot: [1.4, 0, 1.2], angle: 1.35, dist: 12 });
      k.lamp(2.4, 1.2, 1.6, "#60ffa0", 4, { dist: 4 });
      ACTS.evidence?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.evidence?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "ev1", at: [-2.65, 1.2], style: "metal", to: { room: "pyard", pos: [8, 4.6], yaw: -H } },
      { id: "ev2", at: [2.65, -1.2], style: "metal", bolt: "evopen", to: { room: "squad", pos: [-5.2, -1.6], yaw: H } }
    ],
    items: [
      { id: "ev_shell", item: "shells", n: 6, pos: [-0.6, 0.9, -2], at: [-0.6, -1.5] },
      { id: "ev_44", item: "ammo44", n: 3, pos: [0.4, 0.9, -2], at: [0.4, -1.5] },
      { id: "ev_note", file: "seized", pos: [2.3, 0.95, 1.2], at: [1.8, 1.2], ry: 0.4 },
      { id: "ev_blue", item: "herbB", pos: [-2.5, 0, -2], at: [-2.5, -2] }
    ],
    spots: [
      look("cooler", 1.8, 1.9, 0.5, "\u7EFF\u9053\u7684\u51B7\u85CF\u7BB1\u3002\u5C01\u6761\u5B8C\u597D\u3002\u7B7E\u6536\u5355\u4E0A\u4E09\u4E2A\u7A7A\u683C\uFF0C\u90FD\u6CA1\u6709\u4EBA\u7B7E\u3002", "\u91CC\u9762\u6709\u4E1C\u897F\u5728\u8F7B\u8F7B\u5730\u6572\u3002"),
      look("guns", -1.8, -1.5, 0.5, "\u67AA\u67DC\u7A7A\u4E86\u3002\u767B\u8BB0\u672C\u4E0A\u6BCF\u4E00\u652F\u90FD\u6709\u4EBA\u7B7E\u5B57\u9886\u8D70\u3002", "\u6CA1\u6709\u4E00\u652F\u7B7E\u8FD8\u3002"),
      look("voss", 2.1, -1.7, 0.5, "\u67DC\u5B50\u4E0A\u523B\u7740\uFF1A\u201C\u6C83\u65AF\u65E9\u5C31\u77E5\u9053\u3002\u201D", "\u523B\u5B57\u7684\u4EBA\u628A\u201C\u65E9\u5C31\u201D\u4E24\u4E2A\u5B57\u523B\u5F97\u6700\u6DF1\u3002"),
      look("box", 0.8, 0.9, 0.5, "\u4E00\u7BB1\u94A5\u5319\uFF0C\u6BCF\u4E00\u628A\u90FD\u7CFB\u7740\u5730\u5740\u3002", "\u90FD\u662F\u6709\u4EBA\u62A5\u4E86\u8B66\uFF0C\u518D\u4E5F\u6CA1\u6709\u4EBA\u53BB\u5F00\u95E8\u7684\u5730\u65B9\u3002"),
      look("toy", -2.2, 0.2, 0.5, "\u8BC1\u7269\u888B\u91CC\u662F\u4E00\u53EA\u5C0F\u5B69\u7684\u978B\u3002\u6807\u7B7E\uFF1A\u201C\u4E09\u53F7\u6E20\uFF0C\u4E5D\u6708\u4E8C\u5341\u4E09\u65E5\u3002\u201D")
    ],
    enemies: [{ id: "e1", kind: "crawler", pos: [-1.4, -1.2], yaw: H }],
    ...ACTS.evidence?.hooks
  },
  bonded: {
    name: "\u4FDD\u7A0E\u5730\u7A96",
    area: 1,
    amb: "inside",
    surface: "wet",
    map: [11.8, 6.4, 3.2, 1.9],
    bounds: [-6.9, -2.2, 6.9, 6],
    outline: [[-6.9, -2.2, 6.9, 2.2], [-1.6, 2.2, 1.6, 6]],
    cams: [cam("bonded1", -6.9, -2.2, 0, 2.2), cam("bonded2", 0, -2.2, 6.9, 6), cam("bonded2", -1.6, 2.2, 0, 6)],
    build(k, s) {
      box(k, "bonded");
      k.ambient("#647068", "#241e18", 0.72);
      k.lamp(-5.6, 2.2, 0, "#ffb870", 16, { dist: 9 });
      k.lamp(0, 1.8, 4.4, "#fff0c8", 30, { shadow: true, spot: [0.4, 0, 4.6], angle: 1.3, dist: 9 });
      k.lamp(5.6, 2.4, -0.8, "#cfe4ff", 14, { dist: 9 });
      k.lamp(0, 2.2, 0, "#ffb870", 10, { dist: 9 });
      ACTS.bonded?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.bonded?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "bo1", at: [-6.65, 0], style: "stairs", to: { room: "pyard", pos: [-5.2, -5.2], yaw: 0 } },
      { id: "bo2", at: [6.65, -1], style: "stairs", bolt: "cellar", to: { room: "longroom", pos: [7.5, -6.1], yaw: 0 } }
    ],
    items: [
      { id: "bo_note", file: "crate", pos: [0.7, 0.62, 4.3], at: [0.1, 4.3], ry: 0.4 },
      { id: "bo_44", item: "ammo44", n: 3, pos: [-1.3, 0.05, 5.6], at: [-1.1, 5.3] },
      { id: "bo_red", item: "herbR", pos: [5.6, 0.05, 1.7], at: [5.6, 1.7] },
      { id: "bo_green", item: "herbG", pos: [6, 0.05, 1.7], at: [6, 1.7] },
      { id: "bo_ammo", item: "ammo9", n: 10, pos: [-6.2, 0.05, -1.7], at: [-6.2, -1.7] }
    ],
    spots: [
      look("crates", 0, -1, 0.8, "\u767D\u8272\u7684\u8FD0\u8F93\u7BB1\uFF0C\u4E00\u4EBA\u957F\u3002\u76D6\u5B50\u4E0A\u6709\u4E00\u6392\u900F\u6C14\u5B54\u3002", "\u4F60\u642C\u8FC7\u3002\u4ED6\u4EEC\u544A\u8BC9\u4F60\u91CC\u9762\u662F\u8840\u6D46\uFF0C\u8981\u8F7B\u653E\u3002"),
      look("open", 0.1, 5.2, 0.6, "\u7BB1\u5B50\u662F\u4ECE\u91CC\u9762\u6491\u5F00\u7684\u3002\u5185\u58C1\u4E0A\u5168\u662F\u6307\u7532\u5370\u3002", "\u4E09\u9053\uFF0C\u9694\u5F00\u4E00\u70B9\uFF0C\u53C8\u4E24\u9053\u3002\u4E00\u904D\u4E00\u904D\uFF0C\u90FD\u662F\u4E00\u6837\u7684\u3002"),
      look("chalk", -1.1, 3, 0.6, "\u5899\u4E0A\u7684\u7C89\u7B14\u9053\uFF0C\u6BCF\u4E2A\u661F\u671F\u4E8C\u4E00\u9053\u3002\u4E8C\u5341\u516B\u9053\u3002", "\u4E8C\u5341\u516B\u662F\u4F60\u4E0A\u73ED\u7684\u6B21\u6570\u3002"),
      look("tide", 4.8, -1.7, 0.6, "\u6C34\u4F4D\u7EBF\u5728\u9F50\u8170\u7684\u5730\u65B9\u3002", "\u7BB1\u5B50\u6BCF\u6B21\u5728\u8FD9\u91CC\u505C\u4E00\u523B\u949F\uFF0C\u7B49 M \u7A97\u53E3\u76D6\u7AE0\u3002\u6DA8\u6F6E\u7684\u65F6\u5019\uFF0C\u4E5F\u662F\u4E00\u523B\u949F\u3002"),
      look("casks", 2.4, 1.7, 0.5, "\u9152\u6876\u4E0A\u7684\u5C01\u94C5\u8FD8\u662F 1921 \u5E74\u7684\u3002", "\u8FD9\u5EA7\u697C\u4E00\u76F4\u5F88\u4F1A\u5BF9\u5730\u5E95\u4E0B\u7684\u4E8B\u88C5\u4F5C\u4E0D\u77E5\u9053\u3002")
    ],
    enemies: [{ id: "e1", kind: "bloater", pos: [2, 0.2], yaw: -H }, { id: "e2", kind: "crawler", pos: [-1, 3.4], yaw: 0 }, { id: "e3", kind: "crawler", pos: [5, 1.4], yaw: -H }],
    ...ACTS.bonded?.hooks
  }
};

// ../../../../../home/user/machine_vision-test/game/web/src/rooms_upper.js
var UPPER = {
  underpass: {
    name: "\u6865\u6D1E\u8857",
    area: 2,
    amb: "street",
    surface: "wet",
    map: [-0.8, 9.9, 2.2, 4],
    bounds: [-8.6, -14, 4.8, 12.5],
    outline: [[-4.8, -14, 4.8, 12.5], [-8.6, -4, -4.8, 2]],
    cams: [cam("underpass1", -8.6, 0, 4.8, 12.5), cam("underpass2", -8.6, -14, 4.8, 0)],
    floorY: (x, z) => Math.min(2.4, Math.max(0, (12.5 - z) * 0.09)),
    build(k) {
      box(k, "underpass");
      k.ambient("#66788f", "#2e2c2a", 1.05);
      k.lamp(-6.8, 1.9, -1.2, "#ff8a38", 34, { dist: 9, flicker: true });
      k.lamp(0.4, 6, -1.4, "#dfe8ff", 60, { shadow: true, spot: [0.4, 0, -1.4], angle: 0.9, dist: 13 });
      k.lamp(2.5, 4.4, 8.6, "#ffb870", 34, { dist: 12 });
      k.lamp(-2, 6, -10.6, "#ffb060", 34, { dist: 12 });
      this.sky = outdoors(k, 0.8);
    },
    tick(w, dt) {
      this.sky(w, dt);
    },
    doors: [
      { id: "ud1", at: [0, 12.2], style: "double", to: { room: "police", pos: [0, -5.6], yaw: 0 } },
      { id: "ud2", at: [0, -13.6], style: "walk", to: { room: "chapel", pos: [-9, 8.8], yaw: PI } }
    ],
    items: [
      { id: "ud_shell", item: "shells", n: 4, pos: [-7.8, 0.94, 1.3], at: [-7.6, 1.2] },
      { id: "ud_red", item: "herbR", pos: [4.2, 0.62, 5.6], at: [4, 5.6] },
      { id: "ud_ammo", item: "ammo9", n: 8, pos: [-4, 1.95, -9], at: [-3.8, -9] }
    ],
    spots: [
      look("car", 2.9, -0.9, 0.7, "\u8F66\u60AC\u5728\u6865\u8FB9\u3002\u96E8\u5237\u8FD8\u5728\u52A8\u3002"),
      look("tents", -6.6, 0.9, 0.7, "\u5E10\u7BF7\u642D\u5F97\u5F88\u6574\u9F50\u3002\u95E8\u53E3\u653E\u7740\u4E00\u53CC\u64E6\u8FC7\u7684\u978B\u3002"),
      look("barrel", -6.8, -2.4, 0.7, "\u6CB9\u6876\u91CC\u70E7\u7684\u662F\u758F\u6563\u767B\u8BB0\u8868\u3002"),
      look("footprint", 0, -8.6, 0.7, "\u6E7F\u5730\u4E0A\u4E00\u4E32\u811A\u5370\u5F80\u5C71\u4E0A\u53BB\u3002\u5149\u7740\u811A\uFF0C\u6BCF\u4E00\u6B65\u90FD\u5F88\u6DF1\u3002")
    ],
    enemies: [{ id: "e1", kind: "shambler", pos: [-2.6, -1], yaw: 0 }, { id: "e2", kind: "worker", pos: [2.8, -8], yaw: 0 }, { id: "d1", kind: "dog", pos: [3.2, 3.4], yaw: -H, mode: "eat" }]
  },
  chapel: {
    name: "\u5723\u50CF\u8857",
    area: 2,
    amb: "street",
    surface: "wet",
    map: [0, 7, 5, 2.6],
    bounds: [-12, -9.5, 13.8, 10],
    outline: [[-12, 1.5, -6, 10], [-12, -5.5, 13.8, 1.5], [-2.2, -9.5, 2.2, -5.5]],
    cams: [cam("chapel1", -12, 1.5, -6, 10), cam("chapel2", -12, -9.5, 2.6, 1.5), cam("chapel3", 2.6, -5.5, 13.8, 1.5)],
    floorY: (x, z) => z < -6 ? 1.1 : z > -5.5 ? Math.min(1.6, Math.max(0, (x + 8) * 0.08)) : 1,
    build(k, s) {
      box(k, "chapel");
      k.ambient("#6c7e98", "#302c2a", 1.1);
      k.lamp(0, 2.8, -8.4, "#ffb050", 50, { dist: 13, flicker: true });
      k.lamp(-6.4, 4, -4.4, "#cfe4ff", 26, { dist: 11 });
      k.lamp(3.6, 4, -4.6, "#cfe4ff", 24, { dist: 11 });
      k.lamp(-9, 4, 7, "#ffb870", 22, { dist: 10 });
      k.lamp(12.4, 4, 0, "#cfe4ff", 22, { dist: 9 });
      this.sky = outdoors(k, 0.9);
      ACTS.chapel?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      this.sky(w, dt);
      ACTS.chapel?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "ch1", at: [-9, 9.65], style: "walk", to: { room: "underpass", pos: [0, -12.9], yaw: 0 } },
      { id: "ch2", at: [13.4, -2.6], style: "walk", to: { room: "forecourt", pos: [-9.8, 3], yaw: H } }
    ],
    items: [
      { id: "cp_note", file: "parish", pos: [0, 1.95, -8.7], at: [0, -8], ry: 0.4 },
      { id: "cp_spray", item: "spray", pos: [1.7, 1.1, -9], at: [1.7, -8.6] },
      { id: "cp_ammo", item: "ammo9", n: 15, pos: [11.8, 1.6, 0.8], at: [11.8, 0.8] },
      { id: "cp_green", item: "herbG", pos: [-6.6, 0.1, 0.9], at: [-6.6, 0.9] },
      { id: "cp_shell", item: "shells", n: 6, pos: [-1.8, 1.1, -9], at: [-1.7, -8.6] }
    ],
    spots: [
      look("view", -11.4, 0.2, 0.8, "\u77EE\u5899\u5916\u9762\u5C31\u662F\u4E0B\u57CE\u3002\u5E7F\u573A\u3001\u7535\u8F66\u5761\u3001\u65C5\u9986\u7684\u9713\u8679\u706F\u3002", "\u4ECA\u665A\u8D70\u8FC7\u7684\u8DEF\uFF0C\u4ECE\u8FD9\u91CC\u770B\u53EA\u6709\u5DF4\u638C\u90A3\u4E48\u5927\u3002"),
      look("kneel", -0.4, -3.2, 0.8, "\u4ED6\u4EEC\u8DEA\u5F97\u5F88\u6574\u9F50\u3002", "\u8D70\u6162\u4E00\u70B9\u3002\u522B\u5435\u4ED6\u4EEC\u3002"),
      look("bus", 4.2, -2.9, 0.7, "\u6821\u8F66\u3002\u8F66\u91CC\u4E00\u4E2A\u5B69\u5B50\u4E5F\u6CA1\u6709\u3002", "\u5EA7\u4F4D\u4E0A\u653E\u7740\u4E8C\u5341\u516D\u4E2A\u4E66\u5305\uFF0C\u6BCF\u4E00\u4E2A\u90FD\u7CFB\u597D\u4E86\u5E26\u5B50\u3002"),
      look("board", -2.6, -5, 0.6, "\u846C\u793C\u65F6\u95F4\u8868\u3002\u4E0A\u4E2A\u661F\u671F\u662F\u6BCF\u5468\u4E00\u573A\u3002", "\u6628\u5929\u662F\u6BCF\u5C0F\u65F6\u4E00\u573A\u3002\u6700\u540E\u4E00\u680F\u5199\u7740\uFF1A\u201C\u8BF7\u81EA\u5E26\u94C1\u9539\u3002\u201D"),
      look("candles", 1.2, -6.4, 0.6, "\u8721\u70DB\u8FD8\u5F88\u9AD8\u3002\u6709\u4EBA\u4E00\u76F4\u5728\u6362\u65B0\u7684\u3002", "\u6362\u8721\u70DB\u7684\u4EBA\u8DEA\u5728\u6700\u524D\u9762\uFF0C\u5DF2\u7ECF\u4E0D\u52A8\u4E86\u3002"),
      look("names", -8, -5, 0.6, "\u5899\u4E0A\u9489\u7740\u5199\u7ED9\u5931\u8E2A\u8005\u7684\u4FE1\u3002", "\u6709\u4E00\u5C01\u5199\u7ED9\u201C\u5468\u4E8C\u591C\u73ED\u7684\u53F8\u673A\u201D\u3002\u6CA1\u6709\u5199\u5185\u5BB9\uFF0C\u53EA\u6709\u4FE1\u5C01\u3002"),
      look("door", -10.6, 8.6, 0.6, "\u94DC\u95E8\u5916\u9762\u6709\u4E00\u4E32\u6E7F\u811A\u5370\uFF0C\u5F88\u5927\uFF0C\u8D64\u811A\u3002", "\u5B83\u6765\u8FC7\u95E8\u53E3\uFF0C\u7AD9\u4E86\u4E00\u4F1A\u513F\uFF0C\u53C8\u8D70\u4E86\u3002")
    ],
    enemies: [{ id: "e1", kind: "shambler", pos: [-1.3, -4.3], yaw: PI, mode: "eat" }, { id: "e2", kind: "shambler", pos: [0.2, -4.4], yaw: PI, mode: "eat" }, { id: "e3", kind: "nurse", pos: [1.5, -4.2], yaw: PI, mode: "eat" }, { id: "e4", kind: "runner", pos: [4.8, -3.6], yaw: -H, hidden: true }],
    ...ACTS.chapel?.hooks
  },
  forecourt: {
    name: "\u533B\u9662\u524D\u5EAD",
    area: 2,
    amb: "street",
    surface: "wet",
    map: [5.2, 7.2, 4.4, 2.6],
    bounds: [-11, -8, 11, 8],
    cams: [cam("forecourt1", -11, -0.6, 11, 8), cam("forecourt2", -11, -8, 11, -0.6)],
    floorY: (x, z) => z < -5.5 ? 0.15 : 0,
    build(k, s) {
      box(k, "forecourt");
      k.ambient("#6c7e98", "#302e2c", 1.12);
      k.lamp(0, 2.8, -6.8, "#eef6ff", 46, { dist: 13 });
      k.lamp(-6, 4, 4, "#ff9c4a", 30, { dist: 13 });
      k.lamp(7, 3, 2, "#ff2418", 14, { dist: 9 });
      k.lamp(-6.2, 2, -3.4, "#ffb870", 14, { dist: 9 });
      k.lamp(9, 4, -6, "#cfe4ff", 16, { dist: 9 });
      this.sky = outdoors(k, 0.9);
      ACTS.forecourt?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      this.sky(w, dt);
      ACTS.forecourt?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "fo1", at: [-10.6, 3], style: "walk", to: { room: "chapel", pos: [12.6, -2.6], yaw: -H } },
      { id: "fo2", at: [0, -7.65], style: "glass", to: { room: "atrium", pos: [0, 6.9], yaw: PI } }
    ],
    items: [
      { id: "fo_note", file: "medic", pos: [5.2, 0, -4.6], at: [5.2, -4.6], ry: 0.4 },
      { id: "fo_shell", item: "shells", n: 6, pos: [-7.6, 0.8, -1.5], at: [-7.6, -1.3] },
      { id: "fo_ammo", item: "ammo9", n: 12, pos: [9.7, 0, 1.6], at: [9.7, 1.6] },
      { id: "fo_red", item: "herbR", pos: [-9.8, 0, -7.2], at: [-9.8, -7.2] },
      { id: "fo_green", item: "herbG", pos: [-9.3, 0, -7.2], at: [-9.3, -7.2] }
    ],
    spots: [
      look("statue", 0, 3.9, 0.7, "\u5723\u827E\u683C\u5C3C\u4E1D\uFF0C\u62B1\u7740\u4E00\u53EA\u7F8A\u3002", "\u6709\u4EBA\u7ED9\u7F8A\u88F9\u4E86\u4E00\u4EF6\u75C5\u53F7\u670D\u3002\u53F7\u7801\u662F 05\u3002"),
      look("tape", -4, -4.8, 0.7, "\u5730\u4E0A\u56DB\u4E2A\u65B9\u5757\uFF1A\u7EFF\u3001\u9EC4\u3001\u7EA2\u3001\u9ED1\u3002", "\u9ED1\u8272\u7684\u90A3\u5757\u5F80\u5916\u7EED\u4E86\u4E09\u6B21\u80F6\u5E26\u3002"),
      look("ambulances", 5.4, 1.4, 0.8, "\u4E5D\u8F86\u6551\u62A4\u8F66\uFF0C\u4E5D\u526F\u7A7A\u62C5\u67B6\u3002", "\u6700\u540E\u90A3\u8F86\u7684\u8F66\u95E8\u4E0A\u5199\u7740\uFF1A\u201C\u522B\u518D\u9001\u6765\u4E86\u3002\u201D"),
      look("sign", 2.2, -5.2, 0.6, "\u9713\u8679\u706F\u53EA\u5269\u4E0B\u201CAGNES\u201D\u3002", "\u201C\u5723\u201D\u5B57\u5148\u706D\u7684\u3002"),
      look("ward", -1.8, -5.2, 0.6, "\u4E09\u697C\u6709\u4E00\u6392\u7A97\u6237\u900F\u7740\u7EA2\u5149\u3002C \u75C5\u533A\u3002", "\u6BCF\u4E2A\u661F\u671F\u4E8C\uFF0C\u4F60\u628A\u8F66\u505C\u5728\u90A3\u6392\u7A97\u6237\u5E95\u4E0B\u3002"),
      look("shutter", 10.2, -5.6, 0.8, "\u6551\u62A4\u8F66\u901A\u9053\u7684\u5377\u5E18\u843D\u7740\u3002\u9762\u677F\u5199\u7740\uFF1A\u201C\u5C01\u9501\u4E2D\u3002\u8D1F\u8D23\u4EBA\u5237\u5361\u89E3\u9664\u3002\u201D", "\u4ECE\u533B\u9662\u91CC\u9762\u80FD\u8D70\u5230\u53E6\u4E00\u5934\u3002")
    ],
    enemies: [{ id: "e1", kind: "nurse", pos: [-3.2, -2], yaw: 0 }, { id: "e2", kind: "patient", pos: [3.6, -3.4], yaw: -H }, { id: "e3", kind: "bloater", pos: [4.2, 5.4], yaw: -H }, { id: "e4", kind: "patient", pos: [-8.6, -5.8], yaw: H }],
    ...ACTS.forecourt?.hooks
  },
  atrium: {
    name: "\u5723\u827E\u683C\u5C3C\u4E1D \u95E8\u8BCA\u5927\u5385",
    area: 2,
    amb: "inside",
    surface: "stone",
    map: [5.6, 4, 3.4, 3],
    bounds: [-6.9, -7.9, 6.9, 7.9],
    outline: [[-5.2, -5.4, 6.9, 7.9], [-6.9, -0.4, -5.2, 7.9], [-6.9, -7.9, -5.3, -0.4], [-6.9, -7.9, 4.5, -5.6]],
    cams: [cam("atrium1", -6.9, 2.2, 6.9, 7.9), cam("atrium1", -6.9, -0.4, -5.2, 2.2), cam("atrium2", -6.9, -7.9, 4.5, -0.4), cam("atrium3", 1.6, -5.4, 6.9, 2.2), cam("atrium4", -5.2, -5.4, 1.6, 2.2)],
    floorY: (x, z) => z < -5.6 && x <= 4.5 ? 3.2 : x < -5.3 && z <= -0.4 ? (-0.4 - z) / 5.2 * 3.2 : 0,
    build(k, s) {
      box(k, "atrium");
      k.ambient("#8a968c", "#33332c", 0.88);
      k.lamp(0, 6.6, 0.5, "#cfdcf0", 70, { shadow: true, spot: [0, 0, 0.5], angle: 1.35, dist: 12 });
      k.lamp(-5.6, 2.8, 4, "#ffb870", 16, { dist: 9 });
      k.lamp(5.4, 2.8, 2, "#ff2418", 8, { dist: 9 });
      k.lamp(4, 2.8, -3.6, "#dff4d8", 18, { dist: 9 });
      k.lamp(-3.4, 2.8, -3, "#dff4d8", 16, { dist: 9 });
      k.lamp(-1, 5.6, -6.8, "#ffb870", 20, { dist: 9 });
      k.lamp(3.4, 2.8, 5.6, "#ffb870", 14, { dist: 9 });
      ACTS.atrium?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.atrium?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "at1", at: [0, 7.65], style: "glass", to: { room: "forecourt", pos: [0, -6.9], yaw: 0 } },
      { id: "at2", at: [-6.65, 3.2], style: "metal", to: { room: "hospital", pos: [-4, 2.3], yaw: PI } },
      { id: "at3", at: [6.65, 2], style: "metal", key: "staffCard", lockMsg: ["\u6551\u62A4\u8F66\u51FA\u53E3\u3002\u8BFB\u5361\u5668\u4EAE\u7740\u7EA2\u706F\uFF1A\u201C\u5168\u9662\u5C01\u9501\u3002C \u75C5\u533A\u8D1F\u8D23\u4EBA\u5237\u5361\u89E3\u9664\u3002\u201D", "\u5377\u5E18\u540E\u9762\u6709\u98CE\u3002\u5916\u9762\u662F\u901A\u7684\u3002"], useMsg: "\u5237\u4E86\u827E\u7433\xB7\u6C83\u65AF\u7684\u804C\u5458\u5361\u3002\u5E7F\u64AD\u91CC\u8BF4\uFF1A\u201C\u5C01\u9501\u89E3\u9664\u3002\u611F\u8C22\u60A8\u7684\u914D\u5408\u3002\u201D", to: { room: "viaduct", pos: [0, -12.6], yaw: 0 } },
      { id: "at4", at: [2.6, -7.65], style: "wood", flag: "kids", lockMsg: ["\u513F\u79D1\u3002\u95E8\u4E0A\u753B\u7740\u4E00\u4E2A\u592A\u9633\u3002\u724C\u5B50\u5199\u7740\uFF1A\u201C\u5DF2\u5C01\u95ED\u201D\u3002", "\u4ECE\u91CC\u9762\u95E9\u4E0A\u7684\u3002"], to: { room: "kids", pos: [1.5, 2.5], yaw: PI } }
    ],
    items: [
      { id: "at_ribbon", item: "ribbon", n: 2, pos: [0.9, 1.08, 1.6], at: [0.9, 2.5] },
      { id: "at_ammo", item: "ammo9", n: 12, pos: [6.2, 0, -4.9], at: [5.9, -4.7] },
      { id: "at_green", item: "herbG", pos: [-6.4, 0, 7.3], at: [-6.4, 7.3] },
      { id: "at_shell", item: "shells", n: 8, pos: [-6.4, 3.2, -7.3], at: [-6.4, -7.3] },
      { id: "at_44", item: "ammo44", n: 6, pos: [4, 3.2, -6.2], at: [3.9, -6.4] }
    ],
    spots: [
      { id: "type", at: [-0.9, 2.5], r: 0.55, run: ACTS.atrium.type },
      chest([-2.2, 1.4], 0.55),
      look("mic", 2.1, 0.6, 0.5, "\u5E7F\u64AD\u8BDD\u7B52\u6CA1\u6709\u5173\u3002\u7EBF\u8DEF\u6765\u81EA\u4E09\u697C\u624B\u672F\u5BA4\u3002", "\u5979\u5728\u54FC\u4E00\u9996\u6447\u7BEE\u66F2\u3002\u6574\u680B\u697C\u90FD\u542C\u5F97\u89C1\u3002"),
      look("boats", 0, -1.8, 0.6, "\u4E0A\u5343\u53EA\u7EB8\u8239\uFF0C\u90FD\u662F\u75C5\u5386\u7EB8\u6298\u7684\u3002", "\u6BCF\u4E00\u53EA\u4E0A\u9762\u90FD\u5199\u7740\u4E00\u4E2A\u540D\u5B57\u3002"),
      look("beds", 3.4, -1.9, 0.6, "\u4ED6\u4EEC\u90FD\u7ED1\u7740\uFF0C\u90FD\u7761\u7740\u3002", "\u547C\u5438\u8DDF\u7740\u6B4C\u58F0\u8D70\u3002\u4E00\u8D77\u5438\uFF0C\u4E00\u8D77\u547C\u3002"),
      look("donors", -6.2, 5.4, 0.7, "\u6350\u8D60\u8005\u540D\u5F55\u3002\u6700\u5927\u7684\u4E00\u5757\u94DC\u724C\uFF1A\u7EFF\u9053\u5236\u836F\u3002", "\u64E6\u5F97\u6BD4\u5723\u50CF\u8FD8\u4EAE\u3002"),
      look("plan", 4.9, 6.4, 0.6, "\u697C\u5C42\u7D22\u5F15\uFF1A\u4E00\u697C\u6025\u8BCA\u3001\u75C5\u6848\u5BA4\u3002\u4E8C\u697C\u513F\u79D1\uFF0C\u5DF2\u5C01\u95ED\u3002\u4E09\u697C C \u75C5\u533A\u3001\u624B\u672F\u5BA4\u3002\u5730\u4E0B\u4E00\u5C42\u505C\u5C38\u95F4\u3002"),
      look("closed", 0.6, -6.8, 0.7, "\u4E8C\u697C\u5C01\u95ED\u901A\u77E5\uFF0C\u7EFF\u9053\u5236\u836F\u7B7E\u53D1\uFF0C\u65E5\u671F\u662F\u4E5D\u6708\u4E8C\u5341\u4E00\u65E5\u3002", "\u4E0B\u9762\u6709\u5B69\u5B50\u7684\u5B57\uFF1A\u201C\u6211\u4EEC\u8FD8\u5728\u91CC\u9762\u201D\u3002"),
      look("window", -1, -4.8, 0.6, "\u836F\u623F\u7A97\u53E3\u3002\u73BB\u7483\u4E0A\u8D34\u7740\uFF1A\u201C\u9547\u9759\u5242\u4F18\u5148\u4F9B\u5E94 C \u75C5\u533A\u3002\u201D")
    ],
    enemies: [{ id: "e1", kind: "nurse", pos: [-2.6, -1.6], yaw: 0 }, { id: "p1", kind: "patient", pos: [4.6, -1.2], yaw: 0, when: "matron" }, { id: "p2", kind: "patient", pos: [2.4, -2.2], yaw: 0, when: "matron" }, { id: "p3", kind: "patient", pos: [-3.2, -2], yaw: 0, when: "matron" }, { id: "p4", kind: "nurse", pos: [3, 3.4], yaw: -H, when: "matron" }],
    ...ACTS.atrium?.hooks
  },
  kids: {
    name: "\u4E8C\u697C \u513F\u79D1",
    area: 2,
    amb: "safe",
    surface: "wood",
    map: [5.8, 2, 2.6, 1.7],
    bounds: [-4.4, -3.3, 4.4, 3.3],
    outline: [[-4.4, -3.3, 1.4, 3.3], [1.4, -0.6, 4.4, 3.3], [1.9, -3.3, 4.4, -0.5]],
    cams: [cam("kids1", -4.4, -3.3, 1.4, 3.3), cam("kids2", 1.4, -3.3, 4.4, 3.3)],
    build(k, s) {
      box(k, "kids");
      k.ambient("#5e6c8c", "#262630", 0.85);
      k.lamp(-1.4, 2.7, 0.2, "#8fb0ff", 16, { shadow: true, spot: [-1.4, 0, 0.2], angle: 1.35, dist: 12 });
      k.lamp(3.1, 0.8, -2, "#ffb060", 9, { dist: 5 });
      k.lamp(-3.8, 1.6, 0.6, "#cfe4ff", 8, { dist: 9 });
      k.lamp(2.6, 2, 2.4, "#8fb0ff", 8, { dist: 9 });
      ACTS.kids?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.kids?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "kd1", at: [-4.15, 0.6], style: "metal", flag: "never", lockMsg: ["\u7535\u68AF\u53C8\u4E0B\u53BB\u4E86\u3002\u6309\u94AE\u6309\u4E0B\u53BB\uFF0C\u6CA1\u6709\u53CD\u5E94\u3002", "\u5F97\u627E\u522B\u7684\u8DEF\u3002"], to: { room: "hstair", pos: [-0.75, -2.4], yaw: 0 } },
      { id: "kd2", at: [1.5, 3.05], style: "wood", bolt: "kids", to: { room: "atrium", pos: [2.6, -6.9], yaw: 0 } }
    ],
    items: [
      { id: "kd_note", file: "holt", pos: [3.6, 0.5, -2.6], at: [3.2, -2.2], ry: 0.4 },
      { id: "kd_green", item: "herbG", pos: [4, 0, 3], at: [4, 3] },
      { id: "kd_blue", item: "herbB", pos: [-4, 0, -0.9], at: [-4, -0.9] },
      { id: "kd_ammo", item: "ammo9", n: 12, pos: [2.4, 0.6, -3], at: [2.5, -2.6] }
    ],
    spots: [
      { id: "xylo", at: [-0.8, 1.2], r: 0.7, t: ["\u4E00\u67B6\u6728\u7434\u3002\u7434\u952E\u4E0A\u7684\u989C\u8272\u6709\u56DB\u79CD\u8FD8\u770B\u5F97\u6E05\uFF1A\u7EA2\u3001\u9EC4\u3001\u7EFF\u3001\u84DD\u3002", "\u5899\u4E0A\u753B\u7740\u524D\u4E24\u53E5\u3002\u7B2C\u4E09\u53E5\u662F\u7A7A\u7684\u3002"], run: ACTS.kids.xylo },
      look("boats", -2.4, -1.3, 0.7, "\u5899\u4E0A\u753B\u7740\u4E00\u6392\u6392\u5C0F\u8239\u3002", "\u7B2C\u4E00\u6392\uFF1A\u7EA2\u3001\u9EC4\u3001\u7EFF\u3001\u84DD\u3002\u7B2C\u4E8C\u6392\uFF1A\u9EC4\u3001\u9EC4\u3001\u7EFF\u3001\u7EA2\u3002\u7B2C\u4E09\u6392\u8FD8\u6CA1\u6709\u753B\u3002"),
      look("beds", -2.7, 1.8, 0.6, "\u516D\u5F20\u5C0F\u5E8A\u3002\u4E94\u5F20\u7684\u540D\u724C\u6458\u6389\u4E86\u3002", "\u5269\u4E0B\u4E00\u5F20\u5199\u7740\uFF1A\u201C\u5C0F\u6EE1\uFF0C7 \u5C81\u201D\u3002"),
      look("nest", 3.2, -1.5, 0.6, "\u5E8A\u5355\u56F4\u6210\u4E00\u4E2A\u7A9D\u3002\u5899\u4E0A\u91CF\u7740\u8EAB\u9AD8\uFF0C\u6700\u8FD1\u4E00\u9053\u662F\u5341\u6708\u5341\u4E00\u65E5\u3002", "\u6709\u4EBA\u6BCF\u5929\u90FD\u7ED9\u5979\u91CF\u3002"),
      look("shoes", 2.8, -2.9, 0.5, "\u4E00\u53CC\u56DB\u5341\u7801\u7684\u62A4\u58EB\u978B\uFF0C\u6446\u5F97\u5F88\u6574\u9F50\u3002", "\u5979\u5750\u5728\u8FD9\u91CC\u503C\u4E86\u4E09\u4E2A\u661F\u671F\u7684\u591C\u73ED\uFF0C\u6CA1\u6709\u767B\u8BB0\u8FC7\u3002"),
      look("sky", 0.9, 0.9, 0.5, "\u5929\u82B1\u677F\u4E0A\u662F\u8367\u5149\u7684\u661F\u661F\u3002", "\u5173\u4E86\u706F\u624D\u770B\u5F97\u89C1\u3002"),
      look("lift", -3.6, -0.4, 0.5, "\u5C01\u6761\u662F\u4ECE\u91CC\u9762\u6495\u5F00\u7684\u3002", "\u5C01\u6761\u4E0A\u7684\u7B7E\u540D\u662F\u7EFF\u9053\u7684\u4EBA\u3002"),
      look("window", -1, -1.6, 0.4, "\u7A97\u5916\u80FD\u770B\u89C1\u524D\u5EAD\uFF0C\u548C\u4E00\u957F\u6392\u7A7A\u4E86\u7684\u6551\u62A4\u8F66\u3002")
    ],
    enemies: [{ id: "e1", kind: "patient", pos: [-3.6, 1.6], yaw: H, when: "xylo" }, { id: "e2", kind: "patient", pos: [-3.6, 0.6], yaw: H, when: "xylo" }],
    ...ACTS.kids?.hooks
  },
  viaduct: {
    name: "\u8DE8\u7EBF\u6865\u68C0\u67E5\u7AD9",
    area: 3,
    amb: "street",
    surface: "wet",
    map: [0, 0, 2, 4.2],
    bounds: [-9.5, -14, 5.5, 9],
    outline: [[-5.5, -14, 5.5, 9], [-9.5, -4, -5.5, 1]],
    cams: [cam("viaduct1", -5.5, -14, 5.5, -1.6), cam("viaduct2", -9.5, -4, 5.5, 9)],
    floorY: (x, z) => Math.min(1.8, Math.max(0, (9 - z) * 0.08)),
    build(k, s) {
      box(k, "viaduct");
      k.ambient("#66788f", "#2e2c2a", 1.05);
      k.lamp(-7.6, 2.6, -1.6, "#ffc070", 34, { dist: 9 });
      k.lamp(4.4, 4, 7.2, "#ffb870", 34, { dist: 11 });
      k.lamp(0, 4.6, -10, "#cfe4ff", 26, { dist: 12 });
      k.lamp(0, 4.4, 1, "#cfe4ff", 20, { dist: 11 });
      this.sky = outdoors(k, 0.6);
      ACTS.viaduct?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      this.sky(w, dt);
      ACTS.viaduct?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "vi1", at: [0, -13.65], style: "metal", flag: "never", lockMsg: ["\u6551\u62A4\u8F66\u51FA\u53E3\u7684\u5377\u5E18\u5DF2\u7ECF\u843D\u4E0B\u6765\u4E86\u3002\u5916\u9762\u6CA1\u6709\u8BFB\u5361\u5668\u3002"], to: { room: "atrium", pos: [5.9, 2], yaw: -H } },
      { id: "vi2", at: [5.2, 6.4], style: "metal", key: "parkKey", lockMsg: ["\u5965\u5C14\u5FB7\u516C\u56ED\u7684\u94C1\u95E8\u3002\u9501\u82AF\u662F\u65B0\u6362\u7684\u3002", "\u724C\u5B50\u4E0A\u5199\u7740\uFF1A\u201C\u94A5\u5319\u7531\u68C0\u67E5\u7AD9\u4FDD\u7BA1\u3002\u201D"], useMsg: "\u9501\u82AF\u8F6C\u52A8\u4E86\u3002\u94C1\u95E8\u5411\u91CC\u63A8\u5F00\uFF0C\u843D\u53F6\u6D8C\u4E86\u51FA\u6765\u3002", to: { room: "park", pos: [-5.5, 1.4], yaw: H } }
    ],
    items: [
      { id: "vi_key", item: "parkKey", pos: [-8.2, 1.55, -2.6], at: [-7.9, -1.7], scale: 1.5 },
      { id: "vi_note", file: "kovac", pos: [-8.8, 1.55, -2.6], at: [-8.7, -1.7], ry: 0.4 },
      { id: "vi_ammo", item: "ammo9", n: 15, pos: [-9.1, 0.7, 0.3], at: [-8.9, 0.2] },
      { id: "vi_shell", item: "shells", n: 4, pos: [4.6, 1.4, -8], at: [4.5, -7.8] },
      { id: "vi_green", item: "herbG", pos: [-4.9, 0.1, 7.9], at: [-4.9, 7.9] }
    ],
    spots: [
      look("kovacs", -7.1, -1.9, 0.6, "\u79D1\u74E6\u5947\u8B66\u5B98\u3002\u4ED6\u5750\u5F97\u5F88\u76F4\uFF0C\u624B\u67AA\u653E\u5728\u767B\u8BB0\u7C3F\u65C1\u8FB9\u3002", "\u5B50\u5F39\u4E00\u53D1\u6CA1\u5C11\u3002\u4ED6\u662F\u88AB\u51BB\u6B7B\u7684\uFF0C\u6216\u8005\u662F\u7D2F\u6B7B\u7684\u3002"),
      look("photos", -4.9, 3.6, 0.7, "\u94C1\u4E1D\u7F51\u4E0A\u5939\u7740\u51E0\u767E\u5F20\u8BC1\u4EF6\u7167\u3002", "\u62FF\u8D70\u7167\u7247\u7684\u4EBA\uFF0C\u8BF4\u597D\u4E86\u5230\u7801\u5934\u8FD8\u7ED9\u4ED6\u4EEC\u3002"),
      look("tanker", -0.6, -3.8, 0.7, "\u6CB9\u7F50\u8F66\u6A2A\u5728\u6865\u4E0A\u3002\u7F50\u4F53\u4E0A\u5370\u7740\u7EFF\u9053\u7684\u53F6\u5B50\u3002", "\u6D41\u51FA\u6765\u7684\u4E0D\u662F\u6CB9\u3002"),
      look("wall", 2, -6.2, 0.6, "\u6C34\u6CE5\u58A9\u4E0A\u5199\u7740\uFF1A\u201C\u522B\u56DE\u533B\u9662\u3002\u201D", "\u4E0B\u9762\u662F\u53E6\u4E00\u4E2A\u4EBA\u7684\u5B57\uFF1A\u201C\u6211\u5973\u513F\u5728\u90A3\u91CC\u3002\u201D"),
      look("up", 1, -12.4, 0.7, "\u5377\u5E18\u5728\u8EAB\u540E\u843D\u5230\u4E86\u5E95\u3002", "\u4E09\u697C\u7684\u7EA2\u706F\u8FD8\u4EAE\u7740\u3002\u6B4C\u58F0\u6CA1\u6709\u4E86\u3002"),
      look("lamp", 4.4, 7.4, 0.6, "\u516C\u56ED\u7684\u8DEF\u706F\u8FD8\u4EAE\u7740\u3002\u518D\u5F80\u4E0B\u662F\u6D77\u3002"),
      look("view", 4.6, -6.5, 0.7, "\u4ECE\u8FD9\u91CC\u80FD\u770B\u89C1\u6574\u5EA7\u8001\u57CE\u3002\u574E\u7EB3\u91CC\u8857\u5C31\u5728\u6D77\u8FB9\u90A3\u4E00\u6392\u5C4B\u9876\u4E0B\u9762\u3002", "\u8D70\u8FC7\u6765\u7684\u8DEF\uFF0C\u6BD4\u770B\u4E0A\u53BB\u957F\u3002")
    ],
    enemies: [{ id: "e1", kind: "dog", pos: [2.6, -3], yaw: 0, mode: "eat" }, { id: "e2", kind: "dog", pos: [3.4, -3.6], yaw: -H, mode: "eat" }, { id: "e3", kind: "shambler", pos: [-3.6, 5.6], yaw: 0 }, { id: "e4", kind: "runner", pos: [4.4, 1.2], yaw: -H, when: "got_parkKey" }],
    ...ACTS.viaduct?.hooks
  }
};

// ../../../../../home/user/machine_vision-test/game/web/src/rooms_lab_a.js
var LAB_A = {
  intake: {
    name: "\u6536\u8D27\u4E0E\u6D17\u6D88",
    area: 4,
    amb: "inside",
    surface: "stone",
    map: [6.2, 7.2, 1.6, 3],
    bounds: [-3.9, -8.9, 3.9, 9],
    outline: [[-3.4, 4.2, 3.4, 9], [-1.2, -1, 1.2, 4.2], [-3.9, -8.9, 3.9, -1]],
    cams: [cam("intake1", -3.4, 0.6, 3.4, 9), cam("intake2", -3.9, -8.9, 3.9, 0.6)],
    build(k, s) {
      box(k, "intake");
      k.ambient("#8c9490", "#34302a", 0.85);
      k.lamp(0, 3, 6.6, "#ffb870", 22, { shadow: true, spot: [0, 0, 6.6], angle: 1.35, dist: 12 });
      k.lamp(0, 2.6, 1.6, "#f2f8ff", 22, { shadow: true, spot: [0, 0, 1.6], angle: 1.35, dist: 12 });
      k.lamp(0, 2.9, -4.6, "#fff0d8", 30, { shadow: true, spot: [0, 0, -4.6], angle: 1.35, dist: 12 });
      k.lamp(0, 1.2, -5, "#ffb040", 10, { dist: 6 });
      ACTS.intake?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.intake?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "in1", at: [0, 8.7], style: "metal", to: { room: "basin", pos: [-6, -4.6], yaw: 0 } },
      { id: "in2", at: [0, -8.65], style: "lab", flag: "band", lockMsg: ["\u73BB\u7483\u95E8\u6CA1\u6709\u628A\u624B\u3002\u95E8\u8FB9\u4E00\u5708\u7425\u73C0\u8272\u7684\u706F\uFF0C\u6697\u7740\u3002", "\u201C\u8BF7\u5148\u767B\u8BB0\u3002\u201D"], to: { room: "shaft", pos: [0, 7.2], yaw: PI } }
    ],
    items: [
      { id: "in_note", file: "intakeLog", pos: [-2, 1, 6], at: [-1, 6], ry: 0.4 },
      { id: "in_ammo", item: "ammo9", n: 12, pos: [3.4, 0.45, -2.2], at: [3, -2.2] },
      { id: "in_blue", item: "herbB", pos: [-3, 0, 4.8], at: [-3, 4.8] }
    ],
    spots: [
      { id: "gate", at: [0, -4], r: 0.8, t: ["\u767B\u8BB0\u53F0\u4EAE\u7740\u3002\u53F0\u9762\u4E0A\u6709\u4E00\u4E2A\u624B\u638C\u7684\u8F6E\u5ED3\u3002"], run: ACTS.intake.gate },
      look("boxes", -1.1, 8.2, 0.6, "\u767D\u8272\u8FD0\u8F93\u7BB1\u3002\u548C\u4F60\u6BCF\u4E2A\u661F\u671F\u4E8C\u642C\u7684\u4E00\u6837\u3002", "\u4F60\u4ECE\u6765\u6CA1\u6709\u89C1\u8FC7\u5B83\u4EEC\u88AB\u6253\u5F00\u7684\u8FD9\u4E00\u5934\u3002"),
      look("steps", 0, 1.6, 0.6, "\u4E00\u884C\u6E7F\u811A\u5370\u8D70\u8FDB\u6765\u3002\u6CA1\u6709\u8D70\u51FA\u53BB\u7684\u3002"),
      look("shoes", -2.8, -3.4, 0.6, "\u4E09\u5341\u591A\u53CC\u978B\uFF0C\u6BCF\u53CC\u90FD\u914D\u7740\u53F7\u7801\u724C\u3002", "\u724C\u5B50\u4E0A\u5199\u7740\uFF1A\u201C\u8BF7\u4E8E\u79BB\u5F00\u65F6\u9886\u53D6\u3002\u201D"),
      look("slogan", 2.8, -4.6, 0.6, "\u5899\u4E0A\u5199\u7740\uFF1A\u201C\u8BA9\u4F60\u91CD\u65B0\u50CF\u4F60\u81EA\u5DF1\u3002\u201D"),
      look("lily", 2.9, -7, 0.5, "\u767D\u767E\u5408\u662F\u771F\u7684\uFF0C\u6362\u8FC7\u6C34\u3002", "\u5916\u9762\u6B7B\u4E86\u4E00\u5EA7\u57CE\uFF0C\u8FD9\u91CC\u8FD8\u6709\u4EBA\u6362\u6C34\u3002")
    ],
    enemies: [{ id: "e1", kind: "worker", pos: [1.6, 5.4], yaw: 0 }],
    ...ACTS.intake?.hooks
  },
  shaft: {
    name: "\u4E2D\u592E\u7AD6\u4E95",
    area: 4,
    amb: "inside",
    surface: "stone",
    map: [5, 3.2, 4, 3.9],
    bounds: [-8.4, -8.4, 8.4, 8.4],
    outline: [[-5.9, 5.4, 5.9, 8.4], [5.4, -5.9, 8.4, 5.9], [-5.9, -8.4, 5.9, -5.4], [-8.4, -5.9, -5.4, 5.9]],
    cams: [cam("shaft1", -6, 3.2, 6, 8.4), cam("shaft2", -8.4, -3, -4.6, 8.4), cam("shaft3", 4.6, -3, 8.4, 8.4), cam("shaft4", -8.4, -8.4, 8.4, -3), { plate: "shaft5", cine: true }],
    build(k, s) {
      box(k, "shaft");
      k.ambient("#8aa09c", "#2e302e", 0.88);
      k.lamp(0, 3, 6.9, "#dff6f0", 26, { dist: 10 });
      k.lamp(0, 3, -6.9, "#dff6f0", 24, { dist: 10 });
      k.lamp(6.9, 3, 0, "#dff6f0", 26, { dist: 10 });
      k.lamp(-6.9, 3, 0, "#dff6f0", 26, { dist: 10 });
      k.lamp(0, 2.4, 0, "#ffe6b0", 30, { dist: 9 });
      ACTS.shaft?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.shaft?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "sh1", at: [0, 8.15], style: "lab", to: { room: "intake", pos: [0, -7.7], yaw: 0 } },
      { id: "sh2", at: [-5.763, 5.763], style: "lab", flag: "band", to: { room: "lounge", pos: [4.9, 1.6], yaw: -H } },
      { id: "sh3", at: [-8.15, 0], style: "lab", flag: "subject", lockMsg: ["\u4F4E\u6E29\u751F\u7269\u7FFC\u3002\u706F\u5708\u662F\u9752\u8272\u7684\u3002", "\u201C\u4EC5\u9650\u53D7\u8BD5\u8005\u53CA\u4E09\u7EA7\u4EE5\u4E0A\u4EBA\u5458\u3002\u201D"], to: { room: "cold", pos: [6.8, 2.6], yaw: -H } },
      { id: "sh4", at: [-5.763, -5.763], style: "lab", flag: "thaw", lockMsg: ["\u4F4E\u6E29\u7FFC\u7684\u53E6\u4E00\u5934\u3002\u95E8\u7F1D\u91CC\u5168\u662F\u51B0\u3002"], to: { room: "cold", pos: [6.8, -2.6], yaw: -H } },
      { id: "sh5", at: [0, -8.15], style: "lab", flag: "spec", lockMsg: ["\u6807\u672C\u5385\u3002\u706F\u5708\u662F\u7EA2\u8272\u7684\uFF0C\u800C\u4E14\u4ECE\u91CC\u9762\u9501\u4E0A\u4E86\u3002"], to: { room: "lab", pos: [0.8, 8.9], yaw: PI } },
      { id: "sh6", at: [5.763, -5.763], style: "lab", flag: "subject", lockMsg: ["\u6E29\u5BA4\u7FFC\u3002\u706F\u5708\u662F\u9752\u8272\u7684\u3002"], to: { room: "grow", pos: [-4.9, 7.4], yaw: H } },
      { id: "sh7", at: [8.15, 0], style: "metal", flag: "evac", lockMsg: ["\u76F4\u8FBE\u7801\u5934\u7684\u5347\u964D\u673A\u3002\u9762\u677F\u5199\u7740\uFF1A\u201C04 \u53F7\u9879\u76EE\u8FDB\u884C\u4E2D\uFF0C\u7981\u6B62\u64A4\u79BB\u3002\u201D"], to: { room: "pier", pos: [-9.7, -0.9], yaw: H } },
      { id: "sh8", at: [5.763, 5.763], style: "lab", key: "staffCard", lockMsg: ["\u95E8\u724C\uFF1A\u201C\u9879\u76EE\u8054\u7EDC\u5458 \u827E\u7433\xB7\u6C83\u65AF\u201D\u3002\u65E7\u5F0F\u8BFB\u5361\u5668\uFF0C\u6CA1\u6709\u6362\u6210\u624B\u73AF\u3002"], to: { room: "voss", pos: [-2.9, 1.2], yaw: H } }
    ],
    items: [
      { id: "sh_ammo", item: "ammo9", n: 14, pos: [3.6, 0, 7.2], at: [3.4, 6.9] },
      { id: "sh_44", item: "ammo44", n: 3, pos: [-2.6, 0, -6.9], at: [-2.6, -6.9] },
      { id: "sh_green", item: "herbG", pos: [2.4, 0, -6.9], at: [2.4, -6.9] }
    ],
    spots: [
      { id: "ring", at: [-3.4, -6.9], r: 0.6, t: ["\u9632\u706B\u9694\u65AD\u7684\u624B\u52A8\u5F00\u5173\u3002\u724C\u5B50\u5199\u7740\uFF1A\u201C\u4EC5\u53EF\u7531\u5185\u4FA7\u89E3\u9664\u3002\u201D"], run: ACTS.shaft.ring },
      { id: "intercom", at: [2.6, 6.9], r: 0.6, t: ["\u5899\u4E0A\u7684\u5BF9\u8BB2\u673A\u3002\u7EFF\u706F\u4EAE\u7740\uFF0C\u6709\u4EBA\u5728\u542C\u3002"], run: ACTS.shaft.intercom },
      look("tree", 0, 6.1, 0.7, "\u4E00\u68F5\u6D3B\u7684\u6A44\u6984\u6811\uFF0C\u5728\u5730\u4E0B\u4E8C\u5341\u516B\u7C73\u3002", "\u6811\u5E72\u4E0A\u9489\u7740\u94DC\u724C\uFF1A\u201C\u5341\u4E8C\u5C81\u3002\u4E0E\u672C\u9879\u76EE\u540C\u9F84\u3002\u201D"),
      look("sheet", 4.4, -5.4, 0.6, "\u5E8A\u5355\u62E7\u6210\u7684\u7EF3\u5B50\uFF0C\u4E00\u76F4\u5782\u5230\u770B\u4E0D\u89C1\u7684\u5730\u65B9\u3002", "\u7EF3\u5B50\u6CA1\u6709\u65AD\u3002\u662F\u5230\u5934\u4E86\u3002"),
      look("window", -1.6, -6.6, 0.6, "\u9AD8\u5904\u90A3\u6392\u73BB\u7483\u540E\u9762\u5750\u7740\u4E00\u4E2A\u4EBA\u3002", "\u5979\u5728\u770B\u4F60\u3002"),
      look("names", -6, 3.8, 0.6, "\u5730\u4E0A\u5D4C\u7740\u5B57\uFF1A\u63A5\u5F85\u3001\u4F4E\u6E29\u3001\u6807\u672C\u3001\u6E29\u5BA4\u3001\u75C5\u623F\u3001\u5347\u964D\u3002", "\u201C\u75C5\u623F\u201D\u4E24\u4E2A\u5B57\u662F\u540E\u6765\u6362\u4E0A\u53BB\u7684\uFF0C\u989C\u8272\u6D45\u4E00\u70B9\u3002"),
      look("down", 6.7, 1.9, 0.5, "\u4E0B\u9762\u8FD8\u6709\u4E94\u5C42\uFF0C\u706F\u4E00\u5C42\u4E00\u5C42\u5F80\u4E0B\u706D\u3002", "\u6700\u5E95\u4E0B\u662F\u6811\u6839\u3002")
    ],
    enemies: [{ id: "e1", kind: "patient", pos: [6.6, 3.4], yaw: 0 }, { id: "e2", kind: "worker", pos: [-6.4, -5], yaw: H }, { id: "v1", kind: "runner", pos: [-3.4, -7], yaw: H, when: "evac" }, { id: "v2", kind: "patient", pos: [3.4, -7], yaw: -H, when: "evac" }, { id: "v3", kind: "runner", pos: [7, -3.6], yaw: 0, when: "evac" }],
    ...ACTS.shaft?.hooks
  },
  lounge: {
    name: "\u63A5\u5F85\u5385\u4E0E\u5458\u5DE5\u9910\u5385",
    safe: true,
    area: 4,
    amb: "safe",
    surface: "stone",
    map: [1.8, 6.4, 2.9, 1.9],
    bounds: [-5.9, -3.9, 5.9, 3.9],
    outline: [[-5.9, -3.9, 2.5, 3.9], [2.5, -0.5, 5.9, 3.9]],
    cams: [cam("lounge1", -1.5, -3.9, 5.9, 3.9), cam("lounge2", -5.9, -3.9, -1.5, 3.9)],
    build(k, s) {
      box(k, "lounge");
      k.ambient("#8c9490", "#3a3026", 0.85);
      k.lamp(-5, 2.2, 0, "#6fc0a8", 20, { dist: 9 });
      k.lamp(-1.6, 2.8, 0.6, "#ffd8a0", 26, { shadow: true, spot: [-1.6, 0, 0.6], angle: 1.35, dist: 12 });
      k.lamp(3.8, 2.8, 1.6, "#ffd8a0", 20, { shadow: true, spot: [3.8, 0, 1.6], angle: 1.35, dist: 12 });
      ACTS.lounge?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.lounge?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "lg1", at: [5.65, 1.6], style: "lab", to: { room: "shaft", pos: [-5.1, 5.1], yaw: PI * 0.75 } }
    ],
    items: [
      { id: "lg_ribbon", item: "ribbon", n: 3, pos: [-0.4, 0.78, 0.6], at: [-0.4, 1.6] },
      { id: "lg_spray", item: "spray", pos: [1.9, 0.95, -2.6], at: [1.2, -2.6] },
      { id: "lg_green", item: "herbG", pos: [-5.4, 0, 3.4], at: [-5.4, 3.4] },
      { id: "lg_red", item: "herbR", pos: [-4.9, 0, 3.5], at: [-4.9, 3.5] },
      { id: "lg_shell", item: "shells", n: 6, pos: [4.2, 0.8, 3.3], at: [4.2, 2.6] },
      { id: "lg_note", file: "staff", pos: [1.9, 1.35, -3.2], at: [1.2, -3.2], ry: 0.4 }
    ],
    spots: [
      type([-4.6, -2.6], 0.55),
      chest([-5, -1.6], 0.55),
      { id: "sign", at: [-1.8, -2.6], r: 0.7, t: ["\u300A\u53D7\u8BD5\u8005\u540C\u610F\u4E66\u300B\u3002\u4E0B\u9762\u7A7A\u7740\u4E00\u680F\u7B7E\u540D\u3002", "\u94A2\u7B14\u7528\u4E00\u6839\u7EC6\u94FE\u5B50\u62F4\u5728\u684C\u4E0A\u3002"], run: ACTS.lounge.sign },
      look("lunch", -1.6, 1.7, 0.7, "\u5341\u56DB\u4EFD\u5348\u996D\u3002\u9910\u5DFE\u90FD\u53E0\u7740\u3002", "\u6700\u540E\u4E00\u9053\u83DC\u662F\u67E0\u6AAC\u6D3E\u3002\u6CA1\u6709\u4EBA\u6765\u5F97\u53CA\u5403\u3002"),
      look("sea", -5.4, 0.8, 0.8, "\u7A97\u5916\u662F\u6E2F\u53E3\u7684\u6D77\u5E95\u3002\u4E00\u6761\u951A\u94FE\u76F4\u76F4\u5730\u5782\u4E0B\u6765\u3002", "\u94FE\u5B50\u5728\u8F7B\u8F7B\u5730\u52A8\u3002\u6E21\u8F6E\u8FD8\u5728\u4E0A\u9762\u3002"),
      look("feet", -5.4, 2.2, 0.6, "\u6709\u4E00\u53CC\u811A\u4ECE\u73BB\u7483\u4E0A\u65B9\u6162\u6162\u8D70\u8FC7\u53BB\u3002", "\u6C34\u5F88\u6DF1\u3002\u5B83\u8D70\u5F97\u5F88\u7A33\u3002"),
      look("coffee", 1.2, -2.2, 0.5, "\u5496\u5561\u673A\u4E0A\u8D34\u7740\u4FBF\u6761\uFF1A\u201C\u5468\u4E8C\u665A\u4E0A\u7684\u8C46\u5B50\u8BF7\u7559\u7ED9\u8FD0\u8F93\u7EC4\u3002\u201D", "\u4F60\u559D\u8FC7\uFF0C\u7528\u7EB8\u676F\u9001\u4E0A\u6765\u7684\u3002\u5F88\u597D\u559D\u3002"),
      look("maker", -3.9, -3.4, 0.5, "\u521B\u59CB\u4EBA\u7684\u6253\u5B57\u673A\u3002\u94ED\u724C\u5199\u7740\uFF1A\u201C\u7B2C\u4E00\u4EFD\u540C\u610F\u4E66\u8BDE\u751F\u4E8E\u6B64\u3002\u201D")
    ],
    enemies: [],
    ...ACTS.lounge?.hooks
  },
  voss: {
    name: "\u6C83\u65AF\u7684\u5957\u95F4",
    safe: true,
    area: 4,
    amb: "inside",
    surface: "stone",
    map: [9.3, 6.4, 2.4, 1.7],
    bounds: [-3.9, -2.9, 3.9, 2.9],
    cams: [cam("voss1", -3.9, -2.9, 0.6, 2.9), cam("voss2", 0.6, -2.9, 3.9, 2.9)],
    build(k, s) {
      box(k, "voss");
      k.ambient("#8c9490", "#302c28", 0.82);
      k.lamp(-1.8, 2.6, -0.4, "#e8f2ff", 18, { shadow: true, spot: [-1.8, 0, -0.4], angle: 1.35, dist: 12 });
      k.lamp(2.4, 1.6, -0.4, "#ffb878", 18, { dist: 7 });
      k.lamp(3.3, 0.9, -0.6, "#ff9a60", 6, { dist: 4 });
      ACTS.voss?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.voss?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "vo1", at: [-3.65, 1.2], style: "lab", to: { room: "shaft", pos: [5.1, 5.1], yaw: -PI * 0.75 } }
    ],
    items: [
      { id: "vo_note", file: "vossPass", pos: [-2.4, 0.77, -2.3], at: [-2.4, -1.5], ry: 0.4 },
      { id: "vo_form", item: "form", pos: [-1.4, 0.77, -2.3], at: [-1.4, -1.5], scale: 1.5 },
      { id: "vo_44", item: "ammo44", n: 3, pos: [-3.6, 0.8, -0.4], at: [-2.9, -0.4] },
      { id: "vo_red", item: "herbR", pos: [3.5, 0, 2.4], at: [3.3, 2.2] },
      { id: "vo_shell", item: "shells", n: 4, pos: [2.2, 0.6, 2.4], at: [2.2, 1.9] }
    ],
    spots: [
      look("kids", 2.3, -1.4, 0.6, "\u5E8A\u5934\u8D34\u7740\u56DB\u5F20\u753B\u3002", "\u6700\u4E0A\u9762\u90A3\u5F20\u5199\u7740\uFF1A\u201C10 \u6708 4 \u65E5\uFF0C\u6211 17 \u5C81\u4E86\uFF01\u59D0\u59D0\u7ED9\u6211\u505A\u4E86\u86CB\u7CD5\u3002\u201D"),
      look("window", 2, -0.2, 0.5, "\u5047\u7A97\u3002\u706F\u7BB1\u91CC\u662F\u65E5\u51FA\u7684\u6D77\u3002", "\u4ED6\u8BF4\u8FD9\u91CC\u50CF\u6F5C\u6C34\u8247\u3002\u5979\u5C31\u7ED9\u4ED6\u88C5\u4E86\u4E00\u6247\u7A97\u3002"),
      look("glass", 0, 0.4, 0.6, "\u73BB\u7483\u4E0A\u5199\u6EE1\u4E86\u5B57\u3002\u5F00\u5934\u662F\u201C\u4F53\u6E29 36.9\u201D\u3002", "\u8D8A\u5F80\u4E0B\u8D8A\u77ED\u3002\u6700\u540E\u4E00\u884C\u662F\uFF1A\u201C\u4ED6\u4ECA\u5929\u6CA1\u6709\u53EB\u6211\u3002\u201D"),
      look("knock", -3, 1.9, 0.5, "\u95E8\u80CC\u540E\u7528\u94C5\u7B14\u753B\u7740\u4E09\u9053\uFF0C\u9694\u5F00\u4E00\u70B9\uFF0C\u53C8\u4E24\u9053\u3002", "\u65C1\u8FB9\u5199\u7740\uFF1A\u201C\u662F\u6211\u3002\u201D"),
      look("printer", -1, -1.2, 0.5, "\u6253\u5370\u673A\u5410\u4E86\u4E00\u5730\u7684\u7EB8\u3002\u4E8C\u5341\u4E09\u4EFD\u64A4\u9500\u7533\u8BF7\u3002", "\u6BCF\u4E00\u4EFD\u5E95\u4E0B\u90FD\u5199\u7740\uFF1A\u201C\u6743\u9650\u4E0D\u8DB3\u3002\u201D"),
      look("board", -3, -1.6, 0.4, "\u8F6F\u6728\u677F\u4E0A\u662F\u6E21\u8F6E\u65F6\u523B\u8868\uFF0C\u548C\u4E24\u5F20\u8239\u7968\u3002", "\u5979\u65E9\u5C31\u60F3\u5E26\u4ED6\u8D70\u3002")
    ],
    enemies: [],
    ...ACTS.voss?.hooks
  },
  cold: {
    name: "\u4F4E\u6E29\u751F\u7269\u7FFC",
    area: 4,
    amb: "inside",
    surface: "stone",
    map: [1.2, 3.6, 3.7, 2.4],
    bounds: [-7.8, -3.9, 7.8, 3.9],
    outline: [[-7.8, 1.3, 7.8, 3.9], [-7.8, -3.9, -4.6, 3.9], [-7.8, -3.9, 7.8, -1.3]],
    cams: [cam("cold1", -7.8, 1.3, 7.8, 3.9), cam("cold2", -7.8, -3.9, 7.8, 1.3)],
    build(k, s) {
      box(k, "cold");
      k.ambient("#8098b0", "#2a3038", 0.95);
      k.lamp(-3, 2.7, 2.6, "#d8ecff", 22, { shadow: true, spot: [-3, 0, 2.6], angle: 1.35, dist: 12 });
      k.lamp(4, 2.7, 2.6, "#d8ecff", 22, { shadow: true, spot: [4, 0, 2.6], angle: 1.35, dist: 12 });
      k.lamp(4, 2.7, -2.6, "#d8ecff", 18, { shadow: true, spot: [4, 0, -2.6], angle: 1.35, dist: 12 });
      k.lamp(-3, 2.7, -2.6, "#d8ecff", 18, { shadow: true, spot: [-3, 0, -2.6], angle: 1.35, dist: 12 });
      k.lamp(-6.6, 1.6, -0.6, "#ff9a48", 8, { dist: 5 });
      ACTS.cold?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.cold?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "co1", at: [7.55, 2.6], style: "lab", flag: "warden", lockMsg: ["\u706F\u5708\u662F\u9752\u8272\u7684\u3002\u201C\u53D7\u8BD5\u8005\u53EA\u53EF\u524D\u884C\u3002\u201D", "\u95E8\u8FB9\u6CA1\u6709\u91CC\u9762\u7684\u8BFB\u53D6\u5668\u3002\u4ED6\u4EEC\u4ECE\u6765\u6CA1\u6709\u6253\u7B97\u8BA9\u4EBA\u539F\u8DEF\u56DE\u53BB\u3002"], to: { room: "shaft", pos: [-7.2, 0], yaw: H } },
      { id: "co2", at: [7.55, -2.6], style: "lab", flag: "thaw", lockMsg: ["\u51FA\u53E3\u51BB\u4F4F\u4E86\u3002\u95E8\u7F1D\u91CC\u7684\u51B0\u6709\u4E00\u6307\u539A\u3002", "\u5F97\u5148\u628A\u6E29\u5EA6\u5347\u4E0A\u6765\u3002"], to: { room: "shaft", pos: [-5.1, -5.1], yaw: PI * 0.25 } }
    ],
    items: [
      { id: "co_vial", item: "vial", pos: [-4.9, 1.05, 0.3], at: [-5.4, 0.3], scale: 1.5 },
      { id: "co_note", file: "coldLog", pos: [-7.4, 0.95, 2.1], at: [-6.8, 2.1], ry: 0.4 },
      { id: "co_shell", item: "shells", n: 4, pos: [4.8, 0.5, 3.5], at: [4.8, 2.9] },
      { id: "co_blue", item: "herbB", pos: [-7.3, 0, -3.4], at: [-7.3, -3.4] },
      { id: "co_green", item: "herbG", pos: [-6.9, 0, -3.5], at: [-6.9, -3.5] }
    ],
    spots: [
      { id: "dial", at: [-6.6, -0.9], r: 0.7, t: ["\u51B7\u5E93\u6E29\u5EA6\u76D8\uFF0C\u4E09\u6863\u3002\u73B0\u5728\u6307\u7740\u96F6\u4E0B\u4E8C\u5341\u5EA6\u3002", "\u65C1\u8FB9\u8D34\u7740\uFF1A\u201C\u5347\u6E29\u524D\u8BF7\u6E05\u7A7A\u8D70\u5ECA\u3002\u201D"], run: ACTS.cold.dial },
      look("drawers", 0.4, 1.7, 0.8, "\u56DB\u5341\u4E00\u53EA\u62BD\u5C49\u3002\u56DB\u5341\u53EA\u7684\u706F\u706D\u4E86\u3002", "\u8FD8\u4EAE\u7740\u7684\u90A3\u53EA\u5199\u7740\uFF1A\u201C04\u201D\u3002"),
      look("standing", -4, -2, 0.6, "\u4ED6\u4EEC\u7AD9\u5728\u90A3\u91CC\uFF0C\u51BB\u5F97\u5F88\u7ED3\u5B9E\u3002", "\u776B\u6BDB\u4E0A\u6709\u971C\u3002\u6709\u4E00\u4E2A\u7684\u776B\u6BDB\u5728\u52A8\u3002"),
      look("coats", 2.4, 2.9, 0.6, "\u516D\u53EA\u8863\u94A9\uFF0C\u5269\u4E00\u4EF6\u9632\u5BD2\u670D\u3002", "\u53E3\u888B\u91CC\u7684\u8003\u52E4\u5361\u6CA1\u6709\u6253\u4E0B\u73ED\u3002"),
      look("floor", -6, -2.9, 0.5, "\u51B0\u9762\u4E0A\u6709\u4E00\u6392\u5149\u811A\u7684\u5370\u5B50\uFF0C\u5F88\u5927\u3002", "\u5B83\u5728\u8FD9\u91CC\u8D70\u6765\u8D70\u53BB\uFF0C\u50CF\u5728\u627E\u4E00\u53EA\u62BD\u5C49\u3002"),
      look("hatch", -5.4, -0.5, 0.5, "\u51B7\u5E93\u7684\u9012\u9001\u53E3\u3002\u706F\u5708\u662F\u9752\u8272\u7684\u3002", "\u53D7\u8BD5\u8005\u7684\u6837\u672C\uFF0C\u53D7\u8BD5\u8005\u81EA\u5DF1\u53EF\u4EE5\u53D6\u3002")
    ],
    enemies: [{ id: "f1", kind: "patient", pos: [-3.2, -2.6], yaw: H, mode: "frozen" }, { id: "f2", kind: "patient", pos: [-0.8, -3], yaw: H, mode: "frozen" }, { id: "f3", kind: "nurse", pos: [1.6, -2.2], yaw: H, mode: "frozen" }, { id: "f4", kind: "patient", pos: [3.8, -3], yaw: H, mode: "frozen" }, { id: "f5", kind: "worker", pos: [5.6, -2.2], yaw: H, mode: "frozen" }],
    ...ACTS.cold?.hooks
  }
};

// ../../../../../home/user/machine_vision-test/game/web/src/rooms_lab_b.js
var LAB_B = {
  grow: {
    name: "\u6E29\u5BA4\u7FFC",
    area: 4,
    amb: "inside",
    surface: "wood",
    map: [9.3, 2.2, 2.3, 3.6],
    bounds: [-5.9, -8.9, 5.9, 8.9],
    outline: [[-5.9, -6.2, 5.9, 8.9], [-5.9, -8.9, -5.2, -6.2], [-5.2, -8.9, -2.2, -7.3], [-2.2, -8.9, 5.9, -6.4]],
    cams: [cam("grow1", -5.9, 2.4, 5.9, 8.9), cam("grow2", -5.9, -6.2, 5.9, 2.4), cam("grow3", -5.9, -8.9, 5.9, -6.2)],
    floorY: (x, z) => x >= -2.2 ? z < -6.4 ? 1.6 : 0 : x >= -5.2 && z < -7.2 ? (x + 5.2) / 3 * 1.6 : 0,
    build(k, s) {
      box(k, "grow");
      k.ambient("#66786a", "#221e20", 0.7);
      k.lamp(4.4, 3, -7.6, "#ffb870", 16, { dist: 9 });
      k.lamp(-5.2, 2.4, 8, "#60ffe0", 8, { dist: 9 });
      ACTS.grow?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.grow?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "gr1", at: [-5.65, 7.6], style: "lab", to: { room: "shaft", pos: [5.1, -5.1], yaw: -PI * 0.25 } },
      { id: "gr2", at: [2.6, -8.65], style: "lab", flag: "lights", lockMsg: ["\u901A\u5F80\u603B\u63A7\u3002\u95E8\u4E0A\u7684\u706F\u5199\u7740\uFF1A\u201C\u7167\u660E\u4E0D\u8DB3\uFF0C\u7981\u6B62\u901A\u884C\u3002\u201D", "\u56DB\u4E2A\u533A\u8981\u5168\u90E8\u4EAE\u8D77\u6765\u3002"], to: { room: "control", pos: [-5.8, 1.2], yaw: H } }
    ],
    items: [
      { id: "gr_note", file: "growLog", pos: [4.8, 2.35, -7.6], at: [3.7, -7.6], ry: 0.4 },
      { id: "gr_ammo", item: "ammo9", n: 14, pos: [5.4, 0, 8.4], at: [5.4, 8.4] },
      { id: "gr_g1", item: "herbG", pos: [5.4, 0, 4.8], at: [5.4, 4.8] },
      { id: "gr_g2", item: "herbG", pos: [-5.4, 0, 1.2], at: [-5.4, 1.2] },
      { id: "gr_red", item: "herbR", pos: [5.4, 0, -2.2], at: [5.4, -2.2] },
      { id: "gr_shell", item: "shells", n: 6, pos: [-5.4, 0, -5.6], at: [-5.4, -5.6] }
    ],
    spots: [
      { id: "swA", at: [0.65, 5], r: 0.55, t: ["\u5F00\u5173\u67F1\u3002\u7BAD\u5934\u6307\u7740\u81EA\u5DF1\u8FD9\u4E00\u533A\u548C\u65C1\u8FB9\u90A3\u4E00\u533A\u3002"], run: ACTS.grow.swA },
      { id: "swB", at: [-0.65, 1.3], r: 0.55, run: ACTS.grow.swB },
      { id: "swC", at: [0.65, -2.2], r: 0.55, run: ACTS.grow.swC },
      { id: "swD", at: [-0.65, -5.6], r: 0.55, run: ACTS.grow.swD },
      look("bed", -1.2, 6.5, 0.5, "\u82B1\u4E1B\u91CC\u8EBA\u7740\u4E00\u4E2A\u4EBA\u3002\u8F93\u6DB2\u7BA1\u63D2\u5728\u624B\u81C2\u4E0A\uFF0C\u6D41\u7684\u65B9\u5411\u662F\u53CD\u7684\u3002", "\u571F\u662F\u6E29\u7684\u3002"),
      look("light", 1.2, 3.4, 0.5, "\u706F\u4EAE\u7684\u65F6\u5019\u4ED6\u4EEC\u7761\u5F97\u5F88\u6C89\u3002", "\u706F\u4E00\u706D\uFF0C\u776B\u6BDB\u5C31\u5F00\u59CB\u52A8\u3002"),
      look("tag", 1.2, 0, 0.5, "\u79CD\u690D\u5E8A\u7684\u6807\u7B7E\u5199\u7740\uFF1A\u201C\u4F9B\u4F53 11\u3002\u4EA7\u91CF\uFF1A\u826F\u3002\u201D"),
      look("shears", -5.4, 3.4, 0.6, "\u5DE5\u5177\u5899\u3002\u4FEE\u679D\u526A\u6309\u5927\u5C0F\u6392\u597D\u3002", "\u6700\u5927\u7684\u90A3\u628A\u4E0D\u5728\u3002\u5730\u4E0A\u6709\u4E00\u6761\u62D6\u8FC7\u53BB\u7684\u75D5\u3002"),
      look("chair", 1, -7.4, 0.6, "\u85E4\u6905\u4E0A\u6263\u7740\u4E00\u672C\u4FA6\u63A2\u5C0F\u8BF4\uFF0C\u8BFB\u5230\u5012\u6570\u7B2C\u4E8C\u7AE0\u3002", "\u6709\u4EBA\u6BCF\u5929\u5728\u8FD9\u91CC\u5348\u4F11\u3002\u770B\u7740\u4ED6\u4EEC\u7761\u3002"),
      look("poppy", -1.2, -3.6, 0.5, "\u82B1\u5F00\u5F97\u5F88\u597D\u3002", "\u5168\u57CE\u7684\u9000\u70E7\u836F\uFF0C\u90FD\u662F\u4ECE\u8FD9\u95F4\u5C4B\u5B50\u91CC\u51FA\u53BB\u7684\u3002")
    ],
    enemies: [{ id: "g1", kind: "patient", pos: [-3.3, 7.6], yaw: 0, mode: "sleep" }, { id: "g2", kind: "nurse", pos: [3.3, 1.9], yaw: 0, mode: "sleep" }, { id: "g3", kind: "patient", pos: [-3.3, -1.6], yaw: 0, mode: "sleep" }, { id: "g4", kind: "patient", pos: [3.3, -1.6], yaw: 0, mode: "sleep" }, { id: "g5", kind: "patient", pos: [-3.3, -5.1], yaw: 0, mode: "sleep" }],
    ...ACTS.grow?.hooks
  },
  control: {
    name: "\u603B\u63A7\u4E0E\u89C2\u5BDF\u5ECA",
    area: 4,
    amb: "safe",
    surface: "stone",
    map: [8.3, 0.6, 3.2, 1.2],
    bounds: [-6.9, -2.4, 6.9, 2.4],
    outline: [[-6.9, -2.4, 4.1, 2.4], [4.1, 0.7, 6.9, 2.4]],
    cams: [cam("control1", -6.9, -2.4, 1.4, 2.4), cam("control2", 1.4, -2.4, 6.9, 2.4)],
    build(k, s) {
      box(k, "control");
      k.ambient("#6c7c80", "#22242a", 0.72);
      k.lamp(-1.6, 1.4, -1, "#8fd0ff", 16, { dist: 7 });
      k.lamp(5.6, 1.6, -0.8, "#fff2d8", 22, { dist: 8 });
      k.lamp(-5, 2.4, 1, "#60d8c0", 9, { dist: 9 });
      k.lamp(1.4, 2.4, 1.2, "#60d8c0", 9, { dist: 9 });
      ACTS.control?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.control?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "ct1", at: [-6.65, 1.2], style: "lab", to: { room: "grow", pos: [2.6, -8], yaw: 0 } },
      { id: "ct2", at: [6.65, 1.6], style: "lab", flag: "warden", lockMsg: ["\u6807\u672C\u5385\u7684\u5185\u90E8\u697C\u68AF\u3002\u706F\u5708\u662F\u7EA2\u8272\u7684\uFF1A\u201C\u4EC5\u9650\u9879\u76EE\u8D1F\u8D23\u4EBA\u3002\u201D"], to: { room: "lab", pos: [-4.6, 9], yaw: PI } }
    ],
    items: [
      { id: "ct_44", item: "ammo44", n: 3, pos: [-4.6, 0, -2], at: [-4.6, -2] },
      { id: "ct_shell", item: "shells", n: 4, pos: [-6.4, 0, -2], at: [-6.4, -2] },
      { id: "ct_spray", item: "spray", pos: [3.4, 0, -2], at: [3.4, -2] }
    ],
    spots: [
      { id: "console", at: [-1.6, -0.7], r: 0.8, t: ["\u4E3B\u63A7\u53F0\u3002\u201C04 \u53F7\u9879\u76EE\uFF1A\u64A4\u9500\u64CD\u4F5C\u9700\u9879\u76EE\u8054\u7EDC\u5458\u767B\u5F55\u3002\u201D"], run: ACTS.control.console },
      { id: "slot", at: [3.5, 0], r: 0.7, t: ["\u73BB\u7483\u4E0A\u6709\u4E00\u4E2A\u62BD\u5C49\u3002\u5979\u5750\u5728\u53E6\u4E00\u8FB9\u3002"], run: ACTS.control.slot },
      look("cam", -3.6, -0.8, 0.5, "\u5176\u4E2D\u4E00\u5757\u5C4F\u5E55\u4E0A\u662F\u4F60\u7684\u80CC\u5F71\u3002", "\u65F6\u95F4\u6233\u4ECE\u7801\u5934\u7684\u7535\u68AF\u4E00\u76F4\u8FDE\u5230\u73B0\u5728\u3002\u5979\u770B\u7740\u4F60\u8D70\u5B8C\u4E86\u6574\u6761\u8DEF\u3002"),
      look("chamber", 0.8, -0.7, 0.5, "\u4E0B\u9762\u662F\u6D4B\u8BD5\u8231\u3002\u5706\u7684\uFF0C\u5F88\u5E72\u51C0\u3002", "\u5730\u4E0A\u56DB\u4E2A\u51B7\u5374\u53E3\u5192\u7740\u767D\u6C14\u3002"),
      look("tags", -5.4, 0.4, 0.6, "\u4E8C\u5341\u4E09\u4E2A\u4EBA\u7684\u540D\u724C\u3002\u4E8C\u5341\u4E8C\u4E2A\u7FFB\u5230\u4E86\u201C\u79BB\u5F00\u201D\u3002", "\u53EA\u6709\u4E00\u4E2A\u8FD8\u5199\u7740\u201C\u5728\u5C97\u201D\u3002"),
      look("tree", 0, 1.9, 0.8, "\u4ECE\u8FD9\u91CC\u80FD\u770B\u89C1\u6574\u68F5\u6811\uFF0C\u548C\u4F60\u521A\u624D\u7AD9\u8FC7\u7684\u5730\u65B9\u3002"),
      look("mic", 2.2, -0.6, 0.5, "\u4E00\u652F\u8BDD\u7B52\uFF0C\u901A\u5230\u697C\u4E0B\u6BCF\u4E00\u4E2A\u623F\u95F4\u3002", "\u8BDD\u7B52\u65C1\u8FB9\u7684\u4FBF\u6761\uFF1A\u201C\u5BF9 04 \u53F7\u8BF4\u8BDD\u65F6\uFF0C\u8BF7\u52FF\u4F7F\u7528\u4ED6\u7684\u540D\u5B57\u3002\u201D")
    ],
    enemies: [],
    ...ACTS.control?.hooks
  },
  lab: {
    name: "\u6807\u672C\u5385",
    area: 4,
    amb: "inside",
    surface: "stone",
    map: [6, 0, 2.1, 3.1],
    bounds: [-5.4, -9.9, 5.4, 9.9],
    outline: [[-3.7, -9.9, 5.4, 9.9], [-5.4, -9.9, -3.7, 2.2], [-5.4, 2.2, -3.8, 9.9]],
    cams: [cam("lab1", -3.7, 1.5, 5.4, 9.9), cam("lab2", -5.4, 2.2, -3.7, 9.9), cam("lab3", -5.4, -9.9, 5.4, 1.5)],
    floorY: (x, z) => x < -3.75 && z >= 2.2 ? Math.min(2.6, (z - 2.2) / 2) : z < -7.5 ? 0.3 : z < -7.2 ? 0.15 : 0,
    build(k, s) {
      box(k, "lab");
      k.ambient("#8aa09c", "#2c302e", 0.85);
      k.lamp(0.4, 3.2, 5, "#dff6f0", 26, { dist: 11 });
      k.lamp(0.4, 3.2, -1.4, "#dff6f0", 26, { dist: 11 });
      k.lamp(0.4, 3, -7.6, "#dff6f0", 22, { dist: 9 });
      k.lamp(-4.6, 4.6, 8, "#dff6f0", 14, { dist: 9 });
      k.lamp(0, 2.4, -9.4, "#ff2418", 6, { dist: 9 });
      ACTS.lab?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.lab?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "la1", at: [-4.6, 9.65], style: "lab", to: { room: "control", pos: [5.9, 1.6], yaw: -H } },
      { id: "la2", at: [0.8, 9.65], style: "lab", bolt: "spec", boltMsg: "\u95E8\u9501\u8F6C\u5F00\u4E86\u3002\u5916\u9762\u5C31\u662F\u7AD6\u4E95\u3002", to: { room: "shaft", pos: [0, -7.2], yaw: 0 } },
      { id: "la3", at: [0, -9.65], style: "lab", flag: "revoked", lockMsg: ["\u6D4B\u8BD5\u8231\u3002\u706F\u5708\u662F\u7EA2\u8272\u7684\uFF0C\u95EA\u7740\u3002\u201C04 \u53F7\u9879\u76EE\u8FDB\u884C\u4E2D\u3002\u201D"], to: { room: "testroom", pos: [0, 6], yaw: PI } }
    ],
    items: [
      { id: "la_note", file: "labLog", pos: [4.9, 0, 8.8], at: [4.9, 8.8], ry: 0.4 },
      { id: "la_ammo", item: "ammo9", n: 15, pos: [4.8, 0, 1.5], at: [4.8, 1.5] },
      { id: "la_44", item: "ammo44", n: 4, pos: [4.8, 0, -7], at: [4.6, -6.9] },
      { id: "la_spray", item: "spray", pos: [-4.8, 0, -5], at: [-4.8, -5] }
    ],
    spots: [
      { id: "revoke", at: [2.4, -7.7], r: 0.8, t: ["\u540C\u610F\u4E66\u7EC8\u7AEF\u3002\u5C4F\u5E55\u4E0A\u5E76\u6392\u4E09\u4E2A\u7A7A\u6846\uFF1A\u201C\u4EB2\u5C5E\u201D\u201C\u6837\u672C\u201D\u201C\u8FD0\u8F93\u201D\u3002"], run: ACTS.lab.revoke },
      look("pod", -1.7, 3, 0.7, "03 \u53F7\u3002\u5973\uFF0C\u56DB\u5341\u56DB\u5C81\uFF0C\u90AE\u9012\u5458\u3002", "\u5361\u7247\u4E0A\u8FD8\u5199\u7740\u5979\u559C\u6B22\u4EC0\u4E48\u97F3\u4E50\u3002"),
      look("bear", 1.7, 0, 0.7, "05 \u53F7\u8231\u4ECE\u6765\u6CA1\u6709\u6CE8\u8FC7\u6C34\u3002\u6807\u7B7E\u4E0A\u753B\u7740\u4E00\u53EA\u5C0F\u718A\u3002", "\u6709\u4EBA\u6CA1\u6709\u8BA9\u5B83\u53D1\u751F\u3002"),
      look("broken", -1.2, -7.8, 0.7, "04 \u53F7\u8231\u3002\u73BB\u7483\u662F\u4ECE\u91CC\u9762\u6253\u788E\u7684\u3002", "\u788E\u7247\u5F88\u539A\u3002\u5185\u58C1\u4E0A\u6709\u4E00\u5757\u78E8\u6BDB\u4E86\uFF0C\u662F\u6307\u8282\u6572\u51FA\u6765\u7684\u3002"),
      look("roots", 0.2, 5, 0.6, "\u6811\u6839\u538B\u5728\u73BB\u7483\u5929\u82B1\u677F\u4E0A\u3002\u6709\u51E0\u6839\u5DF2\u7ECF\u6324\u4E86\u8FDB\u6765\u3002", "\u5B83\u4EEC\u671D\u7740\u6700\u8FD1\u7684\u90A3\u53EA\u8231\u957F\u3002"),
      look("cards", 1.7, 6, 0.7, "\u6BCF\u53EA\u8231\u524D\u90FD\u6709\u4E00\u5F20\u5361\u7247\u3002\u7F16\u53F7\u3001\u5E74\u9F84\u3001\u804C\u4E1A\u3002", "\u201C\u8FD0\u8F93\u201D\u4E00\u680F\uFF0C\u6BCF\u4E00\u5F20\u90FD\u662F\u540C\u4E00\u4E2A\u7F29\u5199\uFF1AE.M.")
    ],
    enemies: [{ id: "e1", kind: "worker", pos: [0.4, 1.4], yaw: 0 }, { id: "e2", kind: "patient", pos: [4.6, -4.4], yaw: -H }, { id: "v1", kind: "patient", pos: [-1.8, 3], yaw: H, when: "evac" }, { id: "v2", kind: "patient", pos: [1.8, -3], yaw: -H, when: "evac" }, { id: "v3", kind: "patient", pos: [-1.8, -6], yaw: H, when: "evac" }],
    ...ACTS.lab?.hooks
  },
  testroom: {
    name: "\u6D4B\u8BD5\u8231",
    area: 4,
    amb: "boss",
    surface: "stone",
    map: [5.6, -2.8, 2.8, 2.6],
    bounds: [-7, -7, 7, 7],
    cams: [cam("testroom1", -7, 0, 7, 7), cam("testroom2", -7, -7, 7, 0), { plate: "testroom3", cine: true }],
    build(k, s) {
      box(k, "testroom");
      k.ambient("#98a4a4", "#363a3a", 0.95);
      k.lamp(0, 6, 0, "#f4fbff", 80, { shadow: true, spot: [0, 0, 0], angle: 1.35, dist: 12 });
      k.lamp(-4.6, 3, -4.6, "#f4fbff", 16, { dist: 9 });
      k.lamp(4.6, 3, 4.6, "#f4fbff", 16, { dist: 9 });
      ACTS.testroom?.build?.call(this, k, s);
    },
    tick(w, dt, t) {
      ACTS.testroom?.tick?.call(this, w, dt, t);
    },
    doors: [
      { id: "te1", at: [0, 6.7], style: "lab", to: { room: "lab", pos: [0, -9], yaw: 0 } }
    ],
    items: [
      { id: "te_44", item: "ammo44", n: 4, pos: [5.6, 0, 2], at: [5.6, 2] },
      { id: "te_shell", item: "shells", n: 6, pos: [-5.6, 0, 2], at: [-5.6, 2] },
      { id: "te_spray", item: "spray", pos: [5.2, 0, -3.2], at: [5.2, -3.2] },
      { id: "te_green", item: "herbG", pos: [-5.2, 0, -3.2], at: [-5.2, -3.2] }
    ],
    spots: [
      { id: "btnN", at: [0, -6.3], r: 0.6, t: ["\u7D27\u6025\u51B7\u5374\u6309\u94AE\u3002\u73BB\u7483\u7F69\u53EF\u4EE5\u6309\u788E\u3002"], run: ACTS.testroom.btnN },
      { id: "btnE", at: [6.3, 0], r: 0.6, run: ACTS.testroom.btnE },
      { id: "btnW", at: [-6.3, 0], r: 0.6, run: ACTS.testroom.btnW },
      look("wall", 4.4, -4.4, 0.7, "\u8F6F\u5305\u5899\u4E0A\u5168\u662F\u51F9\u75D5\uFF0C\u4E09\u4E0B\uFF0C\u4E24\u4E0B\u3002", "\u9AD8\u5EA6\u4E00\u76F4\u6CA1\u6709\u53D8\u3002\u4ED6\u957F\u9AD8\u4E86\uFF0C\u8FD8\u662F\u5728\u540C\u4E00\u4E2A\u5730\u65B9\u6572\u3002"),
      look("vent", 2.2, 3, 0.6, "\u51B7\u5374\u53E3\u3002\u683C\u6805\u4E0A\u7ED3\u7740\u971C\u3002"),
      look("glass", -2.4, 6, 0.6, "\u5979\u7AD9\u5728\u73BB\u7483\u540E\u9762\uFF0C\u624B\u6309\u5728\u4E0A\u9762\u3002"),
      look("cap", 5.6, 1.6, 0.6, "\u6309\u94AE\u7684\u73BB\u7483\u7F69\u88C2\u4E86\uFF0C\u662F\u4ECE\u5916\u9762\u6309\u788E\u7684\u3002", "\u4E0A\u4E00\u6B21\u6709\u4EBA\u7528\u5B83\uFF0C\u4E5F\u6CA1\u80FD\u8BA9\u4ED6\u505C\u4E0B\u6765\u3002"),
      { ...look("him", 0, -3.4, 0.6, "\u5B83\u5012\u5728\u6B63\u4E2D\u95F4\u3002\u4F24\u53E3\u5728\u52A8\uFF0C\u5F88\u6162\u3002", "\u522B\u7B49\u5B83\u7AD9\u8D77\u6765\u3002"), when: "evac" }
    ],
    enemies: [{ id: "boss", kind: "brute", hp: 1100, pos: [0, -5.4], yaw: 0, hidden: true }],
    ...ACTS.testroom?.hooks
  }
};

// ../../../../../home/user/machine_vision-test/game/web/src/rooms.js
var START = { room: "office", pos: [0.4, 0.9], yaw: PI };
var AREAS = ["\u574E\u7EB3\u91CC\u8857", "\u4E0B\u57CE", "\u4E0A\u57CE", "\u4E09\u53F7\u6E20", "\u7EFF\u9053"];
var ROOMS = {
  office: {
    name: "\u7BA1\u7406\u5458\u5BA4",
    safe: true,
    amb: "safe",
    surface: "wood",
    map: [0, 5, 3, 2.5],
    bounds: [-3, -2.5, 3, 2.5],
    cams: [{ plate: "office1", zone: [-3, -2.5, 1.35, 2.5] }, { plate: "office2", zone: [0.95, -2.5, 3, 2.5] }],
    catchers: [[-3, -2.5, 3, 2.5, 6e-3]],
    build(k) {
      solids(k, [
        [-1.35, -1.99, 2, 0.95, 0.79],
        [-2.45, -1.32, 0.62, 0.62, 1],
        [0.52, -2.19, 1.37, 0.6, 2],
        [2.05, -2.06, 1.46, 0.62, 0.54],
        [2.76, -1.25, 0.4, 0.3, 0.6],
        [-0.18, -2.2, 0.8, 0.3, 0.5],
        [-2.47, 0.55, 0.88, 2.54, 0.9],
        [-2.68, 2.18, 0.4, 0.4, 0.8],
        [-1.42, 0.62, 0.42, 1.12, 0.34],
        [2.36, 2.02, 1.13, 0.71, 0.8],
        [1.55, 2.24, 0.4, 0.5, 0.34],
        [2.72, 1.3, 0.3, 0.3, 0.3]
      ]);
      k.ambient("#8d8878", "#4a3420", 0.8);
      k.lamp(0.25, 2.15, 0.25, "#ffc98c", 17, { shadow: true, spot: [0.25, 0, 0.25], angle: 1.35, dist: 9 });
      k.lamp(0.25, 2, 0.25, "#ffc08a", 3, { dist: 7 });
      k.lamp(-2.05, 1.1, -2, "#ffb060", 5, { dist: 4 });
      k.lamp(-2.6, 1.2, 2.1, "#ff9040", 2, { dist: 3 });
      k.lamp(-2.7, 2, 0.4, "#7c9cff", 5, { dist: 5 });
    },
    doors: [{ id: "o1", at: [2.8, 0.6], to: { room: "hall", pos: [-5, 0.45], yaw: PI } }],
    items: [{ id: "o_herb", item: "herbG", pos: [2.52, 0.8, 1.86], at: [2.2, 1.45] }, { id: "o_ammo", item: "ammo9", n: 12, pos: [2.24, 0.8, 1.86], at: [2, 1.45] }, { id: "o_note", file: "janitor", pos: [-0.62, 0.8, -1.7], ry: 0.3, at: [-0.7, -1.25] }],
    spots: [
      { id: "type", at: [-1.35, -1.5], r: 0.75, run: (g) => g.typewriter() },
      { id: "box", at: [2, -1.65], r: 0.8, run: (g) => g.itemBox() },
      { id: "sofa", at: [-1.3, 0.6], r: 0.6, run: say("\u76AE\u6C99\u53D1\u4E0A\u8FD8\u7559\u7740\u4E00\u70B9\u6E29\u5EA6\u3002", "\u684C\u4E0A\u7684\u62A5\u7EB8\u662F\u4E09\u5929\u524D\u7684\uFF0C\u5934\u7248\u5199\u7740\u201C\u6E2F\u53E3\u5C01\u95ED\u201D\u3002") },
      { id: "shelf", at: [0.5, -1.8], r: 0.58, run: say("\u8D26\u672C\u3001\u706F\u6CE1\u3001\u6355\u9F20\u5939\u3002\u6CA1\u4EC0\u4E48\u7528\u5F97\u4E0A\u7684\u3002") },
      { id: "keys", at: [2.9, -0.55], r: 0.5, run: say("\u94A5\u5319\u67B6\u3002\u6807\u7740\u201C\u4ED3\u5E93\u201D\u7684\u90A3\u4E2A\u94A9\u5B50\u662F\u7A7A\u7684\u3002") },
      look("radio", -2, 1.9, 0.5, "\u6536\u97F3\u673A\u91CC\u53EA\u5269\u4E0B\u4E00\u4E2A\u9891\u9053\u3002", "\u201C\u2026\u2026\u4E09\u53F7\u7801\u5934\u2026\u2026\u6700\u540E\u4E00\u73ED\u2026\u2026\u5929\u4EAE\u2026\u2026\u201D", "\u7136\u540E\u53C8\u4ECE\u5934\u5F00\u59CB\u3002"),
      look("cal", 0.9, 1.88, 0.5, "\u65E5\u5386\u505C\u5728\u5341\u6708\u5341\u4E8C\u65E5\u3002\u65C1\u8FB9\u5199\u7740\uFF1A\u201C\u4EA4\u623F\u79DF\uFF01\u201D\uFF0C\u5212\u4E86\u4E09\u9053\u7EBF\u3002", "\u4ECA\u5929\u662F\u5341\u4E09\u53F7\uFF0C\u661F\u671F\u4E8C\u3002\u4F60\u672C\u6765\u4ECA\u665A\u8981\u4E0A\u73ED\u3002")
    ]
  },
  hall: {
    name: "\u516C\u5BD3\u8D70\u5ECA",
    amb: "inside",
    surface: "wood",
    map: [3.3, 5, 7, 1.2],
    bounds: [-7, -7, 7, 1.1],
    cams: [{ plate: "hall1", zone: [-7, -1.2, 0.5, 1.2] }, { plate: "hall2", zone: [-0.1, -1.15, 7, 1.2] }, { plate: "hall3", zone: [4.6, -7, 7, -0.8] }, { plate: "hall4" }],
    outline: [[-7, -1.1, 7, 1.1], [4.8, -7, 7, -1.1]],
    catchers: [[-7, -1.1, 7, 1.1, 8e-3], [4.8, -7, 7, -1.1, 8e-3]],
    build(k) {
      k.solid(-1.1, -4.2, 11.6, 6.2);
      solids(k, [
        [-2.9, 0.82, 1.42, 0.55, 0.87],
        [3.3, 0.72, 0.9, 0.74, 1.86],
        [-1.95, -1, 1, 0.24, 0.66],
        [1.1, -0.9, 0.35, 0.35, 0.6],
        [4.38, -0.82, 0.45, 0.5, 0.6],
        [-6.55, 0.82, 0.4, 0.35, 0.2],
        [-1.45, 0.8, 0.9, 0.5, 0.8],
        [6.45, -6.25, 0.5, 0.5, 0.9],
        [5.2, -5.35, 0.75, 0.75, 1],
        [6.68, -2.25, 0.5, 0.95, 0.4],
        [5.08, -1.72, 0.5, 0.45, 0.45]
      ]);
      k.ambient("#77806c", "#3a2718", 0.72);
      k.lamp(-4.4, 2.3, 0, "#ffc080", 17, { shadow: true, spot: [-4.4, 0, 0], angle: 1.35 });
      k.lamp(1.2, 2.3, 0, "#ffc080", 17, { shadow: true, spot: [1.2, 0, 0], angle: 1.35 });
      k.lamp(5.9, 2.3, -4.2, "#ffc890", 11, { shadow: true, spot: [5.9, 0, -4.2], angle: 1.35 });
      k.lamp(-4.85, 1.9, -0.9, "#ffa860", 3, { dist: 5 });
      k.lamp(2.35, 1.9, -0.9, "#ffa860", 3, { dist: 5 });
      k.lamp(5, 1.9, -1.65, "#ffa860", 3, { dist: 5 });
      k.lamp(5.9, 2.2, -6.6, "#3cff8a", 3, { dist: 4 });
      k.lamp(6.8, 1.8, -5.1, "#86a4ff", 5, { dist: 5 });
      k.lamp(6.8, 1.8, -2.6, "#86a4ff", 5, { dist: 5 });
    },
    doors: [{ id: "h1", at: [-5, 0.95], to: { room: "office", pos: [2.35, 0.6], yaw: -H } }, { id: "h2", at: [0, -0.95], style: "metal", key: "storageKey", lockMsg: "\u4ED3\u5E93\u7684\u95E8\u9501\u7740\u3002\u95E8\u724C\u4E0B\u9762\u6709\u4E00\u4E2A\u9EC4\u94DC\u9501\u5B54\u3002", to: { room: "storage", pos: [0, 2.4], yaw: PI } }, { id: "h3", at: [5.9, -6.8], style: "metal", to: { room: "street", pos: [-17.6, -14.3], yaw: H } }],
    items: [{ id: "h_ammo", item: "ammo9", n: 10, pos: [-2.75, 0.87, 0.74], at: [-2.9, 0.3] }, { id: "h_herb", item: "herbG", pos: [5.15, 0, -6.55], at: [5.3, -6.2] }],
    spots: [{ id: "lift", at: [-6.8, 0], r: 0.7, run: say("\u7535\u68AF\u505C\u5728\u4E09\u697C\u3002\u6309\u94AE\u6CA1\u6709\u53CD\u5E94\u3002", "\u2026\u2026\u95E8\u7F1D\u91CC\u6709\u4EC0\u4E48\u4E1C\u897F\u5728\u6EF4\u4E0B\u6765\u3002") }, { id: "vend", at: [3.3, 0.15], r: 0.5, run: say("\u81EA\u52A8\u552E\u8D27\u673A\u8FD8\u4EAE\u7740\u3002\u6295\u5E01\u53E3\u88AB\u4EBA\u7528\u53E3\u9999\u7CD6\u5835\u6B7B\u4E86\u3002") }, look("door1", -1.9, 0.5, 0.55, "103 \u5BA4\u3002\u732B\u773C\u4ECE\u91CC\u9762\u88AB\u5835\u4F4F\u4E86\u3002", "\u8033\u6735\u8D34\u4E0A\u53BB\uFF0C\u80FD\u542C\u89C1\u6709\u4EBA\u5728\u6570\u6570\u3002\u6570\u5230\u4E00\u767E\uFF0C\u53C8\u4ECE\u4E00\u5F00\u59CB\u3002"), look("mark", 2, -0.55, 0.45, "\u5899\u4E0A\u7684\u6293\u75D5\u4E00\u76F4\u62D6\u5230\u5730\u6BEF\u4E0A\u3002", "\u6307\u7532\u8FD8\u5D4C\u5728\u5899\u7EB8\u91CC\u3002"), look("win", 6.4, -4.6, 0.5, "\u7A97\u5916\u7684\u574E\u7EB3\u91CC\u8857\u7A7A\u8361\u8361\u7684\u3002\u7EA2\u7EFF\u706F\u8FD8\u5728\u7167\u5E38\u53D8\u6362\u3002"), look("exting", -4, -0.6, 0.45, "\u706D\u706B\u5668\u7BB1\u662F\u7A7A\u7684\u3002\u73BB\u7483\u788E\u7247\u4E0A\u6709\u5934\u53D1\u3002")],
    enemies: [{ id: "e1", kind: "shambler", pos: [2.6, -0.2], yaw: -H }, { id: "e2", kind: "worker", pos: [6.3, -3.5], yaw: -H, mode: "eat" }]
  },
  storage: {
    name: "\u4ED3\u5E93",
    amb: "inside",
    surface: "stone",
    map: [6.6, 1.6, 3.5, 3],
    bounds: [-3.5, -3, 3.5, 3],
    cams: [{ plate: "storage1", zone: [-3.5, -0.9, 3.5, 3] }, { plate: "storage2", zone: [-3.5, -3, 3.5, -0.5] }, { plate: "storage3" }],
    catchers: [[-3.5, -3, 3.5, 3, 6e-3]],
    build(k) {
      solids(k, [
        [-1.5, 0.2, 0.7, 2.24, 2.2],
        [-3.18, 1.3, 0.62, 0.94, 1.9],
        [-2.55, 2.4, 1.9, 0.9, 0.6],
        [-1.45, -2.65, 0.6, 0.7, 0.9],
        [1.42, 1.02, 1.2, 0.6, 0.8],
        [1.6, 0.06, 0.52, 1.1, 0.7],
        [0.7, -2.62, 1.76, 0.68, 0.82],
        [-0.6, -2.68, 0.6, 0.6, 1.4],
        [2.75, -2, 1.5, 1.9, 0.9],
        [3.1, -1.45, 0.62, 0.62, 0.9],
        [2.64, -1.6, 0.5, 0.6, 0.6],
        [2.17, -2.72, 0.7, 0.3, 0.46],
        [-3.28, -1.35, 0.35, 0.6, 2],
        [-2.98, -2.42, 0.62, 0.55, 0.6],
        [2.95, 1.75, 0.6, 0.72, 0.5],
        [2.55, 1.25, 0.32, 0.32, 0.3],
        [3.15, 0.95, 0.36, 0.36, 0.5]
      ]);
      k.ambient("#7b7f70", "#33281c", 0.72);
      k.lamp(0, 2.3, 0.7, "#ffcb90", 24, { shadow: true, spot: [0, 0, 0.7], angle: 1.35, flicker: true });
      k.lamp(-0.6, 2.25, -1.7, "#ffc488", 19, { shadow: true, spot: [-0.6, 0, -1.8], angle: 1.35 });
      k.lamp(0, 2, 0.7, "#ffb878", 4, { dist: 7 });
    },
    doors: [{ id: "s1", at: [0, 2.85], style: "metal", to: { room: "hall", pos: [0, -0.45], yaw: 0 } }],
    items: [{ id: "s_shot", item: "shotgun", n: 6, pos: [-2.62, 1.46, -2.88], ry: H, at: [-2.35, -2.5], scale: 1 }, { id: "s_shell", item: "shells", n: 8, pos: [1, 0.82, -2.55], at: [1, -2.1] }, { id: "s_fuse", item: "fuse", pos: [0.45, 0.82, -2.5], at: [0.4, -2.1], scale: 1.6 }, { id: "s_red", item: "herbR", pos: [-1.15, 0, 2.65], at: [-1.1, 2.4] }],
    spots: [{ id: "crate", at: [1.95, -0.7], r: 0.5, run: say("\u6728\u7BB1\u9489\u5F97\u6B7B\u6B7B\u7684\uFF0C\u4FA7\u9762\u5370\u7740\u201C\u7EFF\u9053\u5236\u836F\u2014\u2014\u6613\u788E\u201D\u3002") }, look("bench", 0.9, -2, 0.4, "\u5DE5\u4F5C\u53F0\u4E0A\u653E\u7740\u534A\u4E2A\u4E09\u660E\u6CBB\uFF0C\u54AC\u4E86\u4E24\u53E3\u3002", "\u65C1\u8FB9\u7684\u6536\u636E\u5199\u7740\uFF1A\u201C\u67AA\u652F\u5F81\u7528\u300217 \u53F7\u8F66\uFF0C\u5E03\u5170\u7279\u3002\u201D\u2026\u2026\u4ED6\u6CA1\u6765\u5F97\u53CA\u5E26\u8D70\u3002"), look("bed", -2.4, 1.6, 0.5, "\u8D27\u67B6\u540E\u9762\u94FA\u7740\u7761\u888B\u3002\u6709\u4EBA\u5728\u8FD9\u91CC\u8EB2\u4E86\u597D\u51E0\u5929\u3002", "\u5899\u4E0A\u5212\u7740\u56DB\u9053\u3002"), look("drain", 0.7, 0.9, 0.5, "\u5730\u6F0F\u91CC\u4F20\u6765\u5F88\u8FDC\u7684\u6C34\u58F0\u3002", "\u8FD8\u6709\u522B\u7684\u58F0\u97F3\u3002")],
    enemies: [{ id: "e1", kind: "crawler", pos: [-2.4, 0.4], yaw: 0.4 }, { id: "e2", kind: "crawler", pos: [1, -1.3], yaw: -H }]
  },
  street: {
    name: "\u574E\u7EB3\u91CC\u8857",
    amb: "street",
    surface: "wet",
    map: [11, 1.8, 8, 4.6],
    bounds: [-19.4, -21, 6.4, -3.7],
    outline: [[-19.4, -15.6, -6.6, -11.9], [-6.6, -21, 6.4, -3.7]],
    cams: [{ plate: "alley", zone: [-20, -16, -7.3, -11] }, { plate: "corner", zone: [1.6, -15.2, 7, -5.5] }, { plate: "street", zone: [-8.2, -22, 7, -5.5] }, { plate: "front", zone: [1, -6.2, 7, -3] }, { plate: "shopside", zone: [-7, -12.8, -4.4, -8.2] }],
    catchers: [[-4, -24, 4, 0, 0], [-6.6, -24, -4, 0, 0.15], [4, -24, 6.6, 0, 0.15], [-24, -15.6, -6.6, -12, 0.1]],
    floorY: (x) => x < -6.6 ? 0.1 : Math.abs(x) > 4.05 ? 0.15 : 0,
    build(k, st) {
      const box2 = (x, y, w, d, h, a = 0) => k.solid(x, -y, w, d, h, a * PI / 180);
      box2(-13, 9, 13.2, 6, 9);
      box2(-13, 18.6, 13.2, 6, 9);
      box2(-13, 4.5, 13.2, 3.4, 9);
      box2(-6, 4.3, 1.2, 1.5, 9);
      box2(3.6, 4.3, 2.1, 1.6, 1.3);
      box2(5.5, 4.4, 0.7, 1.3, 0.7);
      box2(-5.3, 20.2, 1.1, 1.6, 1);
      box2(-4.6, 5.4, 0.3, 0.3, 3);
      box2(1.4, 11, 1.95, 5.1, 1, 38);
      box2(-2.7, 16.6, 1.95, 5.1, 1, 172);
      box2(2.9, 19.4, 1.95, 5.1, 1, -14);
      box2(-2.3, 11.15, 4.4, 0.1, 0.9, 19.5);
      box2(-4.45, 10.4, 0.3, 0.3, 3);
      box2(4.6, 14.6, 0.35, 0.35, 3);
      box2(4.75, 7.6, 0.4, 0.4, 0.7);
      box2(6.2, 12.4, 0.5, 0.75, 1.1);
      box2(-5.6, 9.9, 0.9, 1.4, 0.7);
      box2(-5.25, 8.9, 0.55, 0.6, 0.5);
      box2(5.8, 5.9, 0.6, 0.6, 0.9);
      box2(-14.9, 14.85, 2.05, 1.3, 1.25);
      box2(-13, 12.5, 0.65, 0.65, 0.9);
      box2(-17.9, 12.5, 0.7, 0.65, 0.9);
      box2(-15.35, 12.45, 1, 0.5, 0.6);
      box2(-16.5, 15.1, 1, 0.7, 0.6);
      box2(-11.6, 12.45, 1.1, 0.7, 0.6);
      box2(-9.6, 15.15, 1, 0.5, 0.5);
      box2(-14.1, 14.1, 0.85, 0.12, 0.9);
      box2(6.05, 9, 0.7, 0.6, 0.8);
      box2(-6.2, 8.9, 0.7, 0.6, 0.8);
      box2(-12.35, 15.3, 0.6, 0.6, 0.8);
      box2(-5.6, 7.05, 1.7, 2, 0.35);
      box2(5.7, 15.95, 0.95, 1.8, 0.35);
      box2(-17, 15.15, 0.5, 0.7, 0.35);
      box2(3.15, 9.45, 0.45, 1.3, 0.3, 28);
      box2(-3.1, 11.9, 0.7, 0.7, 0.6);
      k.ambient("#6c7e98", "#3a322c", 1.35);
      for (const [x, y, z, c, i, d] of [[-2.2, 7.3, -5.4, "#ff9c4a", 75, 16], [2.2, 7.3, -14.6, "#ff9c4a", 75, 16], [2.9, 1.6, -18.7, "#ff7a2a", 34, 13], [-2.4, 1.2, -23.6, "#ff7a2a", 26, 12], [5.6, 6, -16, "#ff2a28", 26, 14], [-5.4, 5.5, -10.6, "#2aff86", 16, 11], [5.6, 2.2, -9.5, "#5a8cff", 7, 7], [-18.6, 2.3, -15, "#ffb066", 9, 7], [-19, 3.9, -12.6, "#a8ccff", 14, 9], [-7.5, 3.5, -13.8, "#ff5a3a", 12, 9]]) k.lamp(x, y, z, c, i, { dist: d });
      this.red = k.lamp(1.1, 1.9, -11.9, "#ff1a12", 14, { dist: 9 });
      this.blue = k.lamp(1.9, 1.9, -11.2, "#2a4cff", 18, { dist: 9 });
      const s = new DirectionalLight("#8fa6c8", 0.9);
      s.castShadow = true;
      s.shadow.mapSize.set(1024, 1024);
      Object.assign(s.shadow.camera, { left: -5, right: 5, top: 5, bottom: -5, near: 1, far: 30 });
      s.shadow.bias = -5e-4;
      s.shadow.normalBias = 0.02;
      s.shadow.radius = 5;
      k.scene.add(s, s.target);
      this.sun = s;
      const n = 900, p = new Float32Array(n * 6), g = new BufferGeometry();
      for (let i = 0; i < n; i++) {
        const x = (Math.random() - 0.5) * 16, y = Math.random() * 9, z = (Math.random() - 0.5) * 16;
        p.set([x, y, z, x + 0.015, y + 0.34, z], i * 6);
      }
      g.setAttribute("position", new BufferAttribute(p, 3));
      this.rain = new LineSegments(g, new LineBasicMaterial({ color: "#9db4cc", transparent: true, opacity: 0.16, depthWrite: false }));
      this.rain.frustumCulled = false;
      k.scene.add(this.rain);
    },
    tick(w, dt, t) {
      const f = t * 7 % 6.28;
      this.red.intensity = Math.sin(f) > 0 ? 16 : 1;
      this.blue.intensity = Math.sin(f) > 0 ? 1 : 20;
      const p = w.focus;
      if (p) {
        this.sun.position.set(p.x + 2.2, p.y + 14, p.z + 1.5);
        this.sun.target.position.copy(p);
        this.rain.position.set(p.x, 0, p.z);
      }
      const a = this.rain.geometry.attributes.position;
      for (let i = 0; i < a.count; i += 2) {
        let y = a.getY(i) - dt * 13;
        if (y < 0) y += 9;
        a.setY(i, y);
        a.setY(i + 1, y + 0.34);
      }
      a.needsUpdate = true;
    },
    doors: [
      { id: "t1", at: [-18.6, -15.2], style: "metal", to: { room: "hall", pos: [5.9, -6.2], yaw: 0 } },
      { id: "t2", at: [6.3, -13.9], style: "glass", flag: "power", lockMsg: "\u5965\u5C14\u5FB7\u65C5\u9986\u7684\u7535\u5B50\u95E8\u9501\u6CA1\u6709\u901A\u7535\u3002", to: { room: "hotel", pos: [-3, 3.8], yaw: PI } },
      { id: "t3", at: [5.95, -5.35], r: 1.25, style: "glass", to: { room: "diner", pos: [-4.2, 1.5], yaw: H } },
      { id: "t4", at: [-6.25, -11.13], r: 0.85, style: "glass", flag: "power", lockMsg: ["\u79D1\u5C14\u6587\u836F\u5E97\u3002\u81EA\u52A8\u95E8\u6CA1\u6709\u901A\u7535\u3002", "\u7EFF\u8272\u7684\u5341\u5B57\u706F\u724C\u4E00\u95EA\u4E00\u95EA\u7684\uFF0C\u9760\u7684\u662F\u84C4\u7535\u6C60\u3002"], to: { room: "drug", pos: [3.2, 1.6], yaw: -H } }
    ],
    items: [{ id: "t_herbB", item: "herbB", pos: [-8.6, 0.1, -15.2], at: [-8.6, -14.9] }, { id: "t_ribbon", item: "ribbon", n: 2, pos: [-15.9, 0.1, -13], at: [-15.9, -13.1], scale: 2 }, { id: "t_ammo", item: "ammo9", n: 14, pos: [5.4, 0.15, -9.2], at: [5.4, -9.2] }, { id: "t_red", item: "herbR", pos: [-5.9, 0.15, -16.8], at: [-5.7, -16.8] }],
    spots: [
      look("sign", 5, -7.6, 0.6, "\u9713\u8679\u706F\u4E0A\u8FD8\u662F\u4F60\u7236\u4EB2\u7684\u59D3\u3002\u5E97\u5356\u6389\u516D\u5E74\u4E86\uFF0C\u65B0\u8001\u677F\u4E00\u76F4\u6CA1\u6709\u6362\u62DB\u724C\u3002"),
      { id: "trunk", at: [0, -13.4], r: 0.95, run: async (g) => {
        if (g.flag("trunk")) return g.ui.say(["\u540E\u5907\u7BB1\u5DF2\u7ECF\u7A7A\u4E86\u3002"]);
        g.setFlag("sawTrunk");
        if (!g.has("carKey")) {
          g.audio.play("locked");
          return g.ui.say(["17 \u53F7\u8B66\u8F66\u3002\u540E\u5907\u7BB1\u9501\u7740\u3002", "\u65B9\u5411\u76D8\u4E0A\u8D34\u7740\u4E00\u5F20\u4FBF\u7B7E\uFF1A\u201C\u53BB\u9A6C\u6D1B\u9910\u9986\u770B\u770B\u8FD8\u6709\u6CA1\u6709\u4EBA\u3002\u9A6C\u4E0A\u56DE\u6765\u3002\u2014\u2014\u5E03\u5170\u7279\u201D", "\u9910\u9986\u5C31\u5728\u524D\u9762\u8857\u89D2\uFF0C\u9713\u8679\u706F\u8FD8\u4EAE\u7740\u3002"]);
        }
        await g.ui.say(["17 \u53F7\u8B66\u8F66\u3002"]);
        if (await g.ui.choice("\u7528\u8F66\u94A5\u5319\u6253\u5F00\u540E\u5907\u7BB1\uFF1F", ["\u6253\u5F00", "\u7B97\u4E86"]) !== 0) return;
        g.audio.play("unlock");
        if (!await g.give("storageKey", 1)) return;
        g.setFlag("trunk");
        g.take("carKey");
        await g.readFile("policeLog");
        g.addFile("policeLog");
        await g.ui.say(["\u8EAB\u540E\u4F20\u6765\u73BB\u7483\u788E\u88C2\u7684\u58F0\u97F3\u2026\u2026"]);
        g.audio.play("scream");
        g.spawn("t_runner");
      } },
      { id: "fuse", at: [5.75, -12.4], r: 0.75, run: async (g) => {
        if (g.flag("power")) return g.ui.say(["\u914D\u7535\u7BB1\u55E1\u55E1\u4F5C\u54CD\uFF0C\u8FD0\u8F6C\u6B63\u5E38\u3002"]);
        if (!g.has("fuse")) return g.ui.say(["\u8857\u9053\u914D\u7535\u7BB1\u3002", "\u4FDD\u9669\u4E1D\u70E7\u65AD\u4E86\uFF0C\u63D2\u69FD\u662F\u7A7A\u7684\u3002\u9700\u8981\u4E00\u4E2A 60A \u7684\u5DE5\u4E1A\u4FDD\u9669\u4E1D\u3002"]);
        if (await g.ui.choice("\u88C5\u4E0A\u5DE5\u4E1A\u4FDD\u9669\u4E1D\uFF1F", ["\u88C5\u4E0A", "\u7B97\u4E86"]) !== 0) return;
        g.take("fuse");
        g.setFlag("power");
        g.audio.play("power");
        await g.ui.say(["\u914D\u7535\u7BB1\u91CD\u65B0\u542F\u52A8\u4E86\u3002", "\u65C5\u9986\u7684\u95E8\u9501\u201C\u5494\u54D2\u201D\u54CD\u4E86\u4E00\u58F0\u3002", "\u8857\u5BF9\u9762\uFF0C\u836F\u5E97\u7684\u706F\u4E5F\u4EAE\u4E86\u3002"]);
      } },
      { id: "tan", at: [-4, -16.4], r: 0.7, run: say("\u8F66\u95E8\u5F00\u7740\uFF0C\u94A5\u5319\u8FD8\u63D2\u5728\u4E0A\u9762\u3002\u53D1\u52A8\u673A\u5DF2\u7ECF\u51C9\u900F\u4E86\u3002") },
      { id: "fire", at: [1.4, -18.2], r: 0.7, run: say("\u706B\u52BF\u5F88\u731B\uFF0C\u4E0D\u80FD\u518D\u9760\u8FD1\u4E86\u3002") },
      { id: "tape", at: [-2.2, -11.6], r: 0.7, run: say("\u8B66\u6212\u7EBF\u3002\u62C9\u7EBF\u7684\u4EBA\u5DF2\u7ECF\u4E0D\u5728\u4E86\u3002") },
      { id: "cop", at: [2.5, -9], r: 0.7, run: say("\u4E00\u540D\u5DE1\u8B66\u3002\u624B\u67AA\u4E0D\u89C1\u4E86\uFF0C\u5468\u56F4\u5168\u662F\u5F39\u58F3\u3002", "\u4ED6\u662F\u80CC\u5BF9\u7740\u516C\u4EA4\u8F66\u5012\u4E0B\u7684\u2014\u2014\u4ED6\u5728\u6321\u4F4F\u8857\u8FD9\u4E00\u5934\uFF0C\u8BA9\u522B\u4EBA\u5148\u8D70\u3002") },
      { id: "bags", at: [-4.6, -7.2], r: 0.7, run: say("\u4E09\u53EA\u88F9\u5C38\u888B\uFF0C\u7801\u5F97\u5F88\u6574\u9F50\u3002", "\u6700\u9760\u91CC\u7684\u4E00\u53EA\uFF0C\u62C9\u94FE\u662F\u4ECE\u91CC\u9762\u6491\u5F00\u7684\u3002") },
      { id: "cases", at: [-1.7, -8], r: 0.7, run: say("\u6454\u5F00\u7684\u884C\u674E\u7BB1\u3002\u5927\u4EBA\u7684\u5916\u5957\u4E0B\u9762\u538B\u7740\u4E00\u53CC\u5F88\u5C0F\u7684\u978B\u3002", "\u5E7F\u64AD\u8BF4\u64A4\u79BB\u5DF4\u58EB\u5341\u70B9\u53D1\u8F66\uFF0C\u6BCF\u4EBA\u9650\u5E26\u4E00\u4EF6\u884C\u674E\u3002") },
      { id: "shrine", at: [4.55, -13.6], r: 0.6, run: say("\u8DEF\u706F\u4E0B\u6446\u7740\u8721\u70DB\u548C\u7167\u7247\u3002\u8721\u70DB\u8FD8\u6CA1\u6709\u70E7\u5B8C\u3002", "\u70B9\u8721\u70DB\u7684\u4EBA\uFF0C\u5E94\u8BE5\u521A\u79BB\u5F00\u4E0D\u4E45\u3002") },
      look("bus", -3.6, -19, 0.8, "\u64A4\u79BB\u5DF4\u58EB\u51B2\u4E0A\u4E86\u4EBA\u884C\u9053\u3002", "\u8F66\u7A97\u5168\u662F\u4ECE\u91CC\u9762\u6253\u788E\u7684\u3002"),
      look("phone", -4.9, -8.3, 0.6, "\u90AE\u7B52\u585E\u5F97\u6EE1\u6EE1\u7684\uFF0C\u4FE1\u4ECE\u6295\u4FE1\u53E3\u91CC\u6324\u4E86\u51FA\u6765\u3002", "\u6700\u4E0A\u9762\u4E00\u5C01\u5199\u7740\uFF1A\u201C\u5BC4\u7ED9\u4EFB\u4F55\u4EBA\u201D\u3002"),
      look("dump", -14.8, -13.7, 0.6, "\u5783\u573E\u7BB1\u7684\u76D6\u5B50\u52A8\u4E86\u4E00\u4E0B\u3002", "\u2026\u2026\u662F\u8001\u9F20\u3002\u4F46\u613F\u662F\u8001\u9F20\u3002"),
      look("hotelsign", 5.2, -15, 0.6, "\u6A71\u7A97\u91CC\u7684\u62DB\u724C\uFF1A\u201C\u4ECA\u665A\u6709\u623F\u201D\u3002", "\u73BB\u7483\u4E0A\u6309\u7740\u4E00\u6392\u8840\u624B\u5370\uFF0C\u90FD\u5728\u91CC\u9762\u3002")
    ],
    enemies: [{ id: "d1", kind: "dog", pos: [-9.5, -13.6], yaw: H, mode: "eat" }, { id: "d2", kind: "dog", pos: [-1, -19.6], yaw: 0 }, { id: "z1", kind: "shambler", pos: [3.4, -8], yaw: PI }, { id: "t_runner", kind: "runner", pos: [-5.5, -19.5], yaw: 0, hidden: true }]
  },
  hotel: {
    name: "\u5965\u5C14\u5FB7\u65C5\u9986 \u5927\u5802",
    amb: "inside",
    surface: "wood",
    map: [19.4, 2.2, 4.4, 3.6],
    bounds: [-5.5, -4.5, 5.5, 4.5],
    cams: [{ plate: "hotel1", zone: [-5.5, -1.3, 3.8, 4.5] }, { plate: "hotel1", zone: [-5.5, -2.4, -3.3, 4.5] }, { plate: "hotel1", zone: [3.3, 1, 5.5, 4.5] }, { plate: "hotel2", zone: [-3.6, -4.5, 5.5, -0.8] }, { plate: "hotel2", zone: [3.3, -4.5, 5.5, 1.5] }, { plate: "hotel3" }],
    catchers: [[-5.5, -4.5, 5.5, 4.5, 0.01]],
    build(k) {
      solids(k, [
        [1.4, -2.5, 4.6, 0.74, 1.1],
        [1.4, -4.32, 3.75, 0.38, 0.96],
        [-2.4, 1, 0.44, 0.44, 4],
        [2.4, 1, 0.44, 0.44, 4],
        [-4.62, -3.2, 1.9, 2.6, 1.6],
        [4.52, 2.2, 0.9, 1.94, 0.8],
        [3.05, 3.55, 0.85, 0.8, 1],
        [0.2, 3.55, 1.16, 1.16, 0.45],
        [-1.55, -4.22, 0.7, 0.48, 2.3],
        [-2.5, -4.18, 1.16, 0.56, 1.2],
        [-5.05, 3.95, 0.5, 0.5, 1.3],
        [4.9, -4, 0.75, 0.75, 1],
        [2.35, 4.05, 0.5, 0.5, 1.3],
        [-1.62, 3.95, 0.5, 0.35, 0.5],
        [-1.05, 3.62, 0.6, 0.45, 0.2],
        [4.75, -2.95, 0.8, 0.9, 1],
        [0.15, 0.95, 1, 1, 0.4],
        [-2.98, -2.95, 0.9, 1.4, 0.3],
        [-2.85, -0.75, 0.8, 0.8, 0.3],
        [-1.3, -1.75, 0.42, 0.42, 1.4],
        [3.85, -1.55, 0.6, 0.5, 0.5]
      ]);
      k.ambient("#7d6a58", "#3a2216", 0.8);
      k.lamp(0, 2.9, 0.8, "#ffb870", 40, { shadow: true, spot: [0, 0, 0.8], angle: 1.4, dist: 13 });
      k.lamp(0, 2.5, 0.8, "#ffb870", 11, { dist: 11 });
      for (const [x, y, z, c, i] of [[-0.75, 2.1, -4.1, "#ffa050", 4], [3.65, 2.1, -4.1, "#ffa050", 4], [-5.1, 2.1, 0.75, "#ffa050", 4], [5.1, 2.1, -0.1, "#ffa050", 4], [0.15, 1.5, -2.7, "#ffb060", 3], [-3, 2, 3.9, "#ff3a30", 6], [-4.6, 2.2, 2, "#86a4ff", 5]]) k.lamp(x, y, z, c, i, { dist: 6 });
    },
    doors: [{ id: "l1", at: [-3, 4.3], style: "glass", to: { room: "street", pos: [5.4, -13.9], yaw: -H } }, { id: "l2", at: [5.25, -1.2], style: "metal", flag: "side", key: "serviceKey", lockMsg: "\u4FA7\u95E8\u4ECE\u53E6\u4E00\u8FB9\u9876\u4F4F\u4E86\uFF0C\u80FD\u542C\u89C1\u6C89\u91CD\u7684\u547C\u5438\u58F0\u3002", keyMsg: ["\u95E8\u88AB\u649E\u6B6A\u4E86\u3002\u540E\u9762\u8FD8\u6709\u4E00\u9053\u94C1\u6805\u680F\uFF0C\u9501\u5B54\u4E0A\u523B\u7740\u201C\u5458\u5DE5\u901A\u9053\u201D\u3002", "\u65C1\u8FB9\u7684\u724C\u5B50\uFF1A\u201C\u94A5\u5319\u7531 206 \u5BA4\u7ECF\u7406\u4FDD\u7BA1\u201D\u3002"], useMsg: "\u7528\u5458\u5DE5\u901A\u9053\u94A5\u5319\u6253\u5F00\u4E86\u94C1\u6805\u680F\u3002", to: { room: "under", pos: [-7, 0], yaw: H } }, { id: "l3", at: [5.25, 0.55], style: "metal", to: { room: "upper", pos: [-5.2, 0], yaw: H } }],
    items: [{ id: "l_mag", item: "magnum", n: 6, pos: [2.45, 1.1, -2.5], ry: 1.2, at: [2.5, -3.2] }, { id: "l_44", item: "ammo44", n: 6, pos: [3.1, 1.1, -2.6], at: [3.1, -3.2] }, { id: "l_shell", item: "shells", n: 10, pos: [0.45, 0.45, 3.25], at: [0.4, 2.8] }, { id: "l_spray", item: "spray", pos: [-4.9, 0.012, 2.6], at: [-4.7, 2.6] }, { id: "l_memo", file: "hotelMemo", pos: [0.55, 1.105, -2.35], at: [0.55, -1.9], ry: 0.4 }],
    spots: [{ id: "radio", at: [1.4, -3.2], r: 0.6, run: async (g) => {
      if (g.flag("radio")) return g.ui.say(["\u7A7A\u7684\u5145\u7535\u5EA7\u3002"]);
      await g.ui.say(["\u4E00\u90E8\u8B66\u7528\u5BF9\u8BB2\u673A\u63D2\u5728\u5145\u7535\u5EA7\u4E0A\u3002"]);
      g.setFlag("radio");
      g.audio.play("radio");
      await g.ui.say(CUTS.radio);
      g.audio.play("slam");
      g.shake(0.5);
      g.spawn("boss");
      g.audio.ambience("boss");
    } }, { id: "stairs", at: [-4.4, -1.6], r: 0.7, run: say("\u697C\u68AF\u88AB\u5BB6\u5177\u5835\u6B7B\u4E86\u3002\u770B\u6765\u662F\u4ECE\u4E0A\u9762\u5835\u7684\u3002") }, look("book", 0.2, -1.8, 0.4, "\u767B\u8BB0\u7C3F\u3002\u6700\u540E\u4E00\u4F4D\u5BA2\u4EBA\u7B7E\u7684\u540D\u5B57\u662F\u201C04\u201D\u3002", "\u5B57\u5199\u5F97\u5F88\u5927\uFF0C\u5F88\u7528\u529B\uFF0C\u50CF\u521A\u5B66\u4F1A\u5199\u5B57\u7684\u5B69\u5B50\u3002"), look("piano", 3.9, 2.4, 0.5, "\u6C99\u53D1\u7F1D\u91CC\u5939\u7740\u4E00\u672C\u62A4\u7167\u548C\u4E09\u5F20\u6E21\u8F6E\u7968\u3002", "\u8239\u540D\uFF1A\u201C\u5723\u827E\u5C14\u6469\u53F7\u201D\u3002"), look("clock", -1.5, -3.5, 0.4, "\u5EA7\u949F\u8FD8\u5728\u8D70\u3002\u53EA\u662F\u8D70\u5F97\u5F88\u6162\u3002"), look("hurt", -2.4, -2, 0.4, "\u884C\u674E\u5458\u63A8\u7740\u4ED6\u7684\u884C\u674E\u8F66\u5012\u4E0B\u4E86\u3002", "\u8F66\u4E0A\u7684\u7BB1\u5B50\u91CC\u5728\u6EF4\u6C34\u3002\u2026\u2026\u4E0D\u662F\u6C34\u3002"), look("fire", 0.2, 2.7, 0.5, "\u8336\u51E0\u4E0A\u7684\u5496\u5561\u8FD8\u6CA1\u51C9\u900F\u3002", "\u6709\u4EBA\u51E0\u5206\u949F\u524D\u8FD8\u5750\u5728\u8FD9\u91CC\u3002")],
    enemies: [{ id: "b1", kind: "bloater", pos: [2.9, -0.2], yaw: PI }, { id: "z1", kind: "shambler", pos: [-1.2, -3.6], yaw: 0.6 }, { id: "boss", kind: "brute", pos: [4.7, -1.2], yaw: -H, hidden: true }],
    onKill: async (g, e) => {
      if (e.id !== "boss") return;
      g.audio.ambience("inside");
      await g.wait(2.2);
      g.setFlag("side");
      g.audio.play("radio");
      await g.ui.say(CUTS.hunter);
    }
  },
  ...CITY,
  ...LOWER,
  ...PALACE,
  ...UPPER,
  ...LAB_A,
  ...LAB_B
};
export {
  AREAS,
  ROOMS,
  START
};
/*! Bundled license information:

three/build/three.core.js:
three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2026 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
