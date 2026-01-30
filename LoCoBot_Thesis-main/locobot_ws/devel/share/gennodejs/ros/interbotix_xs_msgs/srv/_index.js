
"use strict";

let MotorGains = require('./MotorGains.js')
let OperatingModes = require('./OperatingModes.js')
let RobotInfo = require('./RobotInfo.js')
let RegisterValues = require('./RegisterValues.js')
let TorqueEnable = require('./TorqueEnable.js')
let Reboot = require('./Reboot.js')

module.exports = {
  MotorGains: MotorGains,
  OperatingModes: OperatingModes,
  RobotInfo: RobotInfo,
  RegisterValues: RegisterValues,
  TorqueEnable: TorqueEnable,
  Reboot: Reboot,
};
