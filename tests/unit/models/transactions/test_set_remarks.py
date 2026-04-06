from unittest import TestCase

from xahau.models.exceptions import XAHLModelException
from xahau.models.transactions import Remark, SetRemarks, SetRemarksFlag

_ACCOUNT = "r9LqNeG6qHxjeUocjvVki2XR35weJ9mZgQ"
_OBJECT_ID = "42426C4D4F1009EE67080A9B7965B44656D7714D104A72F9B4369F97ABF044EE"
_BAD_OBJECT_ID = ""
_FEE = "0.00001"
_SEQUENCE = 19048
_BAD_REMARK_NAME = ""
_BAD_REMARK_VALUE = ""
_REMARK_NAME = "DEADBEEF"
_REMARK_VALUE = "DEADBEEF"


class TestSetHook(TestCase):
    def test_invalid_remarkname(self):
        with self.assertRaises(XAHLModelException):
            remark = Remark(
                remark_name=_BAD_REMARK_NAME,
                remark_value=_REMARK_VALUE,
            )
            SetRemarks(
                account=_ACCOUNT,
                fee=_FEE,
                sequence=_SEQUENCE,
                object_id=_OBJECT_ID,
                remarks=[remark],
            )

    def test_invalid_num_remarkss(self):
        with self.assertRaises(XAHLModelException):
            remark = Remark(
                remark_name=_REMARK_NAME,
                remark_value=_REMARK_VALUE,
            )
            SetRemarks(
                account=_ACCOUNT,
                fee=_FEE,
                sequence=_SEQUENCE,
                object_id=_OBJECT_ID,
                remarks=[
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                    remark,
                ],
            )

    def test_invalid_flag(self):
        with self.assertRaises(XAHLModelException):
            remark = Remark(
                remark_name=_REMARK_NAME,
                flags=SetRemarksFlag.TF_IMMUTABLE,
            )
            SetRemarks(
                account=_ACCOUNT,
                fee=_FEE,
                sequence=_SEQUENCE,
                object_id=_OBJECT_ID,
                remarks=[
                    remark,
                ],
            )

    def test_invalid_object_id(self):
        with self.assertRaises(XAHLModelException):
            remark = Remark(
                remark_name=_REMARK_NAME,
                remark_value=_REMARK_VALUE,
                flags=SetRemarksFlag.TF_IMMUTABLE,
            )
            SetRemarks(
                account=_ACCOUNT,
                fee=_FEE,
                sequence=_SEQUENCE,
                object_id=_BAD_OBJECT_ID,
                remarks=[
                    remark,
                ],
            )

    def test_all(self):
        remark = Remark(
            remark_name=_REMARK_NAME,
            remark_value=_REMARK_VALUE,
            flags=SetRemarksFlag.TF_IMMUTABLE,
        )
        tx = SetRemarks(
            account=_ACCOUNT,
            fee=_FEE,
            sequence=_SEQUENCE,
            object_id=_OBJECT_ID,
            remarks=[
                remark,
            ],
        )
        self.assertTrue(tx.is_valid())
