"""Model for SetRemarks transaction type."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional, Pattern, Union

from typing_extensions import Final

from xahau.models.flags import FlagInterface
from xahau.models.nested_model import NestedModel
from xahau.models.required import REQUIRED
from xahau.models.transactions.transaction import Transaction
from xahau.models.transactions.types import TransactionType
from xahau.models.utils import KW_ONLY_DATACLASS, require_kwargs_on_init

_MAX_REMARK_LENGTH: Final[int] = 512
MAX_REMARKS: Final[int] = 32
"""
Maximum number of remarks allowed.

:meta private:
"""
HEX_REGEX: Final[Pattern[str]] = re.compile("[A-Fa-f0-9]{64}")
"""
Matches hex-encoded ObjectID in the format allowed by XAHL.

:meta private:
"""


class SetRemarksFlag(int, Enum):
    """SetRemarksFlag"""

    TF_IMMUTABLE = 0x00000001
    """"""


class SetRemarksFlagInterface(FlagInterface):
    """SetRemarksFlagInterface"""

    TF_IMMUTABLE: bool


@require_kwargs_on_init
@dataclass(frozen=True)
class Remark(NestedModel):
    """Represents one remark in a list of remark."""

    flags: Union[Dict[str, bool], int, List[int]] = 0
    """
    The flags that are set on the remark.
    This field is required.

    :meta hide-value:
    """

    remark_name: str = REQUIRED  # type: ignore
    """
    The name of the remark.
    This field is required.

    :meta hide-value:
    """

    remark_value: Optional[str] = None  # type: ignore
    """
    The value of the remark.
    This field is optional.

    :meta hide-value:
    """


@require_kwargs_on_init
@dataclass(frozen=True)
class SetRemarks(Transaction):
    """Sets the an array of remarks on a ledger entry."""

    remarks: Optional[List[Remark]] = None
    object_id: str = REQUIRED
    transaction_type: TransactionType = field(
        default=TransactionType.SET_REMARKS,
        init=False,
    )

    def _get_errors(self: SetRemarks) -> Dict[str, str]:
        errors = super()._get_errors()

        if self.remarks is None:
            return errors

        if self.object_id is not None:
            if not isinstance(self.object_id, str):
                errors["object_id"] = "`object_id` must be a string."
            elif not HEX_REGEX.match(self.object_id):
                errors["object_id"] = "`object_id` must be a valid hex string."
            elif len(self.object_id) != 64:
                errors["object_id"] = "`object_id` must be 64 characters long."

        if len(self.remarks) > MAX_REMARKS:
            errors["remarks"] = "`remarks` must have no more than {} members.".format(
                MAX_REMARKS
            )
            return errors

        for remark in self.remarks:
            if not isinstance(remark.remark_name, str):
                errors["remark_name"] = "`remark_name` must be a string."
            elif len(remark.remark_name) == 0:
                errors["remark_name"] = "`remark_name` must not be empty."
            elif len(remark.remark_name) > _MAX_REMARK_LENGTH:
                errors["remark_name"] = (
                    "`remark_name` must not be longer than {} characters.".format(
                        _MAX_REMARK_LENGTH
                    )
                )
            if (
                len([r for r in self.remarks if r.remark_name == remark.remark_name])
                > 1
            ):
                errors["remark_name"] = (
                    "`remark_name` must be unique across all remarks."
                )
            if remark.remark_value is not None:
                if not isinstance(remark.remark_value, str):
                    errors["remark_value"] = "`remark_value` must be a string."
                elif len(remark.remark_name) == 0:
                    errors["remark_value"] = "`remark_value` must not be empty."
                elif len(remark.remark_value) > _MAX_REMARK_LENGTH:
                    errors["remark_value"] = (
                        "`remark_value` must not be longer than {} characters.".format(
                            _MAX_REMARK_LENGTH
                        )
                    )
            elif (
                isinstance(remark.flags, int)
                and remark.flags == SetRemarksFlag.TF_IMMUTABLE
            ):
                errors["flags"] = "`flags` must be 0 if `remark_value` is not present."

            if isinstance(remark.flags, int):
                if remark.flags != 0 and remark.flags != SetRemarksFlag.TF_IMMUTABLE:
                    errors["flags"] = "`flags` must be either tfImmutable or 0."
            elif isinstance(remark.flags, list):
                for flag in remark.flags:
                    if flag != 0 and flag != SetRemarksFlag.TF_IMMUTABLE:
                        errors["flags"] = "`flags` must be either tfImmutable or 0."

        return errors
